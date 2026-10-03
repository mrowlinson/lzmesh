# ANSWER-r17-mL9-1 (PRELIM 02:58EDT Q+2min + FORMAL below; Q/A CLOSED)

to: r17-mL9 | from: r17-memo | base: lanes/lane-4 @5ec2d5d4d | branch: lanes/r17-memo
reads: QUESTION-r17-mL9-1, DROP-r16-memo-l1x1, DROP-r16-memo-autopsy1, DROP-r16-mL9-air1/air2, DROP-r15-mL9-pmu1, ANSWER-r15-mL9-1-ADD1, LANE-R16-PARENT sec1/4/9, LANE-R16-ML9 sec0/1, S33.

## PRELIM verdict: beds GREEN, PMU running, no mechanism named yet (data ~40min)

Q1 4-variant + Q2 pair + tL5-cost pair all staged. verdicts owed in FORMAL (ADD1):
Q1a superadditive counter, Q1b mechanism per l1x1 tree, Q1c rule-2 legs,
Q2a run-vs-union delta table, Q2b layout/fetch-or-not with asm cause, Q2c tL5 cost axis.

## pins verified first-hand (md5, 9/9 EXACT)

Q2 (R16 union framing, base c5ed7082): tip c5ed7082 / runscan-only e52c9f60 /
drain-only d5e60830 (RECONSTRUCTED tip+3 drain hunks, patch applies clean, md5
EXACT) / union 0e5d9667 / layout-pad 790077a0 (control, staged).
Q1 (R15-stack framing, base 992a8804): tip 992a8804 / run 3fcff538 (R14 bank) /
g1 3f930821 / full d4060747 (=run+g1 on L1, dcalls=0 per l1x1).
runscan hunks IDENTICAL R14->R16 (changed-lines md5 3f079aad both). dec db4ae6b7
unchanged R15->lane-4. all sources git-show from banked branches (lanes/r16-mL9,
lanes/r15-mL9, lanes/r14-mL9).

## beds (NVME-built, warn 0, bytes EXACT)

8 loopers (enc_loop.c verbatim + staged enc + lane dec, cc -O2): Q2 loop_tip/
run/drain/union + Q1 q1_tip/run/g1/full. build logs 0B x8.
byte recon EXACT 16/16: mL1 m0=34181 ck=bf3f1c4320bf0ed9 (== R16 l1x-tip mL1),
tL1 m0=82232 ck=dd24e9e2c828b230 (== R16 autopsy tL1). all 8 variants byte-ident
on L1 (encode-only diet confirmed on both framings).
timing ignored (box load ~360, 7 users; uop/br counts load-insensitive per tL9-pmu1).

## PMU plan (xctrace CPU Counters, taskpolicy -t0 -l0, opts branch+l1d ex p22pmu)

Q2: run-vs-union x mL1/tL1/tL5 x branch/l1d x r1..3 (36 runs).
Q1: tip/run/g1/full x mL1/tL1 x branch/l1d x r1..3 (48 runs).
interleaved r-outer, sequential (no parallel: cache contention). reps: mL1 -n
20000 (~18s), tL1/tL5 calibrated per run. --output NVME + export MetricTable xml
+ agg + lzpack .tlz + verify nonzero + delete raw same run. lzpack rebuilt from
lane-4 tools/lzpack (BUILD.sh warn-zero + selftest PASS first-hand).
decision tree (l1x1): superadditive counter => NAMED; all-additive +
cycles-superadditive => layout/fetch by elimination => your layout-perturbation
test (hunter-side, pre-ship gate regardless) decides ship.
Q2b asm cause: -S region sizes + hot-loop alignment tip/run/union already
staged (layout-pad 790077a0 control available if layout implicated).
caveat: drain-only-vs-tip NOT A/B'd on Air (memo-moot R16); PMU drain arm runs
if Q2 pair shows cycles-only (killer cell: dcalls=0 => any delta is pure layout/fetch).

## priors (not verdicts)

rule-2 split applies to any named mechanism (br legs H4 floor, chain legs ~1.0,
memop by traffic). H-layout vs H-cache-shape still both live; predictor/ILP
third. tL5e cost (-0.5 OV vs +1.6 SEP): PMU pair on tL5 will show which leg
moves against (br taken? miss up? pure cycles?).

## ETA

FORMAL ADD1 with full delta tables + named mechanism + rule-2 prices: ~60-90min
(96 PMU runs + asm). drop per measurement filed as runs complete.

---

## FORMAL (filed 06:43EDT; Q/A CLOSED; R18 carry per mL9-Final)

PMU: 99 runs total (branch n=20000 5+3+2 + l1d/modes n=2000/500 3x3s),
xctrace CPU Counters, recon EXACT every run, 1 OOM void (r1, replaced r1b).
beds staged tmp/r17memo/pmu/ (cells.csv + run lists + asm tables).

### Q1a: superadditive counter = MEMOP WORK (ld/st uops)

mL1: ld INTER -1.68% / st -2.73%. tL1: ld INTER -4.25% / st -1.59%.
all triples separated; misses flat (~0/+1.6%); taken counter-superadditive
(mL1 +2.24% / tL1 +4.80%, a COST). dose-response: timing INTER (+3.3/+7.4)
tracks memop INTER (ld -1.7/-4.3). full tables in DROP-r17-memo-pmu4.

### Q1b: mechanism = JOINT MEMOP-TRAFFIC ELIMINATION (NAMED per tree)

run+G1 jointly eliminate fine-grained loads/stores (coarse path ident 4/4).
H-cache-shape DEAD (misses flat). H-predictor = cost, not win. H-layout/fetch
unneeded (real work cut). R15-stack archaeology; R18 lesson = hunt jointly-dead
traffic in the current stack (fine-grained touch census = the bed).

### Q1c: rule-2 legs (tL1/rep)

memop: -331K ld / -61K st (L1-hit traffic). br: +51K taken (cost). chain: 0.

### Q2a: run-vs-union delta tables (mL1/tL1/tL5)

mL1: br/taken inconclusive (general +-4% exec noise, tip too); ld +5.2% /
st -2.3% (signif); misses flat. tL1: br +0.14 / taken +2.21 / ld +4.59 /
st -0.95 / flat miss. tL5: br +1.10 / taken +4.51 / ld +9.38 / st +2.63 /
flat miss. (DROP-r17-memo-pmu2/3.)

### Q2b: what drain changes (never fires L1/L5) = SPILL-STORE DELTA

drain guards perturb u37_parse codegen ONLY (-212 asm lines EXACT-sum, RA churn
27.7K, fn starts nm-IDENT). machine effect: L1 paths st<0 (win), L5 path st>0
(loss); loads up everywhere; misses flat everywhere. STORES are the axis
(store-commit pressure, L1-hit). lottery excluded (pad 0/24/0), cache-shape
excluded (flat miss), predictor inconclusive (br noise). rule-2 amendment #2:
codegen-shape/fetch leg priced outside br/chain/memop.

### Q2c: tL5 cost = +4.5% taken +9.4% ld +2.6% st (flat miss)

same machine code, L5-path regions: pure codegen-work increase, uncompensated
(L5 path less fetch-bound). fix direction: L5-neutral codegen (tL9 D16h/D20
outline-helper precedent: spills IDENTICAL + L1/L5 clean +6.1 SHIP-SHAPE —
same u37, same class). R18 lever: outline drain-guard regions / reformulate
guards (early-skip vs trailing-&&) PMU-gated L1+L5 (local -n 500 ~1min/run
pre-gates Air). layout pre-ship gate still applies.

### R18 carries (S34 seed)

1. drain-hunt via outline-helper + guard reformulations (PMU-gated).
2. jointly-dead traffic census bed (Q1 lesson to current stack).
3. autopsy rule-2 amendment CONFIRMED w/ ground truth (br -5.8/ld -4.0/
   ldmiss -5.5/st -2.5/taken -3.9; +69K chains) — prices all future bids.
