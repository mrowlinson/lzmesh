# DROP-r17-matrix-1-matrix (fresh n=70 RANKED on R16-land tip 5ec2d5d4d)

- job: air_matrix.sh pid 52952 exit 0, NO voids. gates: SLOT-OK, TREE-PIN-OK
  (SHA 5ec2d5d4d, enc c5ed7082, dec db4ae6b7), CORPUS-PIN-OK, BUILD rc=0 warn 0,
  ORACLE-GATE-24/24-PASS + local recheck PASS (cc1e7e4b), 10/10 runs 168/168,
  pin uniform, void-flags 0. bytes IDENT=9 DIV=3 X-OK=12 XB=0 x10; DIV md5
  5d68b09c == R12-R16 EXACT (tip byte-identical, R16 shipped nothing).
- EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (recompute17 verbatim
  1c2551f3, no shim). verdicts 23 SEP / 1 OV (same OV cell zL0d n=63/70).
- R16-HOLD re-confirm 2/2 UNCHANGED (tip-port median inside R16 tip band):
  mL9e 105.09 (100.32-106.03) vs R16 104.82 (100.39-105.93) rel +0.3% UNCHANGED;
  tL9e 82.41 (80.98-82.75) vs R16 82.48 (81.08-82.84) rel -0.1% UNCHANGED.
- RANKED top-5 (gap): mL9e -64.6 (#1) / tL9e -63.6 (#2) / mL5e -62.3 (#3) /
  mL1e -62.3 (#4, tie-break swap vs R16) / tL1e -57.2 (#5). all deltas vs R16
  within +/-0.2pp (noise; no ship this round). enc still owns deficit list.
- loads: matrix wall 618s (06:57:36Z->07:07:54Z; try-0 1.21 + 60s cool-down +
  9x60s inter-run cooldowns); claim held through PGO.
- consumes: DROP-r17-tL9-shape1 (tL9e HOLD-expected: profiling-only, YF dead).
