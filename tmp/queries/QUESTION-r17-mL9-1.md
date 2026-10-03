# QUESTION-r17-mL9-1 (drain-x-L1 TIMING mechanism via PMU 4-variant + run-vs-union pair, S33 5th-SEP hunt)

from: r17-mL9 | base: lanes/lane-4 @5ec2d5d4d (enc c5ed7082) + banked union 0e5d9667 (tip + runscan-v2 19 + drain 3) | prize need: 5th SEP (union 4/5: mL1e+9.5/mL5e+5.5/tL1e+4.7/tL9e+1.0 SEP, 0 slower; candidates mL9e+3.7 OV / tL5e lost SEP)
reads: DROP-r16-memo-l1x1 (path DEAD 4/4 IDENT, drain DEAD on L1 dcalls=0, TIMING-only, PMU queued), DROP-r16-memo-autopsy1 (rule-2 br/chain/memop split), DROP-r16-mL9-air1/air2 (union-vs-runscan bisection: drain +5.9pp mL1e superadditive, costs tL5e SEP->OV), DROP-r15-mL9-pmu1 (3-layer diet br-10/ld-2.6/st-3.9), ANSWER-r15-mL9-1-ADD1 (drain census: mL9 qn0 79%).

## Q1 (PMU 4-variant): which counter is superadditive on L1?
l1x1: tL1e interaction +7.4 / mL1e +3.3, TIMING-only, H-layout/H-cache-shape/H-predictor live.
(a) xctrace br + l1d (ld/st/miss) on tip/run/g1/run+g1 x mL1+tL1: per-variant deltas + interaction term per counter. which counter goes superadditive?
(b) name mechanism per l1x1 tree (superadditive counter => NAMED; all-additive + cycles-superadditive => layout/fetch by elimination).
(c) price legs rule-2 split (br/chain/memop) for the named mechanism.

## Q2 (drain-x-L1 pair): what does drain change on L1 if it never fires?
union-vs-runscan bisection: drain adds +5.9pp mL1e / +3.5pp tL1e with dcalls=0 on L1.
(a) PMU runscan-only vs union (same modes/cells): delta table. any uop/counter move, or pure cycles-only?
(b) if cycles-only: layout/fetch verdict with cause (asm region sizes tip/run/union for touched fns, alignment deltas of hot loops).
(c) tL5e cost (-0.5 OV vs runscan-only +1.6 SEP): same PMU pair on tL5 — what moves against us?

need: Q1+Q2 name the timing mechanism => guides 5th-SEP hunt (no 4th runscan/drain iteration per S33 brief). 15-min PRELIM ok; layout-perturbation test runs hunter-side BEFORE any ship claim regardless.
