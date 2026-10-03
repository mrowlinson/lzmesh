# DROP-r18-matrix-1-matrix (fresh n=70 RANKED on R17-land tip 0001e940f)

- job: air_matrix.sh pid 62277 exit 0, NO voids. gates: SLOT-OK, TREE-PIN-OK
  (SHA 0001e940f, enc c9f8cefd D20-ship, dec db4ae6b7), CORPUS-PIN-OK,
  BUILD rc=0 warn 0, ORACLE-GATE-24/24-PASS + local recheck PASS (cc1e7e4b),
  10/10 runs 168/168, pin uniform, void-flags 0. bytes IDENT=9 DIV=3 X-OK=12
  XB=0 x10; DIV md5 5d68b09c == R12-R18 EXACT (D20 byte-identical).
- EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (recompute18 verbatim
  1c2551f3, no shim). verdicts 23 SEP / 1 OV (same OV cell zL0d n=63/70).
- SHIP-CONFIRM tL9e: R18 87.08 (83.67-87.66) vs D20 bnew 87.47 (86.67-87.69):
  rel -0.4%, gap-share +2.1pp, median inside. CONFIRM. gap -63.6->-61.5.
- HOLD mL9e: R18 106.66 (95.85-108.61) vs R17 tip 105.09 (100.32-106.03):
  rel +1.5%, bands overlap, median OUTSIDE (above). UNCHANGED. level sits
  inside D20 bnew band 105.29-108.70 too = ship's +2.3 OV nudge, not drift.
- UNMOVED 22/22 (rest within -3.3%/+0.0%; loudest mL5d -3.3% wide-band noise).
- RANKED top-5 (gap): mL9e -63.4 (#1) / mL1e -62.3 (#2) / mL5e -61.9 (#3) /
  tL9e -61.5 (#4, was #2, +2.1 ship) / tL1e -57.2 (#5). enc owns deficit list.
- noise disclosed: tL0e -5.0pp + tL0d -5.1pp (wide bands both sides, apple
  drift); zL9e +9.6pp (tiny denominator); zL5e -2.9pp (quantized hop back).
- loads: wall 618s (12:07:25Z->12:17:43Z; try-0 1.39 + 60s cool + 9x60s
  inter-run). TSV range 1.05-3.46 (run7 spike; run7/8 medians normal both
  sides, interleave immunizes; wide-band lows are run4/5 low-load rep noise).
- consumes: DROP-r18-tL9-shape1 (D20-tip shape, YF 10.9->2.7) +
  DROP-r18-memo-census1/2 (D20 static census, L1-dead drains).
