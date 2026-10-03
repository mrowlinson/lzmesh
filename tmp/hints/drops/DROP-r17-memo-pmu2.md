# DROP-r17-memo-pmu2 (Q2 mL1 verdicts: memop reshuffle + flat misses + br-inconclusive)

memo: r17-memo | run e52c9f60 vs union 0e5d9667, mL1 -n 2000 (branch arm also
n=20000 x5+3). recon EXACT all runs. box load 80-600 (counters immune).

## Q2a delta table (medians; spreads in parens)

branch: run br 2.612e10 (8.2%, n=5) / taken 1.279e10 (12.8%) vs union br
2.643e10 (0.57%, n=3) / taken 1.313e10 (1.2%) => run-arm +-4% exec noise
swallows medians (+1.2%/+2.6%). TIP also varies (2.854/2.955, +3.5%, n=2):
instability GENERAL (ASLR-modulated iteration), not runscan-specific.
union tight on 2 modes (branch 0.57% + l1d ~0.3%) — codegen-specific
sensitivity (same source path, recompiled => different dynamic stability).
l1d: run ld 4.991e9 (0.52%, n=2+1b pending) / st 2.580e9 (0.36%) vs union ld
5.249e9 (0.76%) / st 2.520e9 (0.40%) => union +5.2% LOADS / -2.3% STORES,
both >> spreads (SIGNIFICANT). misses: ldmiss +2% (run spread 6.6%),
stmiss +1.2% (run 2.3%) => FLAT (H-cache-shape disfavored).
cycles: unread locally (load); Air +5.9pp is the timing truth.

## Q2b verdict: codegen-shape fetch/decode win (NOT lottery, NOT misses)

drain (never fires on L1: level-guard short-circuits) perturbs u37_parse
codegen ONLY: -212 asm lines (EXACT-sum; runscan 6 fns -18 EXACT), RA churn
27.7K lines, fn-start addrs nm-IDENTICAL. machine effect: +130K loads/rep
(spill/reload reshuffle) / -30K stores/rep, ZERO miss change, +5.9pp faster.
mechanism: smaller hot fn + different RA => front-end (fetch/decode/ILP) win
with flat back-end. H-layout-LOTTERY excluded (mL9-air1 pad 0/24/0);
H-cache-shape excluded (misses flat); H-predictor INCONCLUSIVE (br noise).
positive: -1% u37 I-footprint on the ~80%-of-enc parse loop.
tL9-air1/air3 corroborate independently (zero-functional-delta swings >=3%,
systematic alignment-class L1/L5 effects on same fn).

## rule-2 legs (Q1c-style split for the drain effect)

br leg: inconclusive (noise). chain leg: NO chain cut possible (drain never
executes on L1; guards short-circuit). memop leg: +ld/-st traffic RESHUFFLE,
0 miss delta => priced ~0 by traffic; the +5.9pp is fetch-shape, outside
br/chain/memop (rule-2 amendment #2: codegen-shape/fetch leg).

## open

l1d run-r1b (replaces OOM-void r1) + tL1/tL5 pairs + Q1 4-var + autopsy A/B:
85-run mega-chain recording (~2h). Q2c tL5-cost + Q1 superadditive counter next.

## consumes

QUESTION-r17-mL9-1 (Q2a/Q2b) | DROP-r16-memo-l1x1 (tree) | DROP-r17-mL9-air1
(pad gate) | DROP-r17-tL9-air1/air3 (u37 codegen corroboration).
