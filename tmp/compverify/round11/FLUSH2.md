# FLUSH2 — TOKREPEAT 21/21 ident + E2c veto proven (bandext: moves mapped)

TOKREPEAT (tokrepeat.py, 40 cells vs frozen M27): MERGE7 x e01/e05/e09 =
21/21 COMP, SIZE PINS 21/21 (25/27/26/24/26/30/32 lane-predicted EXACT,
zero misses — incl corrected singleton3 32), MODES PINS 12/12 (lead1/
solo 0x48 at off 14/13, len/esc 0x08 at off 15/19), SELF 21/21,
ORACLE-ACCEPTS 21/21, p_dec_o 21/21, nondet 0, crash 0, IDENT 21/21
(was 9/21 at R10; flips 12/12 sizedelta [0] fdiff [-1]; frozen 9/9
pinok 9/9). e00 x7: port RAW 7/7, legs 7/7 (lead1esc-e00 carried:
oracle COMP 87B, port decodes PASS — L0-general gap, same class as
R9/R10). Vetoes x6 e05: port RAW 6/6, legs 6/6 (V-lithuf carried:
oracle COMP, port decodes PASS — Huffman-lane gap). Extras x6 e05:
ident 6/6 — E-long (X1+A100+B100, R10 non-ident fdiff 5) FLIPPED ident
25B = unprompted generalization of the tok-REPEAT fix. No HEX/TAGDELTA
lines: zero non-ident COMP cells anywhere. U21-TOKREPEAT CLOSED.

E2C (e2c.py PRE=R10-frozen vs POST=R11-frozen vs live oracle):
Witnesses 7 x e01/e05/e09 = 21 cells: pins 21/21 (F1 RAW35, F2 4x8
RAW38, F3 RAW30, F4 RAW39, F6 KEPT COMP27, F5 RAW45, 6x6 RAW42), flips
18/21 (F6 x3 kept by design), SELF 21/21, ORACLE-ACCEPTS 21/21,
p_dec_o 21/21, ident 18/21 with identmatch 21/21 — the 3 non-ident are
F5 x3 (port RAW45 vs oracle COMP32) = lane-predicted E2b->E1 class move
(count-neutral, still ENC_DIFF, legs exact both directions).
Sweep 2132 (k=2 3..20, k=3 3..10, k=4 3..8, e05): preCOMP 316 ->
postCOMP 143, flips 173 = lane sweep EXACT (316/143/173); flip->RAW
173/173, flip-ident 173/173, flip-legs 173/173; band n24..32 (subset of
R5 E2c n24..37), rlastmax 9, inband 173/173, oracle-RAW 173/173; kept
min-rlast 10, badkept 0, kept-ident 143/143; VETOEXACT 173/173
(pre-COMP + rlast<10 + inband => flips, no exceptions).
Bandext 116 (k=2 a21..28 x b3..12 + k=3 long, n24..39): preCOMP 106,
flips 82, kept 24 (min-rlast 10, badkept 0, ident 24/24). Flips split:
39 ident (oracle RAW, E2c closure) + 43 F5-class E2b->E1 moves (port
RAW vs oracle COMP, k=2 a>=24 or k=3 a>=18 — long-first-run shapes
where Apple keeps a different COMP packing, S5.7/S5.8 territory per
lane); legs 82/82 ALL PASS both directions. Move is the lane-predicted
fail-safe-RAW outcome (S5.9.a both-valid), not a defect; count-neutral
vs E2b. E2c veto LIVE + boundary-exact (rlast 9/10 knife-edge holds on
2250 sweep cells, 0 violations).

Next: full corpus reruns + R10 diffs (FLUSH3), then COMP-VERIFY-R11.md.
