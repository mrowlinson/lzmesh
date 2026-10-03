# DROP-r16-memo-l1x1 (L1-interaction bisection bed: path DEAD, drain DEAD on L1, PMU discriminators queued)

memo: r16-memo | base: tip 992a8804 / run 3fcff538 / g1 3f930821 / full d4060747 | beds: 4 l1x loopers + drain census (NVME-built; patcher in tmp/r16memo/patch/l1x_census.py).
read: LANE-R15-ML9 sec0/1, LANE-R14-ML9 sec0, r14mL9/ab/cmp.txt, DROP-r15-mL9-pmu1, DROP-r15-memo-n2drain.

## bisection table (Air, cross-run; bases in-band)

tL1e: run-alone +0.9 OV (R14) / g1-alone +1.4 SEP (R15ab2) / combined +9.7 SEP (R15ab1) => interaction +7.4.
mL1e: run-alone +3.2 OV (R14) / g1-alone +0.1 OV (R15ab2) / combined +6.6 SEP (R15ab1) => interaction +3.3.
Both superadditive (tL1 stronger). Combined stack on L1 = run+G1 ONLY (below).

## KILL 1: path-change interaction DEAD (4/4 identical counts)

Per-rep, all 4 variants IDENTICAL: mL1 g1e=12 g1n=33326 g1g=6 w29/30/32=1 scans=1; tL1 g1e=20 g1n=79184 g1g=14 wants=1; mL9 g1e=12 g1n=30462 (avg 2539, recon EXACT vs R15 2540) g1g=6.
G1 4-lane gate ACTIVE on L1 (mL1 6/12, tL1 14/20, avg n 2.8-4K >> 1024).
No path/count divergence anywhere => interaction is TIMING-only (cache/layout/fetch/ILP/resource).

## KILL 2: drain layer DEAD on L1 (dcalls=0)

t4 drain path never fires on L1 (mL1+tL1 dcalls=dent=0; mL9 recon 27622/79% EXACT vs r15).
Drain-alone-on-L1 discriminator: MOOT, no Air slice needed. Bisection = tip/run/g1/run+g1.

## live hypotheses (ranked) + discriminators

H-layout: combined code layout shifts hot alignment. DISC: layout-perturbation test (S32-ordered, hunter-side, BEFORE any ship claim). NOTE: singles also shift layout yet show ~0/+1.4 => pure-lottery disfavored but NOT dead (alignment is nonlinear).
H-cache-shape: runscan moves scans upfront (stock interleaved 2 scans on L1 vs v2 1 upfront + share), changing src residency when G1 4-lane streams. DISC: PMU 4-variant (br/ld/st/miss). PREDICTS sub-additive under naive residency (warm src shrinks 4-lane MLP edge) => if PMU shows superadditive MISS cuts, shape wins big.
H-predictor/ILP: branch-mix + ILP state. DISC: same PMU (taken/br superadditive?).
PMU 4-variant xctrace (mL1+tL1, branch+l1d): memo QUEUED post-tL9-RELEASE. Decision tree: superadditive counter => mechanism NAMED; all-additive + cycles-superadditive => layout/fetch (H-layout by elimination) => hunter layout test decides ship.

## union note (mL9)

R16 union = tl1-tip (G1+H5+T2S4 in) + runscan + drain. G1-already-in-tip changes NOTHING about this bisection (G1 code identical); but union-vs-tip Air re-measure stays MANDATORY (S32 rule) since tip moved under the stack.
