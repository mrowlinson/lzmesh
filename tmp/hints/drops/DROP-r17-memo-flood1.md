# DROP-r17-memo-flood1 (flood redundancy maps: text 302/302, div-7 cells 1-3 matter-calls)

memo: r17-memo | bed: flood_bisect (tip c5ed7082 + i5_flood wrap, warn 0, tL9
bytes EXACT m0=79169 ck=b022c61938b6e2f7). corpus: battery.py alphabet seeds 0-16.

## blanket-noflood: DIV=7/439 alphabet (tL9 drill1 reproduced EXACT)

div cells: s01-n65535 / s04-n100000 / s07-n65535 / s09-n16384 / s12-n65536 /
s13-n65535 / s16-n9999 (seeds s01/s04/s07/s09/s12/s13/s16 == drill1).
text-256k + 432 other alphabet cells: SAME (flood fully redundant).

## per-call maps (skip call k only; loop self-MISMATCH oracle)

text-256k: 302 calls/enc, 0 matter (302/302 individually redundant).
s01: 14 calls, matters [1]. s04: 9862 calls, matters [4892,7705].
s07: 7754 calls, matters [4323,4667]. s09: 1767 calls, matters [879].
s12: 6753 calls, matters [521,3351,4440]. s13: 7681 calls, matters [161].
s16: 20 calls, matters [9].
shape: 1-3 matter-calls per div cell out of 14-9862; mid-parse; individual
redundancy does NOT imply joint (s09-n262144 non-div: 2/2 individually
redundant, blanket SAME — consistent; joint-dependence noted).

## structural rules FAIL (measured)

matter-call ranges (s16 [56,65) len 9; s09 [7996,8005) len 9) vs text ranges
(min 4, med 182, 16 calls len<9 all redundant): length cannot separate.
position/call-idx: scattered, no signature. (fup,ins)-only rules DEAD.

## open (beds running)

leg-off sweeps (FLL_OFF=noh1/noh2/h3only over 439; D8/D9/D10 equivalents,
expect div 2/35/3 + cell ids) + leg timing on text-256k (Q2 prices).
take-density rule (skip iff takes cover [fup,ins)): designed, unbedded;
needs take-commit instrumentation. versioned-flood fusion (Q3): spec sketch owed.

## consumes

QUESTION-r17-tL9-1 (Q1/Q2/Q3) | DROP-r17-tL9-drill1 (D4/D8/D9/D10 priors) |
DROP-r17-tL9-census1 (STACK1 context; flood is the 5-path).
