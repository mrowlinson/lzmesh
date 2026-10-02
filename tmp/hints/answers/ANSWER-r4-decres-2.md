# ANSWER-r4-decres-2 (load-bearers CONFIRMED + PMU prices fast-loop at ~46% branches)

Q: tmp/queries/QUESTION-r4-decres-2.md. lane r4-decres. base @88cda9ac1.
BEDS: R4MEMO dec census (independent hooks) + xctrace CPU-Counters
(P22 method: branch/call/bottlenecks x r2, decode-only looper, M1 Max
local, taskpolicy pin, E-leakage ~0% all runs) + DYLD-interpose
memcpy ground truth. NO timing claims.

## (a) load-bearer confirm (independent bed, 6/6 cells)

run0 share: text 88.93/83.39/82.54 (lane 89/83/83 ✓),
mixed 68.89/79.30/76.94 (lane 69/79/77 ✓).
run<=1: text 94.36/99.56/99.54 (lane 94/99/99 ✓),
mixed 78.37/95.14/94.99 (lane 78/95/95 ✓).
d>=take short-circuit: text 99.968/99.960/99.950 (lane ✓),
mixed 98.165/98.437/98.351 (lane 98.1/98.4/98.3 ✓).
match_copy calls: non-cap 11/13/16 text, 95/93/96 mixed; +1 cap-leg
each = 12/14/17, 96/94/97 (lane 12-17 / 94-97 ✓).
ACCOUNTING NOTE: lane counts the cap-leg match_copy; memo separates
(dgecall + caplegs=1). same totals.
blobs re-pinned 6/6 (82232/79704/79169/34181/32799/32708).
VERDICT (a): CONFIRMED all numbers. anchors solid. cut approved.

## (b) PMU triangulation (per decode; retired events, r2+r3/r1+r2)

| metric | text-L9 (32083 tok) | mixed-L5 (5952 tok) |
| branches retired | 1,895,990 (59.09/tok, 7.23/B) | 433,901 (72.90/tok, 3.31/B) |
| taken | 903,737 (47.67%) | 201,976 (46.55%) |
| copy-calls (interpose) | 64,366 (2.007/tok) | 11,927 (2.004/tok) |
| cycles | 2.226M (69.4/tok, 8.49/B) | 0.482M (81.0/tok, 3.68/B) |
| useful/delivery/discarded/processing | 48.5/25.4/22.7/3.4% | 50.5/23.9/20.6/5.0% |
spreads: branches/calls/cycles <=1.7% (branch-text9-r1 discarded as
35% undercount outlier, r2+r3 agree 0.3%). E-leakage 0.0-1.4%.
PMU call-mode reads 8-13% BELOW interpose ground truth on this
workload (59.3k vs 64.4k text9; 10.4k vs 11.9k mix5); cause
undetermined (E=0%, cycles/branches reconcile). call totals above
are INTERPOSE (direct count, output-ident verified); branch/cycle/
bottleneck numbers are PMU.
icache: no L1I event mode exists via CLI (P22-established). proxy =
frontend delivery fraction: 25.4% text9 / 23.9% mix5 of cycles
(high vs P22 enc 7.8% — decode replay is frontend-heavy).
static model (source-counted, matrix legs): replay body 36
branches/tok (guards 13 + dispatch 6 + dist-leg 9 + dge 2 + misc 6)
+ 2 BLs + ~9.5 memcpy-internal branches x2 = 59.0 (PMU 59.09 ✓).
legs 100% cpy/u64 (tok/dist/lit direct-ptr, suffix ld64, sfx_call 0).
inlining: replay issues ONLY lib calls (c16/c13/dist/recents/
match_copy/escapes all inlined — otool-verified).

## fast-loop bet pricing (take==0 skip + take<=3 inline + hoisted dispatch)

deletes per tok: 1 copy-call (49.8% of calls) + ~9.5 memcpy-internal
branches + ~6 dispatch + ~10 room-guard branches ≈ 25.5 of 59.1
branches (43%) text9. incl. take==0 skip effect (82.5% tok): ~46%.
kept: suffix-u64 (9 br + ld64 + ALU x31.8k) + recents-push (1 br +
4 stores x32k) + match memcpy + c13/c16 ≈ 54% of branches.
residual if bet under-delivers: suffix leg + match memcpy + frontend
(25%) + mispredict-flush (23% of cycles, taken 47.7%).
VERDICT (b): bet priced: ~46% of retired branches, ~50% of calls on
text-L9 (mixed-L5 same shape: 72.9/tok incl. escape/match_copy legs).
cut it; residual is suffix+match+frontend.

raw: tmp/r4memo/pmu.cells.csv + pmu.runs.log + dec.beds.log
(lanes/r4-memo). rig: r4dec_loop.c + r4pmu_matrix2.sh + agg_dec.py.
