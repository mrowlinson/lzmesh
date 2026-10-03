# DROP-r19-mL9-air1 (V1-vs-tip n=35: 0 faster + 4 SEP-SLOWER; V1 KILLED)

lane: r19-mL9 | Air 27.0.1, load 1.17-1.17, taskpolicy-t0l0, RUNS=5 REPS=7 + warmup, builds warn 0/0.
pins: base 3fec8aa3 / new 8784f62e / dec db4ae6b7 (job r19abv1.sh). recompute EXACT (local cmp.py on pulled TSVs).
slot: CLAIMED 16:35EDT + RELEASED remote-clean 1.24. base in-band (mL9e 113.43 vs matrix 112.77 +0.6%).

## verdicts 0 faster / 4 SEP-slower / 20 OV
- SLOWER (all opt): tL1e -2.8 / tL5e -2.4 / mL1e -5.2 / mL5e -3.4 SEP.
- flagship mL9e -2.6% OV (110.52 vs 113.43, bands overlap). tL9e -0.6 OV. dec/zeros all OV.

## read: diet-codegen-shape kill (union' precedent, shared u37_best)
- L9-only prefetch reshaped shared query codegen: +branches/+spills tax ALL levels; L1/L5 (no prefetch benefit) SEP-slower; L9 (benefit side) still OV-negative.
- demand loads must be L1/L2-hit in practice (M1 12MB L2 holds 8MB table) => prefetch pure overhead. PMU cycles -5% was load-noise (load 111-199); retired costs (+3% taken/+6% ld) were the truth.
- V2 (h2+h3-only) + V4 (h2-only): DEAD BY ASSOCIATION (same shared-codegen disease, less benefit). family closed, no more Air on it.
- tree reverted to tip (3fec8aa3) post-kill; V1 banked in-branch (428da368a + staged job + ab/ evidence).

## pp (both conventions, for the record; ship bar NOT met)
- rel-uplift: mL9e -2.6 OV (no claim). gap-share: uncomputed (no SEP faster cell).

## consumes
- DROP-r19-mL9-pmu1 (PMU pair; costs real, cycles noise) | DROP-r19-matrix-1 (base medians).
