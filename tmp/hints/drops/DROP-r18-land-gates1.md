# DROP-r18-land-gates1 (land live gates on merged SHIP tip: all green, 1 ship)

lane: r18-land (first-hand runs, LOCAL venue: box load ~50-110, bytes-only
correctness so load-immune; no Air, no CLAIM).
tree: lanes/r18-land merged tip (mL9 H9-sink 3fec8aa3 + matrix pins + memo +
drops + dispatch; enc 3fec8aa3 / dec db4ae6b7).

## gates
- builds: cli-base (c9f8cefd) + default + TRUE-scalar port_cli + units
  rc=0 warn 0 all (enc 3fec8aa3 / dec db4ae6b7, merge intact).
- prescreen base-vs-new on merged tip: FULL 12784/0 (639.3s) + HOLD
  3008/0 (227.0s) + FRESH 3008/0 (229.5s) + d77 57904/0 (2893.7s),
  e00,e01,e05,e09, findings empty x4.
- units: default 1076/6/0 + TRUE-scalar 1076/6/0 (PASS-body IDENTICAL
  hunter H9 log; default==scalar 0-diff; XPASS 6 comp vectors).
- smoke oracle e05: default 1232/0 PASS (51.3s) + scalar 1232/0 PASS (49.7s).
- port selftest OK (loopback PASS + sabotage FAILs as expected).
- -S (hunter count.py re-run, staged union' vs merged H9): u37_parse
  asm +201 / ld +24 / st +29 / br -14 / bl 0, no new syms, file +99.

## verdicts carried (land recomputed, not trusted)
- mL9 abh9 3/21/0 (mL9e +5.2 SEP) + ab1 4/20/0 (tL5e -1.4 slower) +
  ablay 0/24/0 (24-cell cmp recompute IDENTICAL x3) + csize 24/24 +
  staged md5s EXACT + bytes NEW=0 all tiers => SHIP H9 (bar met).
- tL9 D21b 1/23/0 (+0.5 OV) + D22 2/22/0 (+0.1) + D24 2/22/0 (tL5e -1.3
  slower) (recompute IDENTICAL x3) + tree 65ad1f37 => HOLD (banked).
- matrix EXACT (recompute18 verbatim re-run) + DIV 5d68b09c + PGO 6/18/0
  + CONFIRM 1/1 + HOLD 1/1 + 22/22 (all recomputed) => RANKED.
- gap-share R18-conv (U-T_ab)/A_R18: +1.9/+2.4/+1.9 (memo +2.5
  superseded, mixed-numerator conv).
- Q/A mL9 1/1 FORMAL (read, verdicts bedded) + Q-tL9-1 carried
  (memo-dark); dispatch 79 triples + land tail 48 triaged.

## consumes
- DROP-r18-mL9-air1/air2/air3/bytes1/census1/census2 +
  DROP-r18-tL9-shape1/census1/census2/pmu1/air1/air2/air3/shadow1 +
  DROP-r18-matrix-1-matrix/2-pgo +
  DROP-r18-memo-census1/census2/census3/census4/overlap1/pmu1/pmu2
  (all 23 read + re-derived) + QUESTION/ANSWER-r18-mL9-1 (FORMAL).
