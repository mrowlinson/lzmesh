# HINT-P22-PMU (PMU counters: text-256k L9 enc, port vs oracle vs nolazy)

Lane p22-pmu, base lanes/lane-4 @b954702c (tip verified, drift 0). LOCAL-ONLY,
M1 Max (t6002) + full Xcode, xctrace CPU Counters rootless. port/ diff EMPTY.
Bytes: port 79169 == oracle 79169 every rep (30/30 TSVs); nolazy 79430 (+261B, =P21).

## 0. VERDICT (targets 1-3)

1. S1-cache-vs-compute: COMPUTE-VOLUME, cache-rate DEAD. Port retires ~9x the
   uops (440 vs 48/B), 10x loads, 16x branches, 2658x calls. L1D miss RATE
   favors port (2.3% vs 5.2%) — misses/B higher only via 10x op volume.
   Backend-stall fraction same-shape (28% vs 26%). Gap = instruction volume
   of per-query slot/i5/lazy/call machinery, not a cache pathology.
2. E5/S5 corner: PMU-BLIND (no int-mult/crc events in any guided mode on
   t6002 — verified in all 3 Recount analysis JSONs). Stands retired-DEAD via
   P21 software census (E5 0.08%, S5 crc x0). PMU adds call-shape color: port
   348K calls + 25K indirect/rep vs oracle 131 + 34.
3. Vnolazy: VALIDATED at counters: -21.6% cycles, -17.7% ld, -20.8% st,
   useful-frac +3.6pp. Lazy removal deletes ~1/5 of ALL uops (volume, not
   stalls). Matches P21 -20% timing attribution.

Mispredicts: no absolute misp/B mode exists via CLI; proxy = discarded slots:
port 11.3% vs orc 34.1% of slots, absolute 24.6M vs 11.6M slots/rep (2.1x) =
94 vs 44 slots/B. Contributor, not whale (vs 9x uop volume).

## 1. Counters per input byte (means, 3 runs/side, n=262144)

| metric/B (mode)      | port   | oracle | nolazy | port/orc |
| cycles (l1d)         | 99.4   | 16.0   | 77.9   | 6.2x     |
| cycles (bottleneck)  | 104.1  | 16.2   | 82.0   | 6.4x     |
| cycles (branch)      | 92.9   | 14.5   | --     | 6.4x     |
| cycles (call)        | 95.1   | 14.6   | --     | 6.5x     |
| retired-uop proxy/B  | ~440   | ~48    | --     | 9.2x     |
| ld-uop/B (spec)      | 129.4  | 12.88  | 106.4  | 10.0x    |
| st-uop/B (spec)      | 40.53  | 9.60   | 32.10  | 4.2x     |
| L1D-ld-miss/B        | 2.999  | 0.664  | 2.809  | 4.5x     |
| L1D-st-miss/B        | 5.131  | 2.085  | 5.244  | 2.5x     |
| L1D-writeback/B      | 2.843  | 1.514  | 2.865  | 1.9x     |
| L1D-ld-miss RATE     | 2.32%  | 5.15%  | 2.64%  | 0.45x    |
| branch-retired/B     | 84.3   | 5.19   | --     | 16.2x    |
| taken/B              | 43.66  | 3.49   | --     | 12.5x    |
| taken%               | 51.8%  | 67.3%  | --     | --       |
| calls/B              | 1.328  | 0.00050| --     | 2658x    |
| indirect-br/B        | 0.0956 | 0.00013| --     | 741x     |

uop proxy = useful-frac x cycles x 8 (P MAP_BW) / B. Wall ratio 6.6x
(port med ~8.6ms vs orc ~1.3ms) matches cycles ratio — no hidden stall term.

## 2. Stall split (cycle-weighted global fractions, mean of 3 runs)

| side   | useful | delivery | discarded | processing |
| port   | 0.528  | 0.078    | 0.113     | 0.281      |
| oracle | 0.370  | 0.029    | 0.341     | 0.260      |
| nolazy | 0.564  | 0.090    | 0.091     | 0.256      |

Oracle is fractionally MORE mispredict-flush-bound (34% vs 11%) but on 6.4x
fewer slots. Absolute waste slots/rep (slots=cyc x 8): port 103M (proc 61M /
disc 25M / del 17M) vs orc 21M. Volume dominates; no disproportionate port
stall fraction except frontend 7.8% vs 2.9% (call/branch footprint).

## 3. Run-spread (max-min)/mean over r1..r3; load 200-940 during matrix

- Retired events (branch/taken/calls): <=0.3% port, <=1.8% orc. IMMUNE to load.
- Speculative ld/st/miss/writeback: 0.2-2.1% all cells. Contention noise ~void.
- Cycles: 3-14% (stalls vary with contention). Wall medians stable; max
  outliers to 295ms = deschedule (PMU per-thread counts unaffected).
- Cycle-weighted fractions tight (port useful .495/.558/.532; orc disc
  .341/.336/.346). Unweighted bucket-sums NOT quoted (boundary artifacts).
- Cycles cross-mode agree +/-6% (multiplex-scale check passed).

## 4. Method (repro: tmp/p22pmu/run_matrix.sh + agg_one.py + join_bn.py)

4 guided modes (bottlenecks / l1d_metrics / branch_simd_vector_instructions /
call_branch_instructions) x {port 200 reps, orc 1200 reps} + {bottlenecks,l1d}
x nolazy 200 reps; r=1..3 interleaved; 30 runs, rc 0/0 all. In-process loopers
(port_loop.c links port SOURCES read-only; orc_loop.c = dlopen system
libcompression, same input bytes). Pin taskpolicy-t0l0 around xctrace.
Thread-filtered MetricTable sums -> cells.csv; bottlenecks joined on
start-time id x cycle-weighted (fracsum=1.000 all 9 runs).

## 5. Caveats (all disclosed, most quantified)

- Pin best-effort: 92-96% P buckets, 4-8% E leakage (2 independent measures
  on fail-fast trace). Absolutes mix ~5% E; deltas same-condition.
- M1 Max vs Air M1: same Recount platform group (t6002/t8103, same events);
  SLC differs (48M vs 12M) — prefer deltas over absolutes.
- ld/st/miss/cycle events are SPECULATIVE; branch/call/taken are RETIRED.
- Manual PMU event lists NOT settable via CLI (allEventsAndFormulas
  empty-only); no abs instr-retired / mispredict modes -> proxies used.
- simd_arithmetic_vector + cond_branch metrics unsupported on M1 (absent all
  runs, expected from JSON); NEON volume unmeasured.
- Raw .trace (~6GB) + MetricTable XMLs (112MB) deleted post-aggregation
  (50MB cap); committed = CSVs + TSVs + scripts + opts + runs.log (~1.8MB).
- Vnolazy st-miss +2.2% (take-pattern shift; spread 0.4% so real but tiny).

## 6. Pointers for P22-fix

- Call volume (348K/rep = ~3.8/query) + branch volume (84/B) are the PMU
  whales; any win must delete calls/branches/loads per query, not tune rates.
- Lazy = 1/5 of all uops; margin pre-filter keeps decisions while deleting
  the peek execut
...[truncated 384 chars]