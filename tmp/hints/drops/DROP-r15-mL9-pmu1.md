# DROP-r15-mL9-pmu1 (3-layer A/B: pure diet br -10.0 / ld -2.6 / st -3.9)

lane: r15-mL9 | tip 992a8804 vs new d4060747 (runscan-v2 + G1 + empty-drain) | mL9 mixed-128k 3000 reps, interleaved tip/new x3, branch + l1d modes (bottlenecks skipped, R14 load-noisy precedent). r1 discarded (first-run); box loaded (20-45).

## A/B (per-rep, r2/r3 means; agreement-gated)

- br -9.99% (agr 0.30/0.59) / taken -7.35% (0.79/0.98).
- ld -2.64% (0.03/0.18) / st -3.90% (0.43/0.09) / miss_st -1.79% (0.61/1.06).
- REJECTED (R13 scatter rule): miss_ld -9.6% (agr 5.5/7.9), writeback -5.2% (5.6/5.6).
- cycles -2.7%/-2.1% INFORMATIONAL (in-proc, loaded box; NOT a prize claim).
- anchors: tip ld 3.649M / st 2.783M / br 2.514M / taken 1.463M per rep (ld/st == R14 within 1%; br +9% vs R14's agreement-troubled anchor, rig-side).
- all 12 runs m0/ck IDENT (32708/971b..). deltas == pure diet (bytes IDENT all gates).

## read

- vs R14 v2 A/B (ld -3.3 / st -1.7 / br -9.4 / taken -8.5): br/taken same class (drain-call elision rides with runscan); st deeper (-3.9: fewer drain flag-stores); ld shallower (-2.6: G1 tables add zero/combine traffic, chain-break is stall not uop).
- price stands: +3.6 + 0.4-0.6 + 0.5-1.0 => +4.5-5.2. Air adjudicates.
- evidence: tmp/r15mL9/cells15.csv + pmu-runs15.log (committed); raw 285M packed pmu15-exp.tlz (31M, verified, land-wiped).

PMU-DONE + RELEASED (msg to r15-dispatch).
