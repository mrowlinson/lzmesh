# DROP-r18-memo-pmu2 (Q1/Q2/Q3 FORMAL PMU: 64 runs, diet guilty, R1 rejected, H9 green)

memo: r18-memo | 64 runs (60 qformal + 4 q2bfix) branch+l1d n=500 r2, rc0/0
VOID, recon EXACT all, cycles UNREAD. spreads <=0.5% counts. full tables in
ANSWER-r18-mL9-1 FORMAL (Q/A CLOSED).

## Q1 tL5e -1.4 = diet-codegen-shape (vs tip, per-rep, SEP)

BIS-A (runscan): br -2.55 / taken -2.39 / ld -1.26 / st -0.48. INNOCENT (win leg).
SITE1: +0.22 / +0.41 / -0.02ovl / +0.46. sliver.
UNION': -1.21 / +1.77 / +8.95 / +5.62. diet+interaction: +109K taken (+3.8%) /
+749K ld (+10.2%) / +216K st (+5.6%). THE slower leg (Q2c class, misses flat).
arcs: line-execs -0.55% (fewer lines, more memops) = pure shape. S2 unswitch
BREAK (guard evals 0 -> 64764/2enc dead on L5); rest = hot-loop spill traffic.

## Q2 shippable = H9-sink; best reform R2-trail partial (vs union')

tL5: R1 +0.24/-1.23/+1.66/+0.62. R2trail -0.38/-0.08ovl/-0.30/-3.26.
mL1: R1 +3.28/+2.01/+1.91/+5.99. R2trail +0.15ovl/+0.46ovl/-0.52/-4.43.
R1 REJECTED (L1 st +6.0%). R2early IDENTICAL -S (PMU-skipped). R2trail partial
(~61% st excess). drop-diet (BIS-A) full fix, drops L9 win.

## Q3 H9 mechanism GREEN (vs union', per-rep, SEP)

mL9: br -0.77 / taken -1.22 (-16.4K = arcs 16.29K EXACT) / ld -2.18 / st -1.81 /
miss flat. the +5.2 SEP priced. tL9: -0.55/-0.73/+0.11ovl/-0.75 neutral.
tL5: +0.41/-1.77/-5.15/-4.44 (excess mostly closed; residual cheap per Air -0.3).
no PMU red flags. Air BOTH: mL9e +5.2 rel + +2.5pp gap-share (memo-derived).

## consumes

QUESTION-r18-mL9-1 + DROP-r18-mL9-air1/air2/air3 + ANSWER PRELIM + interims.
