# R4 FLUSH 5 — task4 done (classify MATCH/FAIL-CLOSED/DIVERGE)

- B1..B9: same classes as R3 (667M/119FC/63PO/311 raw D, identical roots: 289 bare-reject boundary-correct + 17 known-func + 3 apple-UB + 2 port-capable). Delta ZERO.
- B10: walk 289/289 W-EQ + decode 289/289 D-EQ new-vs-old lib (zero lib delta); new-vs-apple 285 MATCH + 4 DIVERGE, all ONE pre-existing cell (E-z16-pre26 + E-endcut1-z16/z64/z256: port 90000 cap-prefix, apple 0; port==SPECFINAL S2.4/S4.8; same mids as R3). Still triage flag, not defect.
- B10a: 14 FC-OK (apple SIGSEGV M1 NULL-gate, port ret0) / 16 MATCH (incl 2^31 entry-gate flip) / 5 PO. No faults.
- B11..g CLI: 348/348 keys diff=False M25-vs-R3 (exit/outlen/sha identical). R3-vs-R2's 7 M17 diffs now BOTH exit0-exact => M17 reach intact, zero CLI delta M25-vs-R3. Invalid-huge still capped both (exit10, <=2MB, fast); valid-huge to MAX exact both.
- B12 SHAPE-R12 surfaces: S1 28/28 EQ + S2 52/52 EQ/W-EQ/D-MATCH3. M25 encode shape == R3 encode shape on every probed level/input; decode of M25 outputs == R3 == apple everywhere. 4 empty-RT artifacts classified NOT-a-defect (both CLIs exit10 by design, both libs + apple ret0).
- M25 delta vs R3: ZERO on all 1500+ keys / ~5006 procs. Zero true defects. Zero crash/hang/OOM/chatter.
- Next: task5 APIFUZZ-R4.md.
