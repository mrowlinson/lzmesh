# DROP-r20-matrix-1-matrix (fresh R19-tip RANKED n=70: HOLD 1/1 + KILL 1/1 + UNMOVED 22/22)

lane: r20-matrix | base lanes/lane-4 @b1998617f (R19 land, 0 ships, H9 3fec8aa3 in tip).
box: Air 27.0.1, n=70 RUNS=10 REPS=7 interleaved, pin taskpolicy-t0l0.
gates: SLOT/TREE-PIN(b1998617f/3fec8aa3/db4ae6b7)/CORPUS/BUILD-0/ORACLE-24/24 + local recheck 2-way PASS.
recompute: MATRIX EXACT-24/24 + UPLIFT EXACT-24/24. DIV md5 5d68b09c == R12-R19 EXACT.
verdicts: 23 SEP / 1 OV (zL0d n=64/70, same floor cell). zero flips.

## HOLD-reconfirm 1/1 (R19 mL9 V1 flagship mL9e banked, tip-port median in R19 band)
- mL9e: R20 112.41 (107.47-114.36) vs R19 tip 112.77 (107.85-114.16): rel -0.3%, gap-share -0.1pp, median inside. RECONFIRM.
- both pp conventions quoted (rel-uplift pts + gap-share).

## KILL-reconfirm 1/1 (R19 tL9 E3 flagship tL9e banked, tip-port median in R19 band)
- tL9e: R20 87.97 (85.16-88.34) vs R19 tip 88.00 (86.71-88.28): rel -0.0%, gap-share -0.0pp, median inside. RECONFIRM.

## UNMOVED 22/22 (HOLD/KILL flagships excluded)
- all rels within -1.3%/+0.9%, all bands overlap. loudest: tL0d -1.3% / mL9d -1.0% / tL9d -1.0% (wide-band noise, overlap).
- L5-neutrality (load-bearing): tL5e -0.1% UNMOVED (106.16 vs 106.25, bands overlap); mL5d +0.6% UNMOVED; PGO tL5e SEP +4.2 (no PGO regression).
- top-5 identical order: mL9e -62.1 (#1, -0.2) / tL9e -61.2 (#2, +0.0) / mL5e -59.8 (#3, +0.0) / mL1e -59.7 (#4, -0.3) / tL1e -57.8 (#5, -0.1).
- noise (Apple-drift, disclosed): tL0e -4.5pp (apple 949.36->1037.34 drift, wide bands); tL0d -2.6pp (apple 2270.30->2347.88); zL0e +2.4pp (apple 2016.13->1953.12); zL9e +7.2pp (apple 932.84->912.46, tiny-denominator leverage). port sides UNMOVED in all 4.

## evidence
- lanes/r20-matrix tmp/matrix-r20/{RANKING.md, recompute-out.txt, ev/ (767f)}.
