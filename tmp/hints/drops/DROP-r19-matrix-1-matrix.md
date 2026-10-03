# DROP-r19-matrix-1-matrix (fresh H9-tip RANKED n=70: SHIP-CONFIRM 1/1 + COGAIN 2/2 + HOLD + UNMOVED 20/20)

lane: r19-matrix | base lanes/lane-4 @abdcc25b9 (H9 3fec8aa3 in tip).
box: Air 27.0.1, n=70 RUNS=10 REPS=7 interleaved, pin taskpolicy-t0l0.
gates: SLOT/TREE-PIN(3fec8aa3/db4ae6b7)/CORPUS/BUILD-0/ORACLE-24/24 + local recheck 2-way PASS.
recompute: MATRIX EXACT-24/24 + UPLIFT EXACT-24/24. DIV md5 5d68b09c == R12-R18 EXACT (H9 byte-identical ship).
verdicts: 23 SEP / 1 OV (zL0d n=65/70, same floor cell). zero flips.

## SHIP-CONFIRM 1/1 (mL9e vs H9 abh9 bnew)
- mL9e: R19 112.77 (107.85-114.16) vs bnew 113.84 (109.30-114.68): rel -0.9%, gap-share +2.1pp, median inside. CONFIRM.
- both pp conventions quoted (rel-uplift pts + gap-share R18-conv).

## SHIP-COGAIN 2/2 (H9 abh9 SEP co-gains, median inside bnew bands)
- mL1e: R19 186.43 (181.40-188.25) vs bnew 186.29 (179.44-188.54): rel +0.1%, gap-share +2.9pp. CONFIRM.
- mL5e: R19 140.61 (138.43-142.21) vs bnew 140.45 (138.21-142.30): rel +0.1%, gap-share +2.4pp. CONFIRM.

## HOLD 1/1 (tL9e, D21b unmerged)
- R19 88.00 (86.71-88.28) vs R18 tip 87.08 (83.67-87.66): rel +1.1%, bands overlap, median OUTSIDE-above; D21b tip-base 87.41 (86.31-87.72): median OUTSIDE (+0.28). UNCHANGED (overlap rule).
- not drift: 88.00 sits inside H9 abh9 opt band (87.35-88.15) = ship's +0.5 OV nudge on shared path.

## UNMOVED 20/20 (ship+HOLD+cogain cells excluded)
- loudest: zL0e +2.4% / mL9d +2.1% / tL0e +1.3% (all overlap, noise).
- top-5: mL9e -61.9 (#1, +1.5 ship) / tL9e -61.2 (#2) / mL5e -59.8 (#3, +2.1) / mL1e -59.4 (#4, +2.9) / tL1e -57.7 (#5).
- bytes cross-check: memo census1 mL9 32708 + tL9 79169 == matrix DIV/IDENT sizes EXACT.

## evidence
- lanes/r19-matrix tmp/matrix-r19/{RANKING.md, recompute-out.txt, ev/ (767f), D21b-cmp-ref.txt}.
