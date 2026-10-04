# DROP-r21-matrix-1-matrix (fresh R20-tip RANKED n=70: HOLD 1/1 + UNMOVED 23/23)

lane: r21-matrix | base lanes/lane-4 @5947e2456 (R20 land, 0 ships, H9 3fec8aa3 in tip).
box: Air 27.0.1, n=70 RUNS=10 REPS=7 interleaved, pin taskpolicy-t0l0.
gates: SLOT/TREE-PIN(5947e2456/3fec8aa3/db4ae6b7)/CORPUS/BUILD-0/ORACLE-24/24 + local recheck 2-way PASS.
recompute: MATRIX EXACT-24/24 + UPLIFT EXACT-24/24. DIV md5 5d68b09c == R12-R20 EXACT.
verdicts: 23 SEP / 1 OV (zL0d n=68/70, same floor cell). zero flips.

## HOLD-reconfirm 1/1 (R20 tL9 T2 flagship tL9e banked, tip-port median in R20 band)
- tL9e: R21 87.92 (86.75-88.25) vs R20 tip 87.97 (85.16-88.34): rel -0.1%, gap-share -0.0pp, median inside. RECONFIRM.
- both pp conventions quoted (rel-uplift pts + gap-share).

## UNMOVED 23/23 (HOLD flagship excluded)
- all rels within -0.4%/+2.9%, all bands overlap. loudest: mL5d +2.9% / tL9d +1.0% (wide-band noise, overlap).
- L5-neutrality (load-bearing): tL5e +0.1% UNMOVED (106.22 vs 106.16, bands overlap); mL5d +2.9% UNMOVED; PGO tL5e SEP +4.1 (no PGO regression).
- top-7 identical order: mL9e -62.0 (#1, +0.1) / tL9e -61.3 (#2, -0.1) / mL5e -60.0 (#3, -0.2) / mL1e -59.6 (#4, +0.1) / tL1e -57.6 (#5, +0.2) / tL5e -56.9 (#6, -0.2) / mL1d -55.5 (#7, -0.2).
- noise (disclosed): tL0e +3.0pp (apple 1037.34->976.29 drift, port +0.2% UNMOVED); tL0d +2.4pp (apple 2347.88->2258.85, port +0.5% UNMOVED); zL0e -2.4pp (apple 1953.12->2016.13, port IDENTICAL); zL9e -2.4pp (apple 912.46->919.12 tiny-denominator leverage, port IDENTICAL); mL5d +1.5pp (PORT wide-band +2.9% shift, bands overlap, apple median flat 2659.57).

## evidence
- lanes/r21-matrix tmp/matrix-r21/{RANKING.md, recompute-out.txt, ev/ (767f)}.
