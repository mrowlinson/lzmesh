# DROP-r17-memo-pmu4 (Q1 superadditive counter + autopsy ground truth)

memo: r17-memo | Q1: tip/run/g1/full x mL1/tL1 x branch/l1d x3 (n=500).
autopsy: stack e4cc8936 vs ship c5ed7082, tL1 x branch/l1d x3. recon EXACT.
mega-chain 85/85, 0 VOID.

## Q1a: superadditive counter = MEMOP WORK (ld/st), both cells

mL1 (Air INTER +3.3): ld INTER -1.68% / st -2.73% (triples separated) /
taken +2.24% (counter-cost) / br +0.73% (sub-add) / misses ~0.
tL1 (Air INTER +7.4): ld INTER -4.25% / st -1.59% (separated) / taken +4.80%
(counter-cost) / br +1.73% / misses +1.6/+0.7 (flat-ish).
dose-response: timing INTER (+3.3/+7.4) tracks memop-work INTER (ld -1.7/-4.3).
combined run+G1 jointly eliminates loads/stores (~48K ld + 37K st /rep mL1;
~331K ld /rep tL1) while ADDING taken branches. misses flat => NOT locality.

## Q1b mechanism: JOINT MEMOP-TRAFFIC ELIMINATION (work cut, coarse-path-ident)

per l1x1 tree: superadditive counter (ld/st) => NAMED. H-cache-shape DEAD
(misses flat/sub-additive; naive-residency predicted otherwise). H-predictor:
taken superadditive in LOSING direction => predictor is a COST, not the win.
H-layout/fetch: unnecessary (real work cut explains the win; no elimination
needed). coarse path identical 4/4 (l1x1) => elimination is fine-grained
(jointly-dead touches/RA). NOTE: R15-stack archaeology (G1 now in tip);
R18 value = hunt JOINTLY-dead traffic in the CURRENT stack.

## Q1c rule-2 legs (interaction work, tL1 scale/rep)

memop leg: -331K loads + -61K stores (traffic removed; misses flat => L1-hit
traffic, queue/commit pressure relieved). br leg: +51K taken (COST).
chain leg: 0 (no chain delta; counts-level). net +7.4 timing.

## autopsy A/B ground truth (T2+S4, tL1; rule-2 amendment CONFIRMED)

stack->ship: br -5.81% / taken -3.94% / ld -4.03% / st -2.47% / ldmiss -5.49%
/ stmiss +3.88% (all spreads <=1.2%). the +3.2 realized = br + memop + miss
cuts + 69K sb_of data-chains (PMU-invisible, census-bedded R16). misprice
(br-only x H4 floor) vs reality (three legs, chain/memop unfloored) CLOSED
with ground truth. per-rep: -262K br / -286K ld / -23K ldmiss.

## consumes

QUESTION-r17-mL9-1 (Q1a/b/c) | DROP-r16-memo-l1x1 (tree) |
DROP-r16-memo-autopsy1 (amendment) | DROP-r17-memo-pmu2/3 (Q2 pair).
