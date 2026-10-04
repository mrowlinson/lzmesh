# DROP-r22-mL9-repclimb1 (mL9e PGO OV root cause: rep1-7 warmup climb +4% pools cold-vs-warm; drop-rep1 flips SEP +1.15 margin, 0 slower; malloc/page mechanism + T2-flatten test queued)

lane: r22-mL9 | flagship mL9e | inputs: committed R20/R21 PGO + R21 matrix TSVs (60 files), local PGO trains + -S census, malloc-interpose counts. no Air burned.

## forensics (all first-hand from filed TSVs)

- rep-POSITION climb (R21 PGO, medians over 10 runs): mL9e base 110.42>112.66>113.33>112.92>114.21>114.26>114.68 (+3.9% rep1>rep7); opt 114.10>117.10>118.65>115.79>118.43>119.16>119.16 (+4.4%). tL9e flat (+1%).
- position-paired gaps ALL favor opt (+2.9..+5.3). overlap = pooled cold-vs-warm artifact: opt early reps vs base late reps. opt_p10 114.25 (cold) < base_p90 114.68 (warm) by 0.43.
- corroborated: R20 PGO base/opt same climb (+3.7/+4.7); R21 MATRIX port-side mL9e climb +6.2% (107.62>114.26, different job). tL9e +1-2% everywhere.
- gradient = rep shortness: mL0e 7.6% (0.3ms) > mL9e 3.9% (1.1ms) > mL1e 3.3% > mL5e 1.9% > tL1e 1.8% > tL5e 0.7% > tL9e ~1% (2.9ms). fixed-cost-over-rep shape. extends memo pgoflip1 (jitter>positional ramp).
- malloc traffic (interpose counts, bench -n 1 = warmup+1rep, load-proof): mL9e 90 malloc/33MB + 36 calloc/1.3MB (~45 mallocs ~16MB PER ENCODE); tL9e 110/42MB; mL0e 42/1.3MB. every rep churns MBs of heap.

## drop-rep1 recompute (R21 PGO TSVs, cmp.py q() verbatim)

- drop-first-1 (n=60): mL9e FLIPS +SEP base 113.43 (112.01-114.69) opt 118.37 (115.84-119.50) +4.4%, margin 1.15 (1.0%). collateral: tL5d +6.5 +SEP, tL9d +6.2 +SEP (sliver resolved). 0 -SEP anywhere (8 SEP all faster, 16 OV).
- drop-first-2 (n=50): same 8 SEP, mL9e +4.2 +SEP. flip robust, not marginal.
- medians barely move (base 113.22>113.43, opt 117.92>118.37): narrowing, not gaming. but +4.4 < 5 bar: flip alone does NOT ship. needs +0.6-1.0 stack (T2? M2? T3-train? FRESH?).

## mechanism hypothesis + code-fix path (no harness change)

- climb persists AFTER in-bench warmup encode (rep1 = 2nd use of scratch, still 4% slow, converges ~rep7). suspect: per-encode MB-heap churn (page/zone/tcache warmth over successive allocs) or BP-history learning on mixed heterogeneous regions.
- if malloc-driven, interpose-T2 (zero-delta, caches allocs) should FLATTEN the climb as a code effect: test = rep-shape with/without libt2d (within-run ratios, load-robust). queued next.
- train-mix result (local, load-proof): T1 (L0-boost 200>25) = T0 IDENTICAL on u37_parse/u37_build (L0 mass does not perturb L9 codegen); T3 (+L9-boost 25) reshapes hard: u37_parse +508 lines (ld 2752>3171 +15%, st -42), u37_build +1562 (+69%), cold parts shrink. T1/T3 PGO-IDENT 12/12. T3 timing needs quiet box or Air (diet-codegen-shape gamble class: +ld sign unknown).

## verdicts

- mL9e PGO OV cause: FOUND (rep-climb pooling). flip levers ranked: (1) T2-climb-flatten code effect (test next); (2) drop-rep1 harness hygiene (needs land/owner blessing, 0-slower clean); (3) T3-train median shift (gamble, untested timing).
- stack to 5 still OPEN: PGO-SEP (~4.4) + T2 (~0.4?) + M2 (~0.1-0.2?) ~= 5.0 razor. FRESH mechanism hunt continues.

## consumes

- DROP-r22-memo-pgoflip1 (run-median SEP 3.19 EXACT-match, jitter frame) | DROP-r21-matrix-2-pgo + RANKING R19-R21 (OV 3rd, margins 0.23>0.43) | DROP-r21-memo-septu2 (T2 vehicle) | DROP-r22-tL9-mblk1 (mblk dead, no overlap) | cmp.py (p10-p90 rule).
