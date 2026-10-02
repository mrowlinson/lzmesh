# DROP-r13-l0res-air1 (Air35 n=35: mL0e +9.8 SEP / 0 slower; 2026-10-02)

lane: r13-l0res (lanes/r13-l0res). A/B: union 0db0b219 (base) vs D1+D2b stack
992a8804 (new). prescreen pid 21396, RUNS=5 REPS=7, pin taskpolicy-t0l0,
load1 1.22 flat, clang 21, Air 27.0.1.
gates: pins OK (0db0b219/992a8804/db4ae6b7) + builds warn 0/0 + 60s cooldown +
WARMUP discarded + GATE 12/12 PASS rows168 + local cmp recompute IDENTICAL.

## numbers (rel% within-run; gap-pp vs R13 apple matrix-r13 RANKING)
- mL0e: 372.02 (352.51-376.51) -> 408.50 (383.91-412.54) = +9.8% SEP.
  gap -57.5 -> -52.6 (+4.9pp; apple 862.07). FLAGSHIP clears >=5 by ~2x.
- mL1e: 166.89 -> 175.56 = +5.2% SEP (g1 radix bonus).
- mL5e: 125.75 -> 131.30 = +4.4% SEP (g1 radix bonus).
- mL9e: +2.8% OV. tL0e: 486.38 -> 486.38 = +0.0% OV (gap -48.2 unmoved).
  tL1e/tL5e +0.7/+0.4 OV; tL9e -0.2 OV. dec/zeros all OV (floor).
- verdicts: 3 SEP (all opt-faster) / 21 OV. grep SEPARATED(opt slower) = 0.
- bases corroborate matrix-1 tip (mL0e 372.02 vs 366.57 bands-overlap; tL0e
  486.38 vs 483.56 +0.6%).
- dose: projected ~10-11% mixed from post-stack sample; measured +9.8. text
  D2b ~0 (bitc share overestimated on text; 0-slower holds).

## verdict so far
SHIP-shape (0 slower + flagship +9.8 SEP). D77-direct pair pending, then
LANE final + commit.
