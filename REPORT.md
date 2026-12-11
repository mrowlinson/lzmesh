# READJ-perfRAM11 — S2b Stage C: parallel stitch entropy + measured un-routing

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfram11/wt/r`, branch `lanes/perfRAM11` off tip `cc21fa564`. Scratch: `lane-scratch/perfram11/tmp-api-tmp/` only.
- Diff: `port/src/lzmesh_enc.c` only. Commits: `641a1cbbd` (C1), `2c671d255` (C2), + this report.
- Baseline refs: perfRAM10 REPORT (Stage C FAIL: tile64 stitch 100-170ms vs ST 65-116ms; text16 stitch 8x slower), perfRAM9 S2b design.

## C1 — parallel per-block entropy for stitch (LANDED)

Stock stitch emit was serial 3x over: two split arms measured via NULL-dst `h3_multi`, then winner re-probed+re-emitted serially. New parallel twin (`lzmesh_r11_*`, stitch path only; stock `h3_multi` untouched):

1. **Probe fan-out**: per-block `h3_probe`+`f1_rescue` over worker pool (per-worker emit bufs), verdicts+lanes saved per block exactly like stock loop1 p16 save. Both arms probed (winner needs no re-probe: saves 1 of 3 probe rounds).
2. **Recents/FIX6 sim**: serial simulation identical to stock loop1, abort-at-first-mismatch per round: rewrite that one REP->NEW (L9), reprobe that block only, restart sim. Each round applies exactly stock's next conversion (earlier-block verdicts cannot change), so rewrite sequence + final toks match stock. Cap 64 rounds; excess/OOM -> hard-fail -> caller reruns stock serial multi on pristine copies.
3. **Measure**: stock outpos accounting verbatim (`fo+10`/`rhsz`/`bs+5`, size+64KiB bound, `tier2_keep`). need==0 decline identical.
4. **Emit plan**: parallel `p16_huf_measure` per block, then cheap serial greedy replicating stock loop2 budget checks (`need-s`) to pick HUF/rescue/RAW/COMP + exact sizes; prefix sums = dst slices; `dst_capacity<need` declines before any write (refuse-before-write preserved).
5. **Emit fan-out**: per-block emit into its slice (stock loop2 bodies verbatim), END byte from main.
6. **Parallel arm splits**: the two `h3_split` arms run concurrently (own lazily-built zedge per thread; split is pure + thread-local memos). Text16 split was 23ms/arm serial.
7. **Parallel merged-stream validation**: per-token extend checks fanned out (match starts = serial prefix sums); serial loop kept for workers==1/alloc-fail.
8. **Parallel chunk0 measures**: `r10_measure_L5` (chunk0 fixpoint, on parse critical path) uses parallel measure; hard-fail rebuilds cand+split from pristine toks and reruns stock multi.
9. **Boundary-extension memo** (walk): ext_end cached per dist; reuse exact for cov in [cov0, ext_end]. Without it each boundary rescanned to EOF: p1024k-64m scanned 943,718,400B for 63MiB progress (55ms); with memo 61,865,984B (2.2ms). Byte-identical ext_len by maximality argument.

Opt-out: `LZMESH_R11_PAR=0` (exactly "0") restores stock serial stitch; workers==1 always stock serial.

### C1 gates

- Byte-identical vs serial stitch: **39/39 ladder cells** (13 tiles x e01/e05/e09, CLI md5: parallel-MT == workers=1 == `LZMESH_R11_PAR=0` MT). Re-verified subset 12/12 after C2 edits.
- Determinism w=1/2/4/8: 12/12 cells identical (p1024k/text16/pool393k/mutp x e01/e05/e09), env-stitch and (post-C2) default modes.
- `make test`: ROOT-TEST-GREEN (unit + CLI smoke).
- ASan (batch11 rebuilt `-fsanitize=address`, NULL scratch): ladder default 39 + ladder env-stitch 39 + ladder forced-1MiB-chunks stitch 39 + risk env-stitch 93: **0 sanitizer errors, 0 breaks**.

## C1 perf (interleaved in-process bench, reps 7-9, min/med; load 7-20 during session)

| cell | ST routed | stockMT | stitch serial (W1) | stitch MT (C1) |
|---|---|---|---|---|
| p1024k-64m e05 | 50.1 / 54.8ms | 51.4 (routed whole) | 141.7 | **38.2 / 42.2ms** |
| p1024k-64m e01 | 11.9 | — | 80.7 | 23.7 (parse floor; class stays routed) |
| p1024k-64m e09 | 25.4 | — | 240 | 71.2 (parse floor; stays routed) |
| text16m e05 | 89.6 | **17.6** | 199.7 | 87.7 (stitch off retained class; see below) |

RAM10 Stage-C FAIL is reversed for tile64 e05: stitchMT 38ms < ST 50ms at final run (was 93-172 vs 65-116). Remaining stitch floors on text16: parse 24ms (chunk0 fixpoint critical path), validate ~39ms (latency-bound extend checks, 8 threads), split ~23ms/arm serial-equivalent now overlapped 2-way, probe+emit ~13ms parallel. Text16 is a retained-MT class (never routed whole); stitch never engages there by default, and default bytes/time are tip-identical (hash `8dd39f49...`, 17.6ms). C1 text target (stitch >= -3% vs stockMT) is **not** met — measured honestly: parallel entropy took stitch text16 177->88ms, but parse+split+validate floors keep it off stock chunked. No default impact.

## C2 — measured un-routing (LANDED, per class)

Dispatch now: env `LZMESH_MT_STITCH=1` keeps RAM10 force-stitch (all non-long-repeat classes, geo_shape). Env unset: stock geometry runs with class outputs (`lzmesh_mt_geometry2`: cls 1 periodic / 2 long-period / 3 long-repeat + long-period mean-permille/gcd via `lzmesh_mt_long_period_info`, routing verdicts unchanged at every level); un-route to stitch only where ladder proved **<=Apple AND faster than routed-ST**:

| class | decision | evidence |
|---|---|---|
| periodic (cls1) | **un-routed, e01/e05/e09** | p7-64m delta 0 all levels; default 11.3/25.1/18.7ms vs ST 31.6/33.1/32.3ms |
| pool signature (cls2, mean_pm in [960,990), gcd<1MiB) | **un-routed, e01/e05 only** | pool393k-64m default 176.7/273.6ms vs ST 450/941ms; deltas -60.7KB/-38.6KB vs Apple. Census pool tiles measure mean~980, ladder pools 962; heavier pool (mean 928) measured +2478B over Apple at e05 -> stays routed by the 960 floor. e09: stock chunked retained (149ms vs stitch 272ms; detector does not route pool whole at e09) |
| pure long-period (mean~1000: p64k/p1024k) | stays routed whole | stitch slower at e01 (23.7 vs 11.9) and e09 (71 vs 25); p64k slower all levels; noisy-period (mutp) e05 stitch +13.9MB over Apple. p1024k e05 alone wins (38 vs 50ms) but class is heterogeneous -> no blanket un-route |
| long-repeat (cls3) | stays routed whole | RAM10 census 85 viols under stitch; ladder longrep e05 +8B |

Internal-unroute stitch decline now falls back to **whole-stream** (tip routed bytes), not chunked geo_shape — chunked output on periodic/pool could exceed Apple. Env-force path keeps RAM10 chunked fallback.

### C2 gates

- Ladder default (39 cells, dual + Apple sizes): breaks 0; viols = pool-8m e01 +71B (invented tile, tip default also +71B — pre-existing, unchanged). Pool393k e01/e05 changed to stitch bytes (deltas above), all else tip-identical sizes.
- Risk census (93 synthetic cells: periods 7..5MiB x flip rates {0, 0.1%, 1%, 1/256, 1/64} + generated pools, dual): breaks 0. Viols 4, all pre-existing non-C2 paths verified by detector trace: rp100-f1pc e09 / rp4096-f1pc e09 / rp4096-f1div64 e09 = stock chunked (cls0, mean 977-979 but level gate excludes e09 stitch), rp1048576-f01pc e01 = ST itself (default==ST bytes). No C2-caused viol; heavy pool (mean 928) correctly routed after band floor.
- Airbench corpora (54 files x e00/e01/e05/e09 = 216 cells, dual): 0 viols, 0 breaks (run pre-band-tightening with superset stitch; tightening only returns pm<960 cells to whole-stream).
- **Official 3139 census not rerun**: corpus inputs vanished mid-lane in parent scratch cleanup (readj3 manifests/apple.json, perfram10 probe dir, airbench corpora, finalcensus results all deleted between execs). Substituted the three censuses above (348 dual cells vs live Apple). Parent must rerun full 3139 at merge; RAM10's 2620-cell env-stitch subset (0 viols with periodic+long-period bypassed) is supporting evidence for the periodic un-route specifically.
- Determinism default w1..8: 12/12 (p7/pool393k/text16/p1024k).
- Root test green; ASan clean (above). Driver used NULL scratch throughout (RAM10 tip scratch-segfault note; ccfix2 not landed on this base — single-file diff applies cleanly on rebase).

## C3 — seal mode: NOT implemented (no evidence it matters)

Token-cap decline (524288 toks/chunk) verified live: forced 8MiB chunks on dense16 (alphabet-4 random) -> stitch declines (`fail=1 nm=0`) -> stock chunked fallback, dual-decode correct. On stitch-eligible classes declines do not occur: un-routed periodic/pool chunks carry far fewer toks (match-rich), and dense/non-matching inputs never take the stitch geometry (long_repeat/cls3 or stock chunked) in default or env modes. Seal mode would only change which correct bytes/speed a decline falls back to on classes that stay chunked anyway. Revisit only if census shows cap declines on periodic/pool cells.

## Env flag lifecycle

- `LZMESH_MT_STITCH=1`: RAM10 force-stitch experiment path (unchanged semantics incl. chunked fallback). Unset (default): internal per-class routing above. `=0`/other: same as unset (internal) — note the flag is now an opt-in override, not the gate.
- `LZMESH_R11_PAR=0`: serial stitch entropy (debug/A-B). Unset: parallel when workers>1.
- `LZMESH_R11_TIME=1`: phase timers + R11CLS class trace (stderr).
- `LZMESH_MT_DISABLE`, `LZMESH_MT_CHUNK`, `LZMESH_MT_WORKERS`: unchanged.

## Residuals / next steps

- Official 3139 census rerun at parent merge (inputs lost mid-lane; see above). Pool band [960,990) is the main census-risk item; periodic un-route backed by RAM10 subset census.
- Pure long-period e05 (p1024k: stitch 38ms vs ST 50ms) is a measured opportunity blocked by class heterogeneity (p64k slower, mutp e05 size fail). Needs a pure-vs-noisy discriminator (mean_pm==1000 exact?) + mutp-class census evidence, or heads-only priming (RAM10 Opus #2) for noisy e05.
- Text16-class stitch floor (parse fixpoint + split + validate) keeps stitch off retained-MT classes; no default impact.
- Scratch-size query unchanged: geo_shape chunk formula identical, whole/chunked bounds maxed; stitch transient allocs fall back per-allocation to real allocator per S4 contract on overflow (unit tests green incl. exact-scratch cases).
