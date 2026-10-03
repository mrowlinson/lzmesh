# DROP-r16-matrix-1-matrix (fresh n=70 RANKED on R15-land tip c5ed7082)

- job: air_matrix.sh pid 41967 exit 0, NO voids. gates: SLOT-OK, TREE-PIN-OK
  (SHA 2a4cf0966, enc c5ed7082, dec db4ae6b7), CORPUS-PIN-OK, BUILD rc=0 warn 0,
  ORACLE-GATE-24/24-PASS + local recheck PASS (cc1e7e4b), 10/10 runs 168/168,
  pin uniform, void-flags 0. bytes IDENT=9 DIV=3 X-OK=12 XB=0 x10; DIV md5
  5d68b09c == R12-R15 EXACT (ship byte-identical).
- EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (recompute16 verbatim
  1c2551f3, no shim). verdicts 23 SEP / 1 OV (same OV cell zL0d n=65/70).
- R15-SHIP CONFIRM 3/3 (tip-port median inside tl1 ab1 bnew band):
  tL1e 138.97 (137.43-139.66) vs bnew 139.12 (137.35-139.59) rel -0.1% CONFIRM;
  tL5e 106.43 (105.30-106.84) vs 106.34 (105.86-106.92) rel +0.1% CONFIRM;
  tL9e 82.48 (81.08-82.84) vs 82.48 (81.78-82.63) rel +0.0% CONFIRM.
- HOLD mL9e UNCHANGED: 104.82 (100.39-105.93) vs R15 tip 104.21 (98.06-105.40),
  rel +0.6%, overlap (mL9 stack still banked, as expected).
- RANKED top-5 (gap): mL9e -64.7 (#1) / tL9e -63.7 (#2) / mL1e -62.3 /
  mL5e -62.1 / tL1e -57.1 (#5). ship moves: tL1e -60.5->-57.1 (+3.4pp),
  tL5e -58.4->-56.7 (+1.7pp), tL9e -64.8->-63.7 (+1.1pp). enc still owns deficit list.
- loads: matrix TSV-header range + job log to be filed in LANE; claim held through PGO.
