# DROP-r19-memo-spanfloor1 (Q3 -S floor; PMU absolutes+deltas queued)

memo: r19-memo | base H9 3fec8aa3. recipe: u37_parse label-range tab-mnemonic
lines + ld/st/br/bl + sp-rel spill/reload (bl=332 matches r18 EXACT; ld/st
recipe differs, deltas self-consistent).

## parse-region static (tip + fusion-shape deltas)

tip: asm 14572 / ld 2745 / st 1186 / br 2419 / bl 332 / spill 450 / reload 673.
lo: +1034 / +155 / +43 / +239 / +0 / -15 / -54 (OR-check duplicates blocks;
possible first-iter peel => per-call checks only; PMU reveals dynamic).
full: +297 / +194 / -35 / +110 / +0 / -30 / -12 (single compare cheaper
static, costlier dynamic).

## span-loop floor, stores excluded (C op table x dynamic trips)

hot main (h1) per iter: 1 ldr u64 + 3 hash (and+mul+lsr) + loop cmp/br
~= 1 ld + ~12 ALU + 1-2 br. x229.5K text iters ~= 230K ld + 2.75M ALU +
~300K br/rep. context: tL9 totals ~7.43M br / 4.09M taken (r18 pmu1);
span br floor ~4% of br. span stores (if kept): 688K st/rep text.
dynamic absolutes (branch+l1d tip tL9/mL9) + lo/full deltas: PMU queued
behind mL9 ACTIVE (memo yields).

## consumes

QUESTION-r19-tL9-1/r19-mL9-1 Q3 | DROP-r18-tL9-pmu1 (br baseline) |
DROP-r19-memo-fusion1 (shapes priced).
