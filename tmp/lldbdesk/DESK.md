# lldbdesk — reusable lldb drivers for 03 §7.4 / §7.5 / §7.6

Dir: `/Users/mrowlinson/Projects/LZMESH/tmp/re/lldbdesk/`. Code only; no live-codec runs here (sibling owns those). All smoke evidence below from own `smoke_probe` (own buffers, no codec, no `compression.h`).

## Scripts

Import inside lldb (batch `-o` or interactive):

```
command script import /Users/mrowlinson/Projects/LZMESH/tmp/re/lldbdesk/<script>.py
```

### watch_output.py — §7.5 output cursor (copy-loop inventory)

```
wo <addr_expr> <logpath> [size=8] [maxhits_per_arm=0] [rearm_csv=""] [hit_cap=100000]
wo_status | wo_rearm <addr_expr> [size] | wo_next [hit_cap] | wo_summary [logpath]
```

- Write watchpoint at addr. Logs `hit/pc/ret/new/wp/waddr` per hit. Distinct `ret` = distinct copy loops.
- Auto-launch: no live process → breaks `main`, runs. Or pre-launch via CLI first; both smoked.
- Auto re-arm: `maxhits_per_arm=K` + `rearm_csv="4096,32768"` re-arms base+off every K hits. Manual: `wo_rearm ADDR`, `wo_next`.
- Live-codec session (§7.5): `target create tmp/re/mesh_probe`, `br set -n compression_decode_buffer`, `run`, `wo (char*)$x0 WO.LOG 8 0 "4096,32768"`, count distinct `ret`.

### watch_input.py — §7.5 input cursor (forward vs backward reader)

```
wi <addr_expr> <logpath> [size=8] [second_off=4096] [hit_cap=100000]
wi_reg <break_expr> <regname> <logpath> [hit_cap=100000]
wi_check <logpath>
wi_status
```

- `wi`: two READ watchpoints (addr, addr+second_off). Summary verdict `FORWARD(low-first)` vs `BACKWARD(high-first)` (ANS tell).
- `wi_reg`: breakpoint at inner-loop load addr, logs `$REG` per hit (cursor trace).
- `wi_check`: monotonicity over `val=0x…` lines → `STRICTLY_INCREASING / STRICTLY_DECREASING / NON_DECREASING / NON_INCREASING / NON_MONOTONIC` + first-violation indices. File-only; runs without target.
- Live-codec: `wi (char*)$x2 WI.LOG`, then `wi_reg <inner-load-addr> x9 CURSOR.LOG` + `wi_check CURSOR.LOG`.

### scratch_dump.py — §7.6 scratch pre/post (built decode tables)

```
sd_dump <addr_expr> <count> <outpath>
sd_diff <prepath> <postpath> [max_runs=20]
sd_view <addr_expr> <count> <width:1|2|4>
```

- `sd_dump`: N bytes at addr → file. Reports bytes, sha256[:16], memory region + perms.
- `sd_diff`: first/last diff offset, changed count, extent, merged runs with post-bytes sample, IDENTICAL/DIFFERENT verdict.
- `sd_view`: hex preview as u8/u16/u32 (no file).
- Live-codec: at decode entry `sd_dump $x4 65536 scratch-pre.bin`; advance to first output byte (write watchpoint on `$x0`); `sd_dump $x4 65536 scratch-post.bin`; `sd_diff` → changed extent = built tables.

### dispatch_step.py — §7.4 dispatch + step-over trace

```
ds <logpath> [func=compression_decode_buffer] [steps=200]
ds_trace <func> <logpath> [steps=200]
ds_regs
```

- Breaks func, runs, prints x0–x5 (+pc/lr/sp; flags x5=0xe05), step-inst-over loop logging `i pc sym+off`. Sync stepping (async off in loop, restored after). Early exit on process exit.
- Live-codec: `ds DS.LOG` (defaults already target §7.4). `ds_regs` prints x0–x5 at any stop.

## Smoke numbers (smoke_probe: copy_a/copy_b loops, walk_src cursor_tick×64)

| Test | Expect | Got | Verdict |
|---|---|---|---|
| wo + auto-rearm `8 8 8192` | 16 hits, 2 ret | 16 hits, ret=0x…778/0x…790, re-arm after #8 | PASS |
| wo cold auto-launch (memset+copy) | exit, 2 sites | 9 hits (1+8), distinct=2 | PASS |
| wo cap-3 + wo_next / wo_rearm | 3+8=11, 2 sites | 11/2 both paths | PASS |
| wi (2 read wps) | FORWARD | 36 hits, low-idx 0, high-idx 8 | PASS |
| wi cold auto-launch | same 36 | 36, identical | PASS |
| wi_reg cursor_tick x0 | 64 hits | 64/64, other=0 | PASS |
| wi_check live trace | STRICTLY_INC | 64 samples, base..base+8064 | PASS |
| wi_check synthetic | DEC/NONMON/NONDEC | all 3 verdicts + bare-hex parse | PASS |
| sd_dump ×3 (zero/0x11/0x22) | 65536 B each, distinct sha | 65536/65536/65536, 3 shas | PASS |
| sd_diff pre/mid, mid/post | DIFFERENT full extent | changed=65536, runs=1, both | PASS |
| sd_diff self | IDENTICAL | IDENTICAL | PASS |
| sd_dump region / sd_view u16 | region line / 1211-pattern | `[0x100008000,0x100020000) r=True w=True x=False` / `1211 1413…` | PASS |
| ds_trace 60 / ds 5 | x5=0xe05, N pcs, sym+off | x0–x5 exact, `smoke_dispatch+36…`, 60/5 lines | PASS |
| ds_regs | regs + LZMESH note | printed + `x5=0xe05 (LZMESH selector)` | PASS |
| probe native run | exit 0 | `done r=16384 ok=1` | PASS |

Kept logs: `wo.log` (16-hit), `wi.log` (36-hit), `wir.log` (64-hit), `ds.log` (60-step), `sd-pre/mid/post.bin`.

Rebuild probe: `xcrun clang -g -O0 -o smoke_probe smoke_probe.c` (raw toolchain clang lacks SDK headers; use `xcrun`).

## lldb-2103 findings (sibling must know)

1. **`SBTarget.WatchAddress` = type `m` (modify), silently wrong.** Fires only when stored value DIFFERS; missed memset-identical store (7/8). Scripts use `WatchpointCreateByAddress` + `SBWatchpointOptions` → type `w`/`r`, 8/8. Never `WatchAddress`.
2. **No watchpoint callbacks.** `SBWatchpoint` lacks `SetScriptCallbackFunction`/`SetAutoContinue`. All drivers use sync SB `proc.Continue()` loop + stop-reason inspection. One uniform mechanism.
3. **Nested CLI `continue` is a silent no-op after nested `run`** (`error: Command requires a current process` — interpreter has no selected process). Loops use SB `proc.Continue()`; nested `run` for auto-launch is fine. Async forced off during loops.
4. **`SBMemoryRegionInfo` has `IsMapped`, not `IsValid`.**
5. **Address-expr trap:** `&array+N` scales by array size (`&out_buf+8192` → +128 MiB). Use `(char*)BASE+OFF` or `&buf[N]`.
6. **Watchpoint stop pc = post-access address** (one insn past the load/store: `strb@800` reports pc=804).

## Unresolved

- None for mechanics. Live-codec sessions (§7.4–7.6 against `mesh_probe`) belong to sibling; import lines + recipes above are the handoff.
- hw watchpoint budget (~4) untested at exhaustion; scripts report creation failure explicitly.
- `ds` against real `compression_decode_buffer` dispatch (cold-cache symbol, PAC path) untested here by design.
