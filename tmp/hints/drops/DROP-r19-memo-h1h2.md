# DROP-r19-memo-h1h2 (mixed-h1-extra SOLVED: within-iteration h1==h2 identity; register-compare cut)

memo: r19-memo | base H9 3fec8aa3. paradox (span-victim same-value at
cov==1 positions) resolved by value-trace bed (R19_TARGET/R19SV).

## mechanism (bedded, 100%)

zeros runs: w8=0 -> h1=h2=0 (same slot). every span/flood h1 site is
preceded by its h2 store IN THE SAME ITERATION (trace/qbr/hot order
verified all sites). so when h1(i)==h2(i), the h1 store re-stores the
value the h2 store just wrote: redundant BY CONSTRUCTION, no load needed
to prove it (slots already in registers).
proof: all 34620x2 mixed h1 span-victim sames at slot=0 (R19SV census);
cov==1 everywhere (no re-span); text 0 (no zeros runs).

## cut (named, unbedded-ship; hunter prices)

`if (s1 != s) big[s1] = i;` at span+flood h1 sites (register compare +
predictable branch: equal-in-runs/unequal-outside; saves the store).
prize: span 34.6K stores/rep mixed (~0 text); flood analog uncounted
(same condition, hunter beds if interested). direct ALREADY folds it
(branchless `big[h1?s1:s]` single store). vs load+compare elision
(sv-killed): no loads, no table traffic, branch highly predictable.
risk: 108K compares to save 34.6K buffered stores; PMU/Air decide.

## consumes

DROP-r19-memo-census1 (h1-extra characterized here solved) |
DROP-r19-mL9-sv1/sv2 (puzzle + kill; this cut is OUTSIDE the killed
family: register-compare, not load+compare).
