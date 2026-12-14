# pfibemit — fib mirror-path fixed-overhead hunt (perf parity P1-A3)

Base `36ad83891cb6acc0a49a85d63a5a7fe8ce93f095`, branch `lanes/pfibemit`.
Problem: fib16 mirror parse is ~40 tokens, but ST encode cost 4.03ms (e05) /
2.32ms (e09) vs Apple 1.23/1.28ms. The residue was fixed overhead around the
parse. All cuts are in `port/src/lzmesh_enc.c` (+81/-8). No behavior change:
every measured output size is identical before/after (census plen diff 0,
bench olens identical on all shapes, fib mirror olens stay 225/234).

## Targets (ST, perfr8 bench.c, parent-verify harness copied to scratch)

| cell | target | before | after | Apple (pair1) | verdict |
|---|---|---|---|---|---|
| fib16 e05 ST | <=2.0ms | 4.029ms | **1.257ms** | 1.229ms | MET (encSTx 3.26 -> 1.02) |
| fib16 e09 ST | <=1.6ms | 2.320ms | **1.376ms** | 1.222ms | MET (encSTx 1.81 -> 1.13) |

Bench pair1 = base-archive build then after-build, back-to-back same
session (medians of 9). A reverse-order pair2 under machine drift read
e05 1.546ms / e09 1.700ms absolute with Apple drifted equally
(1.304/1.403ms); drift-normalized ratios still show parity-class
(encSTx 3.27 -> 1.19, 1.88 -> 1.21).

## Stage profile (scratch env-gated timers, removed before ship; avg of 21 ST encodes)

Before (fib16, mirror route):

| stage | e05 ms (% of 4.126) | e09 ms (% of 2.378) |
|---|---|---|
| geometry2 total (periodic x2, longperiod, pool) | 0.131 | 0.171 |
| encode_whole gates (run_probe, pool re-probe) | ~0.09 | ~0.08 |
| p11_arm dispatch probes | 1.063 (25.8%) | 1.077 (45.3%) |
| — of which trio block (runs14 scan + u29/u30/u32 wants) | ~all of p11 (1.215 in sub-profile run) | ~all of p11 |
| build mirror decision (incl. discriminator) | 0.112 | 0.118 |
| build prealloc (presize/mallocs/p27 probes) | 0.005 | 0.001 |
| mirror parse (alloc+memset 0.040/0.064, loop 0.799/0.838) | 0.839 | 0.902 |
| fx scans (snapshot+gap+fix3/fix4 content-cut scans) | 1.851 (44.9%) | 0.000 (level9-gated) |
| split attempts / emit | 0.031 | 0.031 |

After: fx scans and the u30-veto full run count are gone on the fib
route; remaining cost is parse loop (~0.8-0.9ms of NEON extends over
16MiB), discriminator (~0.11ms), geometry probes (~0.13-0.17ms),
dispatch trio residual (capped count + runs14 scan, ~0.15ms), emit
(~0.03ms). Bench totals above reconcile with these deltas
(e05: -1.85 fx - ~1.0 trio - ~0.03 p27 ≈ observed -2.77ms;
e09: - ~1.0 trio ≈ observed -0.94ms under pair1 conditions).

Root causes found by the profile:

1. **fx content-cut scans (e05 only, 1.85ms).** `lzmesh_fix3_cuts` +
   `lzmesh_fix4_cuts` pre-scans classify up to 470 sampled 16KiB
   windows byte-by-byte on every level-5 build. Under mirror, their
   output (`fx_cuts`) reaches only the `h3_split` backup and the
   mirror-gated-off fixpoint scorers — dead whenever the spend-forced
   framing (the mirror primary) wins, which is the fib case.
2. **u30 veto whole-input run count (~1.0ms, both levels).**
   `lzmesh_u30_want` calls `lzmesh_u19_runs` (byte-by-byte count over
   the full input) only to test the count against [3,21845]. On fib
   (12.8M runs) that scan is pure waste; same pattern in the u30/u32
   rep floors (reached only on layout-passing shapes, where the count
   still scans the whole input to confirm a small number).

## Cuts made (all decision-identical unless noted)

1. **Capped run count** — new `lzmesh_u19_runs_capped` at
   `port/src/lzmesh_enc.c:9055` (run-stepping via `lzmesh_run_end`,
   stops at cap, identical guards). Swapped at the three
   threshold-only sites: u30 FIX32-D38 veto (`:11560`), u30 rep floor
   (`:11604`), u32 rep floor (`:11920`), all cap 21846. Exact-count
   callers (minr outs, emit re-derives) untouched. Verdicts identical:
   capped value equals true count below cap and exceeds every tested
   threshold at/above cap.
2. **Mirror fx deferral** — in `lzmesh_u37_build`: `lzmesh_h3_term`
   hoisted above the fx scans (pure read, identical values); the
   PMIRROR spend-forced arm is pre-attempted there (`:40816`,
   `mirror_pre_tried`); fx scans guarded by `!mirror_forced_ok`
   (`:40847` guard, close at `:40902`). Decline path computes the
   scans verbatim before the `h3_split` backup (single attempt;
   original arm gated by `!mirror_pre_tried` at `:40950`). Tiled-forced
   ternary guarded by `h3n == 0u` (`:40941`) so it cannot clobber a
   pre-attempt win back to 0 (h3n is 0 there on every non-pre-attempt
   path, so stock behavior is unchanged). One deliberate nuance:
   under a mirror win `wa103` keeps its desert value (the scan-side
   fx4kb leg that can raise it is skipped); the only mirror-visible
   reader is S2 entry, which can then only widen to emit min(C1,C2) —
   never larger. Census plen diff below shows no cell changed size.
   S2/rawflags scorers deliberately NOT skipped: an earlier variant
   that skipped them grew words16 (+223KB e05, >Apple e09) because
   S2's snapshot-side spend cuts legitimately differ from the flat
   cuts on multi-block mirror shapes; caught by bench and reverted.
3. **p27 probe skip under mirror** — `want_p27` gated by `!mirror_on`
   at `:40640`. Mirror builds force `want_p27 = 0` immediately below
   regardless (single mirror parse), so `lzmesh_p27_want_online` /
   `lzmesh_p27_will_decline` verdicts were discarded there; skipping
   them is decision-identical on every route.

Explicitly not cut (measured too small or not provably identical):
geometry probe dedup (dispatch→whole re-probes ≈0.08ms on fib),
discriminator early exits (already optimal bounds), mirror table
memsets (0.04-0.06ms), token presize (formula path when ST-whole).

## Bench rows (perfr8 bench.c; before = base archive, after = this tree; pair1 back-to-back)

| shape lvl | ST before -> after | MT before -> after | olen (identical) |
|---|---|---|---|
| fib16 e05 | 4.029 -> 1.257 | 4.047 -> 1.250 | 225 |
| fib16 e09 | 2.320 -> 1.376 | 2.311 -> 1.405 | 234 |
| tm16 e05 | 118.8 -> 119.9 (+0.9%) | 30.0 -> 30.4 (+1.4%) | 222500 |
| tm16 e09 | 138.7 -> 138.9 (+0.1%) | 39.8 -> 39.7 (-0.1%) | 317748 |
| periodic251 e05 | 0.523 -> 0.538 | 0.524 -> 0.546 | 284 |
| periodic251 e09 | 0.519 -> 0.515 | 0.528 -> 0.525 | 284 |
| words16 e05 | 254.5 -> 261.8 (+2.9%) | 67.9 -> 68.0 (+0.1%) | 2405879 |
| words16 e09 | 151.4 -> 157.0 (+3.6%) | 43.3 -> 43.8 (+1.0%) | 2625917 |
| chunked16 e05 | 222.6 -> 238.5 (+7.2% raw) | 221.3 -> 237.5 (+7.3% raw) | 12598514 |
| chunked16 e09 | 229.4 -> 267.4 (+16.6% raw) | 132.9 -> 149.7 (+12.6% raw) | 12599504 |
| zeros16 e05 | 0.286 -> 0.296 | 0.294 -> 0.301 | 27 |
| zeros16 e09 | 0.276 -> 0.294 | 0.277 -> 0.301 | 27 |
| rand16 e05 | 37.9 -> 40.3 (+6.3% raw) | 15.8 -> 16.6 (+5.0% raw) | 16777222 |
| rand16 e09 | 108.5 -> 116.7 (+7.6% raw) | 50.0 -> 51.1 (+2.0% raw) | 16777222 |

Raw-ms pair1 deltas on chunked/rand reverse sign in the reverse-order
pair2 (chunked e05 ST +7.2% -> -1.9%, e09 +16.6% -> -7.4%; Apple legs
drifted equally or more, e.g. chunked e09 Apple 15.8 -> 19.4ms in
pair1). Drift-normalized ratios (ours/Apple per cell) are flat on all
gated shapes in both pairs: chunked16 e05 STx 15.86->15.87 / 16.44->16.45,
rand16 e09 STx 8.29->8.63 / 8.55->8.52, tm16/words16 within ±4% ratio
noise. No gated shape regresses >5% by ratio in either pairing; all
olens identical in all four runs.

## Gates

- **census2 (564 cells)**: after-build `viols=0 dualfail=0` in default,
  mirror-forced (`LZMESH_MT_MIRROR=1 LZMESH_MT_MIRROR9=1`), and
  stock-forced (`=0/=0`) modes; before-build default also 564/0/0.
  Default-mode plen diff before-vs-after: **0 differing cells**
  (560 unique keys; 4 duplicate rows present on both sides), 0 grows.
- **make test**: GREEN clean-env (`env -i` with only PATH/HOME/TMPDIR;
  ROOT-TEST-GREEN). No repins (no byte changes anywhere measured).
- **worker-invariance**: scratch checker — workers 1 vs default-MT vs
  4 byte-identical encodes + roundtrip OK on fib/tm/words/rand 16MiB
  at e05/e09 (WCHECK-GREEN).
- **html probes (size <= Apple)**: html8m (seed 0x87E04 recipe) and
  html16m, after == before at e01/e05/e09, all under Apple:
  html8m 1769285<1771504, 1584848<1589026, 1587855<1593584;
  html16m 3527961<3528656, 3155511<3162630, 3165099<3172506.

## Method / scratch

Scratch only under the lane dir. Stage timings from a temporary
env-gated timer build (`PFIB_TIME=1`, scratch-only globals; verified
removed — `grep pfib_ port/src/lzmesh_enc.c` is empty, comments say
pfibemit). Bench before = `git archive 36ad83891` build, after = this
tree, perfr8 `bench.c` copied to scratch, same-session back-to-back.
Census: evidence `run_census2.py` copied to scratch with ROOT=scratch
and WT vectors/driver. Local commit only, never pushed.
