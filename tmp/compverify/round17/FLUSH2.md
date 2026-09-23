# FLUSH2 — R17 task2: unit gate + R12CD anti-refutation (HOLDS)

Unit: make unit exit 0, 933 PASS / 0 FAIL over 34 binaries (M31:
869/0 over 30). New green: m30-shaper12cd 21/0, veto 18/0,
m31-b1/b3/q1 suites, m26-shaper12b-veto 24/0 (G3 repin landed).
XFAIL 21+4, XPASS 6 — gate-neutral. Log: unit-make.log.

Anti-refutation (r12cd_r17.py, R14-method verbatim, PRE=R14-frozen
M30 vs POST=R17-frozen M32 vs live oracle, 1210 rows):
PINS 15: flips 0, pinok 15/15 (27/30/31/30/34), frameok 15/15,
legs 15/15 all 4, ident 15/15, PINSEL 5/5, pin BYTES 15/15 equal
R14-post (full-hex match). VETOES 18: flips 0, rawok 18/18, legs
18/18. E00 5: RAW n+6 5/5. SWEEP 1172: flips 0, taglen frozen
1172/1172, legs 1172/1172 all 4, ident 995/1172 (=R14 count),
nondet 0.

R12CD verdict: NOT REFUTED — byte-frozen M30→M32, oracle legs hold.

Next: task3 trailing-short batch (u29 SHAPE-R-TRAIL) proof.
