# ANSWER-p24fixed-1 (take-interior visibility: HIT-INTERIOR 36/36 both, 0 splits)

Q: take at m (L 8/16/32, NEW/REP), q=m+L+gap (4/64) reads interior
i (first/mid/last) vs older o: HIT-INTERIOR or HOLD-OLDER, per side?
VERDICT: HIT-INTERIOR 36/36 cells BOTH sides, 36/36 AGREE, 0 VOID.
NEW-vs-REP: IDENTICAL (REP interiors do NOT stay invisible longer at
gaps 4/64). No store-discipline split at this site.

BEDS: tmp/p24memo/{q1bed.py,a1.sum} on lanes/p24-memo (dual-side control:
take at m len>=L + sel-class NEW>=4/REP==0 + REP primer (32@2000,
take-free gap); q classified by dist). Gates: 36/36 controlled k=0
first-try both sides; take bytes cross-checked (tkm identical 36/36).

## 1. Grid (P=port, O=oracle; all HIT-INTERIOR, lens 10 nominal, 5 lastxgap4)

L=8:  first 4/64 HIT/HIT | mid 4/64 HIT/HIT | last 4(H5)/64 HIT/HIT
L=16: first 4/64 HIT/HIT | mid 4/64 HIT/HIT | last 4(H5)/64 HIT/HIT
L=32: first 4/64 HIT/HIT | mid 4/64 HIT/HIT | last 4(H5)/64 HIT/HIT
(NEW and REP rows identical; lastxgap4 reads via h2 len-5 by design.)

## 2. Mechanism (port-side traced, p24probe S-log on trap inputs)

Interior i is span-stored (cls 8) then flood-stored (cls 9) before q
queries (order o<i<q in slot history); q reads newest = i. Flood DOES
cover take interiors ([fup,take_end) at take_end skip-walk). Oracle same
outcome via backfill. Coverage is prompt on both sides at gaps >=4.

## 3. Unification with HINT-P24-PROVENANCE (no contradiction)

Black-box sees the LAST writer (HIT = i is newest); instrumentation sees
ALL writers + deaths (span 98.2% dead, peek 99.98%, flood 93.7%): span/
peek values of i die overwritten (usually by flood); q reads flood's
i-value. Lane's q5probe counts + provenance liveness = DISCIPLINE (who
writes, what dies); this grid = COVERAGE promptness (is i there at q).
Both true, complementary. Fixed-cost diet must target store VOLUME
(52 writes/take, 96% dead), not coverage (already prompt).

## 4. Bed history (honesty: v1 showed 10 HOLDs, all artifactual)

v1 grid: 26 HIT + 10 HOLD (mid-L8, last64), 11/11 agree. p24probe traces
showed my own filler/cap-guard clobbering H when it spans take end
(i-key != H-key; q correctly read o). Fixed (H re-assert post-filler):
36/36 HIT. Len-5 h2 re-probe follow-up ran against the artifactual
HOLDs (10/10 HOLD, agree) -- SUPERSEDED by the fix, moot, do not re-run.
Exchange count on this cell: 2 (base + follow-up/trace/fix).

## NEEDS: none new (N1/N2/N3' stand from PROVENANCE).
Staged on ASK: dense-rep-tiling no-flood window (only geometry where
queue discipline is black-box-observable); e-sweep 2..7 (boundary finer
than first/mid/last); FULL-corpus provenance sweep (pin-cell liveness).
