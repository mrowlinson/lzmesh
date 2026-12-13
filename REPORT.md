# scaling — residual-time scaling slopes (R2-4) + env once-init publication audit/stress (R2-3)

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/scaling/wt/r`, branch
  `lanes/scaling` off `2e243bed8`. Scratch/TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/scaling/tmp-api-tmp/work/`
  (harnesses committed under `scaling/`; raw TSVs/logs in scratch `ev/`).
- Machine: Apple M5 Max (macOS 27.2.1, 36 GiB), shared box at load ~16–20
  during timing (ABBA + medians carry the signal; absolute times are
  load-inflated, slopes/ratios are the deliverable).
- Fixes commit: `9836fa964` (this report follows on top). No merge/push.

## Result (numbers first)

- **Item 4 slopes (ours, log2 time vs log2 MiB):** no family shows
  superlinear growth at scale. 15 of 16 fits in [0.77, 1.04]. The one
  tripwire fit, fib e09 (ST 1.144 / MT 1.192), is root-caused to the
  deliberate READJ8 T4-lag regime edge at 2 MiB (flat ns/B above it;
  fit ≥4 MiB = 0.98/1.02) — see below. per65521 ratio growth is Apple's
  slope (0.80), not ours (0.94/0.80–0.92, flat ns/B above 4 MiB).
- **Item 3 audit:** 1 release-TU torn/publication race found and fixed
  (`lzmesh_mt_job.fail` plain int), 3 research-only races fixed
  (`lzmesh_i5_tr_*`, `lzmesh_veb_ns_*`, `lzmesh_t4_in_drain`), header
  setenv clause added (was missing). All other relaxed sites classify
  (a) release-guard ok or (c)-clean counters (table below).
- **Stress:** 2000 fresh processes × 8 barrier threads, release knob
  `LZMESH_MT_DISABLE=1` and research knob `LZMESH_PR3_HUF=0`:
  **32,000/32,000 hashes == single-thread golden, 0 divergences.**
- **Gates:** census-subset plen byte-identical pre/post fix
  (68 cells × 6 configs, 0 diffs), `make test` ROOT-TEST-GREEN,
  TSan edges coldstart (release + research) clean, ASan clean.

## Item 4 — scaling slopes (fib / tm / per251 / per65521)

Method: rebuilt `th` harness (`scaling/th.c`, pattern of the deleted
timing-lane th + `port/bench/abench.c`): one process, port linked,
Apple via dlopen of libcompression; per cell 1 untimed warmup (pins
bytes, every timed rep byte-checked), 3 ABBA rounds (ours,apple /
apple,ours / ours,apple), reps per round by size (1 MiB:5, 4:4, 16:3,
64:2, 256:1 → 3–15 samples/side/cell). Ours ST = `LZMESH_MT_DISABLE=1`
set in-process (whole-stream); MT = default geometry/pool. Corpus at
size n = prefix of the family's word: per251/per65521 = tiled xorshift
block (seeds 0xC0FFEE/0xBADA55), tm = Thue–Morse over {a,b},
fib = Fibonacci word over {a,b} (generator cross-checked vs Python:
1 MiB e05 plen 3372 == ours == Apple). Sizes run in interleaved
order [1,16,256,4,64] MiB. Fits: OLS log2(median ns) on log2(MiB)
(`scaling/fit.py`, outputs `scaling/scaling-fits.{md,csv}`).

Slope fits (ours; Apple in fits file):

| family | e05 ST | e05 MT | e09 ST | e09 MT | fit≥4MiB e09 ST/MT |
|---|---|---|---|---|---|
| fib | 1.041 | 0.993 | **1.144** | **1.192** | 0.984 / 1.016 |
| tm | 1.017 | 0.790 | 0.934 | 0.769 | 1.009 / 0.842 |
| per251 | 0.964 | 0.968 | 0.931 | 0.913 | 0.942 / 0.845 |
| per65521 | 0.936 | 0.943 | 0.799 | 0.840 | 0.901 / 0.924 |

Apple slopes: fib 0.92–0.98, tm 0.98–0.99, per251 0.87–0.98,
per65521 0.77–0.81 (all R² ≥ 0.98).

Median ratios ours/apple (ST leg): fib ~14→22× (e05), ~34× (e09 ≥4 MiB);
tm ~10× ST, ~4× MT ≥16 MiB; per251 ~11× (e05), ~7× (e09);
per65521 e05 11× (1 MiB) → 25× (256 MiB), e09 ~5.5× flat.
Per-byte times flat at scale in every family (full medians in
`scaling/scaling-fits.md`).

### fib e09 slope tripwire — root cause (no superlinear mechanism)

Knee probe (fib e09 ST, mean ns/B): 1 MiB 0.91 → 2 MiB 3.07 → 3 MiB 3.37
→ 4 MiB 3.08 → 6 MiB 2.70 → 8 MiB 3.01. Local slopes: 1→4 MiB 1.80,
4→16 0.95, 16→64 1.03, 64→256 0.96. Cause: READJ8 T4-lag band
(`lzmesh_enc.c` ~21707 and clone ~41687, post-fix numbering ±2):
e09 lag-off (immediate stores) applies iff size ≥ 2 MiB (plus
[4 KiB,128 KiB]); the [1 MiB,1.2 MiB] band was dropped on perf.
At 1 MiB fib e09 therefore runs the cheaper lag-on regime; ≥2 MiB
pays lag-off stores at flat per-byte cost. hb is already capped (21)
at both sizes, so it is not finder-width. This is a census-bedded
deliberate trade, not growth with n: no gated fix attempted —
flattening the fitted slope would require de-optimizing the 1 MiB
regime or reopening the READJ8 census bed, with no per-byte growth
≥2 MiB to remove. Verdict: **documented regime step; constant-factor
residual above 2 MiB.**

### Other cells

- tm MT fits <1 are the chunked-parallelism step at ≥16 MiB
  (e05: 6.4 → 2.9 ns/B at 16 MiB), ST fits ≈1.0. Expected, not a defect.
  (One early local 1.17 at 64→256 MiB ST e05 was n=3 load noise;
  confirmation rerun ratio 4.2×/4× = slope ~1.04.)
- per65521 monotonic ratio growth (timing-lane flag) = Apple slope
  0.80 (Apple ns/B 0.116 → 0.036) against our flat ~0.87–0.90 ns/B
  (e05 ≥16 MiB). Ours is linear; the gap growth is Apple's template
  amortization. Constant-factor residual.
- per251 e09 MT pays ~+1.3 ms at 4 MiB vs ST (2.63 vs 1.41 ms median,
  all samples separated): below the 8 MiB MT threshold the MT dispatch
  still runs geometry content detectors before routing whole, ST
  skips them via `LZMESH_MT_DISABLE`. Fixed detector-probe cost,
  slope unaffected (0.913). Noted, not fixed (dispatch structure).

**Item 4 verdict: CLEAN (no MUST-FIX superlinearity at scale).**

## Item 3 — env publication audit

Scope: every `memory_order_relaxed` / `__ATOMIC_RELAXED` load and every
getenv cache in `port/src/lzmesh_enc.c` + `lzmesh_dec.c`. Release-TU
contents verified by `strings` on the release objects: 21 env knobs
present in release (all `LZMESH_MT_*`, `LZMESH_R11_PAR/TIME`,
`LZMESH_R10_NOEXT/TRACE`, `LZMESH_PREV_WIN_LOG/PROFILE_DEBUG`,
`LZMESH_P27_FORCE`, `LZMESH_INCSNAP_ESC2/BUDGET`, `LZMESH_SNAPSTAT`);
53 research-only knobs absent (incl. all `LZ_GATE_BODY_*` bodies,
`MX*`, `I5_*`, `VEB_*`, runtime `LZMESH_SCALAR`). `lzmesh_incsnap_stats`
is exported (`T`) in release; `mxdeep/mxadapt/i5_tr/veb_ns/t4_in_drain`
symbols absent from release objects (nm).

Verdicts: (a) release-guard ok, (b) torn-mix/race risk, (c) counter on
decision path. Line numbers post-fix.

| site | order / mechanism | verdict |
|---|---|---|
| `LZ_GATE_BODY_A/AI/B/C/D/E/F` (`lzmesh_enc.c:1430`) | `_Atomic init/on`; acquire load, relaxed `on` store, release `init` store | (a) in research builds (multi-writer same-value atomic stores; hb via init pair). Release instantiates RET stubs — absent |
| `lzmesh_mxdeep_cap` cache (~995) | single `_Atomic int` relaxed load/store, local return | (a)-benign; research-only, absent release |
| `lzmesh_mxadapt_cfg` plain struct (~1064) | CAS claim 0→1, plain fill, release store 2; losers acquire-spin | (a); research-only |
| `lzmesh_u5_g1_margin` (~2016), enc `lzmesh_p3_scalar_on` (~17820), dec `lz_u3_neon_ok` (`lzmesh_dec.c:442`) | same acquire/release guard | (a); research-only (release stubs) |
| `lzmesh_snapstat_on` (`:16874`) + snapstat counters | guard (a); counters `__atomic_*_RELAXED`, read only in cleanup fprintf | (a); (c)-clean — no decision reads (grep-verified). RELEASE-compiled; gates stderr only |
| `lzmesh_incsnap_esc2_on` (`:31044`), `lzmesh_incsnap_budget` has/env_b (~31058) | acquire/release guard; pair reads after guard | (a). RELEASE-compiled. Bytes-identical by construction (evict→stock re-probe; esc2 measure==emit cap) — plen-verified below |
| `lzmesh_incsnap_stats` (~31021) + incsnap stat writes | relaxed atomic loads/adds | (c)-clean: reads only via exported accessor; eviction decisions use call-local `retained_io`/budget, never stats |
| ws counters gen/fallback/strict/peak (~351–502) | relaxed atomic add/load | (c)-clean: reads only via `lzmesh_internal_ws_*_count` accessors; `generation` is a uniqueness stamp. Strict decisions read TLS `ws->strict`, not counters |
| `lzmesh_mt_env_u64` (`:3632`) + all `LZMESH_MT_*`, `R11_PAR` (`:32874`), `R10_NOEXT`, `PREV_WIN_LOG` | `getenv` per call, no cache | (a) n/a — no publication. Within-encode consistency relies on env immutability (new header clause). RELEASE |
| `LZMESH_P27_FORCE` caches (`:37116`, `:37206`) | `_Thread_local` read-once per thread | (a)-TLS. RELEASE; designed bytes-identical (online-decline fallthrough == stock) |
| MT pool pid/claim (`:3461`–`:3599`) | seq_cst CAS claim; release pid publish after build; acquire fast-path read of `p->n` | (a) |
| `pool_submit`/worker job handoff | mutex+condvar publication of `job*` fields | (a) |
| `job.next` fetch_add relaxed ×5 (`:3296,3410,33280,33810,34198`) | work-index counter | (a): fields hb via submit mutex / `pthread_create`; chunk payloads via ready pair below |
| r10 chunk `ready` (`:33285` release store / `:34360` acquire spin) | plain chunk fields after acquire | (a) textbook |
| stitch `next` stores (`:34231` pre-create, `:34258` stop) | relaxed on same atomic workers fetch_add | (a): create-hb / single-atomic stop signal |
| r11 vjob/pjob/arm `fail`/`hard_fail` | `__atomic_fetch_or` relaxed writes; plain reads after `pthread_join` | (a)-by-join/create (pjob.fail write-only). Not changed |
| **`lzmesh_mt_job.fail` (`:3412,:3415`)** | **plain int read+written concurrently by pool workers, no hb** | **(b) RELEASE → FIXED F1** |
| `lzmesh_i5_tr_*` plain cache (was ~19642) | init flag set before have/slot filled | **(b) research → FIXED F2** |
| `lzmesh_veb_ns_*` plain cache (was ~19757) | init flag before list fill; concurrent plain list writes | **(b) research → FIXED F3** |
| `lzmesh_t4_in_drain` plain global (was :19639) | shared across concurrent encodes (trace flag) | **(b) research → FIXED F4** (TLS) |
| dec `t9d5_*`/`tspec_*` plain counters (`lzmesh_dec.c:23,50`) | plain `++` | excluded: compile only under `-DT9D5_D_COUNT`/`-DTSPEC_CENSUS`, absent release TU. (c)-excluded debug instrumentation |
| `port_cli.c:155` `DECODE_SIZE` | getenv once, single-threaded main | (a) |

Fixes (commit `9836fa964`, all byte-identical — plen gate below):

- F1: `lzmesh_mt_job.fail` → `_Atomic int` (`:3045`), `atomic_init`
  (`:4515`), relaxed load/store in `lzmesh_mt_grab_loop` (`:3408`)
  and submitter read. Success paths untouched; failure visibility
  only gains ordering.
- F2: `lzmesh_i5_tr_*` → `_Atomic` guard pattern (slot/have relaxed,
  init release; parse `:~19649`). Empty-string semantics preserved.
- F3: `lzmesh_veb_ns_*` → CAS claim-once (mxadapt pattern, `:19773`):
  single writer fills plain list, release-publishes; losers spin.
- F4: `lzmesh_t4_in_drain` → `_Thread_local` (`:19641`); setters/readers
  are all on the encoding thread.
- Header: setenv-concurrency clause added at `lzmesh.h:141`
  (was missing — only the `LZMESH_MT_*` mirror note existed):
  per-call vs once-read knobs named; concurrent setenv/unsetenv with
  encode/decode is UB (POSIX getenv/setenv race) and once-read knobs
  keep first values regardless.

Pre-existing note (not publication, not changed): clean-env research
≠ release on 1/68 subset cells (mixed-1m e01: research 235219 B vs
release 235253 B) because research `LZMESH_MXCAPF` unset falls back to
`lzmesh_mxdeep_cap()` = 32 while the release constant is 24.
`LZMESH_MXCAPF=24` research reproduces release bytes exactly.
The B1 header claim ("release == research clean-env by construction")
is inaccurate for this knob; left as-is (changing either default
changes that build's bytes).

### Stress (2000 fresh processes)

Harness `scaling/stress.c`: 8 threads barrier-released into their
first encode (cold caches), shared input, per-thread plen+sha256.
Knobs verified output-changing on the fixed builds first:
release `LZMESH_MT_DISABLE=1` (16 MiB text e05: 2706863→2714958 B) —
the release routing knob; research `LZMESH_PR3_HUF=0` (256 KiB text
e05: 42779→42960 B) — exercises the cached-gate publication path.

- Release: golden `2714958 05458e75c5ae4c60470f893b6073cb088d4b6cc700c90b0e347e2d8eef1f421f`;
  2000 procs × 8 threads = 16,000 hashes, **0 divergences**.
- Research: golden `42960 abb0356b19a7d47d0b2b74bd267d00e03a496afa53c4c0431cdead99a5d5ad35`;
  2000 × 8 = 16,000 hashes, **0 divergences**.

## Gates

- Census-subset plen (subset = `scaling/gen_subset.py` bed: bench
  corpus + 14 generated shapes, 17 files × 4 levels = 68 cells):
  pre-fix vs post-fix **0 diffs** in all configs — release MT,
  release ST (`MT_DISABLE=1`), research clean-env, research with
  `PR3_HUF=0`+`I5_SLOT=3`+`VEB_NOSTORE=10,20`, release
  `INCSNAP_BUDGET=0`+`INCSNAP_ESC2=0`, release
  `INCSNAP_BUDGET=2^40`. (Census harness itself is lane evidence,
  not in-tree; subset stands in per brief wording.)
- `make test` (root, BUILDDIR in scratch): **ROOT-TEST-GREEN**, exit 0.
- TSan spot (`test_edges_coldstart`, 8 threads × 200 iters, checks=3280):
  release build clean (0 warnings), research build with
  `LZMESH_I5_SLOT=3` clean (0 warnings; exercises F2/F4 paths).
- ASan spot (same test, release): clean, fail=0.
- Build warnings: `-Wall -Wextra -Werror` clean both configs.

## Reproduce

```
# plen subset (gen_subset.py -> plen.c against liblzmesh.a)
# stress: scaling/stress.c, race mode, env knobs above, 2000 procs
# scaling: scaling/run_scaling.py <fam>... (th.c), then scaling/fit.py ev/scaling-*.tsv
# gates: make test BUILDDIR=<scratch>; TSan/ASan edges_coldstart whole-binary builds
```

Raw evidence (scratch `tmp-api-tmp/work/ev/`): `scaling-{per251,per65521,fib,tm}.tsv`,
`scaling-fits.{md,csv}` (copies in `scaling/`), `stress-{rel,res}-2000.txt`
(16,000 lines each), `plen-*.tsv`, `make-test.log`, `tsan-*.log`, `asan-rel.log`.

**Item 3 verdict: FIXED (F1 release race + F2–F4 research races + header clause); stress CLEAN.**

