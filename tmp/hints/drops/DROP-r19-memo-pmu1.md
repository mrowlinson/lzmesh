# DROP-r19-memo-pmu1 (qformal 24-run: lo/full BOTH net-negative; tip absolutes for Q3)

memo: r19-memo | 24 runs tip/lo/full x tL9/mL9 x branch/l1d x r2 n=500,
rc0/0 VOID, recon EXACT all, cycles UNREAD (load 72-183), spreads <=1.3%
counts. full tables in FORMALs. bytes-identical control flow (FULL-lo PASS;
FULL-full pending) => deltas are pure shape price.

## deltas vs tip per-rep (all SEP unless ovl)

tL9: lo br +6.73 / taken +7.29 / ld +4.72 (+467K) / st -2.28 (-148K) /
miss_ld -2.23. full br +15.45 / taken +7.26 / ld +13.80 (+1.37M) /
st +0.43 (saves NOT registered; store-always codegen) / miss_ld +111.75.
mL9: lo br +7.48 / taken +6.61 / ld +6.12 (+209K) / st +0.98 (+25K! reshape
loss) / miss_ld -1.80. full br +18.18 / taken +3.55 / ld +15.38 (+524K) /
st -0.11 ovl / miss_ld +59.81.
verdict: BOTH shapes KILLED by PMU (costs up everywhere; st saves absent/
mixed; full miss_ld catastrophic). concurs hunter sv-kill (sv1/sv2).
no Air burn. h1h2-identity read-across: branch-cost class, likely negative
(fewer branches than lo but same shape); hunter Air decides, NOT recommended.

## tip absolutes per-rep (Q3 context)

tL9: br 6.32M / taken 3.49M / ld 9.90M / st 6.51M / miss_ld 257K.
mL9: br 2.21M / taken 1.31M / ld 3.41M / st 2.60M / miss_ld 106K.
span static floor (spanfloor1): ~230K ld + ~300K br text ~= 2.3% ld / 4.7%
br; span stores 688K = 10.6% st (elision ceiling, checks exceed it).

## consumes

DROP-r19-memo-fusion1/spanfloor1 (shapes priced) | DROP-r19-mL9-sv2 +
DROP-r19-tL9-sv1 (kill concurred) | GRANT m1791048404 (PMU discipline).
