# pskip — literal-run skip acceleration with backward extension (perf parity P1-A2)

Base `4fc7ac0a3`, branch `lanes/pskip`. One production file changed:
`port/src/lzmesh_enc.c` (+107/-6). No other source or test changes.

## Change

In the three existing L5/L9 literal-run probe loops —
`lzmesh_u37_parse` (L9; L1 gated out), `lzmesh_u37_parse_L5` (L5 stock),
`p23_parse_L5_online` (L5 online twin) —

1. **Miss counting.** `pskip_miss` counts consecutive probe misses in the
   current litrun; reset on hit, at cut/phase resets, and at the p23
   rollback. `pskip_skipped` records that a step > 1 was taken this litrun
   (stock step exceeds 1 once litrun > 255).
2. **Miss-count step.** Miss term `1 + (misses >> SHIFT)`, capped at
   `LZMESH_PSKIP_CAP`, combined in `lzmesh_pskip_step_lit` as
   `max(stock 1+(litrun>>8), miss term gated to litrun >= 8192)`.
   Shipped defaults: **SHIFT=5, CAP=64, gate=8192** (compile-time
   overridable). L1 keeps the stock walk verbatim.
3. **Backward extension on hit after skipping.** When a hit follows a
   >1 step (`pskip_armed`):
   - NEW candidate: existing J4 `lzmesh_u3_backext` cap of 7 is lifted
     (still capped by pending `litrun`); tandem accounting unchanged
     (`pos -= back`, `clen += back`, `litrun/globrun -= back`, `j4_hit=1`).
   - REP candidate (new twin block): same backward extension over pending
     literals at the rep distance, same accounting, before the take.

All state derives only from content/position (miss counts, litrun,
distances): no worker, thread, env, or size inputs. ST/MT output is
byte-identical (verified below).

## Tuning outcome and deviation disclosure (measured, per brief risk clause)

The brief formula taken literally (`step = 1+(misses>>SHIFT)` capped,
replacing the stock walk) was implemented first and measured:

| variant | chunked16 ST e05/e09 | rand16 ST e05/e09 | periodic251 olen | fix3/fix4 pins |
|---|---|---|---|---|
| pure S5/C32 | 263.2 / 227.2 ms (x18.2/13.7) | 71.3 / 134.9 ms — **worse than base** | 286 vs Apple 284 — **over** | — |
| pure S4/C32..C64, S6 | chunked e05 down to 213 ms | 63.7–75.6 / 124–157 ms — **worse** | 286 — over | — |
| composite max(stock,miss), gate 512, S5/C64 | 191.2 / 251.3 ms (x12.7/13.3) | 54.1 / 123.8 ms (x4.0/8.8) | 284 ✓ | **FAIL**: fix3-fire +237/+262 B, mixseg +79 B over oracle pins; census2 viols=0 (see below) |
| gate 2048 / 4096 / 5120 (S5/C64) | x16.4–16.9 / 14.2–15.0 | ~neutral | 284 ✓ | mixseg fails (+39 / +4 / +233 B, chaotic) |
| gate 6144 (S5/C64) | x16.5 / 14.2 | x3.8 / 8.8 | 284 ✓ | fix3 ✓, **fix4 imp-e05 +364 B FAIL** |
| gate 8192, S4/C64 | — | — | 284 ✓ | fix3 mixseg +122 B, fix4 imp +431 B FAIL |
| **gate 8192, S5/C64 (shipped)** | **270.4 / 283.0 ms (x17.1/14.2)** | **53.8 / 134.7 ms (x3.9/9.5)** | **284 ✓** | **all pass** |

Findings behind the shipped gate:

- At SHIFT=5 the miss term exceeds the stock term only for litrun
  roughly 512..7700 (stock step grows linearly with litrun, miss step
  logarithmically in probe count). Landing changes in that window alter
  hash-slot inserts that downstream structured regions cite; on
  desert→html and alternating random/structured fixtures this costs
  +79..+364 B over oracle pins, non-monotonically in gate/CAP (chaotic
  slot pollution). Gate 512 was census2-clean (564 cells, viols=0) but
  breaks `make test` fix3/fix4 exact pins, so it cannot ship under the
  hard gates. Per the brief mitigation clause the aggressiveness was
  reduced (gate raised above the dominance window) and re-measured.
- At the shipped gate the step equals the stock walk on every measured
  input; the shipped gain comes from the backward-extension half of the
  brief (uncapped J4 + rep twin when a >1 step was taken), which is
  pin-safe (stepoff bisect: stock step + uncapped backext passes
  fix3/fix4 and keeps the same chunked olen improvement).
- Pure capped miss step also regresses rand16 (stock's unbounded step
  in long deserts probes far sparser than any 32..64 cap), so the
  stock floor is retained regardless of gate.

If a future lane wants the gate-512 chunked numbers (ST x~12.7/13.4),
it must first solve insert preservation for skipped landings or accept
re-pinning fix3/fix4 over oracle on those fixtures.

## Bench before/after (exact)

Method: `bench.c` copied from
`lane-scratch/parent-verify/perfr8/bench.c` into scratch; base built
from `git archive 4fc7ac0a3` in scratch, new built from WT sources,
both `cc -O2 -std=c11 ... -ldl -lpthread`, same machine/session.
Before = local base run (sizes match evidence `perf-baseline-r8.txt`
on every row; times within ~2%). After = shipped WT run r2 of 2
(r1 chunked/rand ST x-ratios identical to 2 decimals / ±0.4;
machine load ~3.2 during tuning, so ratios to in-run Apple time are
the load-normalized figures). 16 MiB inputs, median of 9.

| shape | lvl | ST before ms | ST after ms | MT before ms | MT after ms | Apple ms (after run) | ST x before | ST x after | olen before | olen after | alen |
|---|---|---|---|---|---|---|---|---|---|---|---|
| fib16 | e05 | 23.737 | 23.685 | 23.643 | 23.753 | 1.254 | 18.75 | 18.89 | 33680 | 33680 | 33680 |
| fib16 | e09 | 37.053 | 37.633 | 37.216 | 37.479 | 1.303 | 28.99 | 28.88 | 33680 | 33680 | 33680 |
| tm16 | e05 | 139.294 | 138.867 | 41.596 | 41.023 | 10.196 | 13.80 | 13.62 | 668115 | 668115 | 706257 |
| tm16 | e09 | 152.281 | 157.661 | 45.705 | 46.477 | 10.194 | 15.71 | 15.47 | 362411 | 362411 | 706257 |
| words16 | e05 | 242.785 | 254.386 | 65.001 | 65.310 | 24.925 | 10.09 | 10.21 | 2629026 | 2629026 | 2639329 |
| words16 | e09 | 146.766 | 151.416 | 41.632 | 41.724 | 25.309 | 5.80 | 5.89 | 2629026 | 2629026 | 2638610 |
| chunked16 | e05 | 288.979 | 270.412 | 288.618 | 271.220 | 15.850 | 20.27 | 17.06 | 12610201 | 12598514 | 12611784 |
| chunked16 | e09 | 294.784 | 283.048 | 187.644 | 164.949 | 19.907 | 18.88 | 14.22 | 12611132 | 12599504 | 12611784 |
| rand16 | e05 | 50.575 | 53.776 | 22.695 | 23.760 | 13.777 | 4.08 | 3.90 | 16777222 | 16777222 | 16777222 |
| rand16 | e09 | 113.078 | 134.668 | 49.738 | 55.009 | 12.533→14.154 | 9.02 | 9.51 | 16777222 | 16777222 | 16777222 |

(Apple ms column shows the after-run value; rand16 e09 Apple was
12.533 ms in the before run vs 14.154 ms in the after run — load.
ST x ratios use each run's own Apple median.)

Targets in the brief were chunked16 ST 20.4x/18.1x and rand16 ST
4.2x/9.0x. Shipped result: chunked 17.1x/14.2x (improved, olen also
11.7 KB / 11.6 KB smaller than base and below Apple), rand16
3.9x/9.5x (neutral within load noise; absolute ST ms inflated by
shared-machine load in the after runs, ratios within ±5% of base).
No bench row exceeds Apple size; periodic251 (not in the required
rows) stays 284 = Apple in the shipped form (286 in pure/gate-512
forms). fib16/tm16/words16 sizes identical to base.

## Hard gates

- **census2**: `FINALCENSUS2 cells=564 viols=0 dualfail=0 fullfail=0`
  (driver built from WT sources; `run_census2.py` copied to scratch
  with ROOT=scratch/census2; same line also obtained for the rejected
  gate-512 variant).
- **make test**: `env -i PATH=/usr/bin:/bin:/usr/sbin:/sbin
  TMPDIR=<lane scratch> make test` → `ROOT-TEST-GREEN`, exit 0
  (shipped gate-8192 form; gate-512 form fails fix3-cut 3 pins,
  gate-6144 fails fix4 1 pin — see tuning table).
- **Worker invariance**: ST vs MT byte-identical on
  fib16/tm16/words16/chunked16/rand16 × e05/e09 (10/10 IDENT,
  checker in scratch; base sanity also 10/10).
- **Size ≤ Apple**: census2 viols=0; every bench row olen ≤ alen.

## Scratch / reproduction

All scratch under
`/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/pskip/tmp-api-tmp/pskip-scratch/`
(`TMPDIR` set to the lane tmp dir): `bench.c`, `base/` (git-archive
base build), `new/`, `run_census2.py` (ROOT adjusted),
`batch_driver.c` (from evidence perfharness1-src), `census2/`
(driver + inputs + results), `workinv.c`, variant sources/logs
(`var/`, `bench-*.txt`, `make-test-*.log`, `census2-run-*.log`).
Nothing pushed; commit is local on `lanes/pskip`.
