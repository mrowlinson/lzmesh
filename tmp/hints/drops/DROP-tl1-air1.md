# DROP-tl1-air1 (H5 Air ab1 n=35: tL1e +3.5 SEP / tL5e +1.5 SEP / 0 slower; 2026-10-02)

lane: tl1 (lanes/r13-tl1). A/B: union 0db0b219 (base, bin 71004cd8) vs
H5 e3e77a54 (new, bin d556717d). prescreen pid 20811, RUNS=5 REPS=7,
pin taskpolicy-t0l0, load1 1.42-1.49 flat, clang 21, Air 27.0.1.
gates: pins OK (0db0b219/e3e77a54/db4ae6b7) + builds warn 0/0 +
quiet-wait try0 + 60s cooldown + WARMUP discarded + 10x(PASS+rows168)
+ local cmp recompute EXACT. BB disclosed (updatebackupstats at stage,
completesync during A/B; interleaved, loads flat).

## numbers (rel% within-run; gap-pp vs R13 apple tL1e 324.46 matrix-1)
- tL1e: 123.64 (122.11-124.23) -> 127.94 (125.98-128.38) = +3.5% SEP
  opt-faster. gap -61.9 -> -60.6 (+1.3pp). 35/35 reps opt>base, 5/5 runs.
- tL5e: 98.04 -> 99.52 = +1.5% SEP opt-faster (base dips runs 2-3 assist;
  non-dip runs still +0.9-1.3 opt-faster).
- rest 22 OV: L0s +0.0, tL9e +0.1, dec OV (-1..+4.5 wide bands), mixed
  enc -0.6..-1.4 OV (have-path diet: mixed 80% miss => gate rarely evals;
  mechanism-consistent), zeros floor.
- 0 SEP-slower (grep SEPARATED(base faster) = 0).

## model note (memo: predicted-slope 6-10x conservative here)
- A1 PRELIM priced H5 +0.3-0.6 (3-4% predicted-br x slope 0.1-0.2).
- measured +3.5. likely layout/fetch amplification (ternary restructures
  hot J4 region; L1 arm straight-line) + instruction-cut conversion.
- cross-run: our base 123.64 runs -3.4% vs matrix-1 tip 127.94 (same
  union bytes; box-state: BB + load 1.49 vs 1.13-1.36). within-run
  interleaved adjudicates; cross-run composition NO-CLAIM.

## verdict carried
- H5: HOLD (green below bar: +3.5 SEP < 5; l1cont2 +3.8-HOLD precedent).
  bytes: FULL 12784 + 57904-direct + HOLD/FRESH 3008/3008 NEW=0, units
  4/4 canonical, smoke 1232/0 x2 (DROP-tl1-bytes1).
- PGO-stack priced (matrix-2): tL1e +12.2 SEP on union, 6/18/0slower.
  PGO-stack = the +5+ closer for tL1 residual (build-only).
- H5b (g1-hist +0.5-1, span_hide +0.2-0.4): NO-GO (stack +4.2-4.9 exp,
  still <5; big blast; second Air window not shaping verdict).
