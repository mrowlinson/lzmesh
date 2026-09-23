# R3 FLUSH 5 — task4 done (classify MATCH/FAIL-CLOSED/DIVERGE)

- B1..B9: same classes as R2 (667M/119FC/63PO/311 raw D, identical
  root causes). Delta ZERO.
- B10: walk 289/289 W-EQ new-vs-old lib (zero lib delta); decode
  289/289 D-EQ new-vs-old; new-vs-apple 285 MATCH + 4 DIVERGE. All 4 =
  ONE cell: END-cut COMP with ds>cap (z16/z64/z256 pre26: port 90000 =
  cap-prefix, apple 0). Port follows SPECFINAL S2.4-fallback/S4.8
  exhaustion (written==cap ? written : 0); apple fails closed. Both
  libs identical => pre-existing, not M17, not regression. Flag for
  spec triage (spec-vs-apple gap), not a port defect. END-cut with
  ds<cap MATCHes (both 0); payload-cut MATCHes (both 0).
- B10a: 14 FC-OK = apple SIGSEGV traps (M1 NULL-gate), port ret0;
  16 MATCH incl exact 2^31 entry-gate flip both-ret0; 5 PO walker-NULL
  ret0 wall0. No faults.
- B11..g CLI: 7 diffs, single M17 signature (new full-MAX reach vs old
  fail-closed above MAX-1024). All other 300+ keys byte-identical
  (exit/outlen/sha). All invalid-huge (to 214G walk): both exit 10,
  <=2MB RSS, <0.2s => cap-OK. Valid-huge: new byte-exact to MAX
  (2.15GB RSS for 2G-1 out = output-proportional, legitimate). Old
  failures all clean (exit 10/0B/instant). Zero true defects either
  target; zero OOM/crash/hang/chatter.
- Next: task5 APIFUZZ-R3.md.
