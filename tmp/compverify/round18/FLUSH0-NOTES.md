# R18 scratch (FLUSH0, 11:44) — DUT=M34 (enc-u30 SHAPE-R-TC1 merged, 5158 lines)

WALL: read_file-only outside round18. No base search. No oracle_probe,
no lane/evidence contact. Port-built binaries + in-allow docs only.
Oracle/lane legs: EXPECTED WALL-BLOCKED (no oracle_probe rig);
port-side first-hand legs = SELF + GOLDEN-byte + FRAMING-spec + DETERM.
M34-T5 279/279 (oracle live at merge) = second-hand oracle record.

In-allow reads done: SPECFINAL-v2 (1222L) + AMENDLOG (full) + R17 +
R14 + DECISIONS (1299L, M1-M34) + GAPLOG-u30 + AUDIT-R16 + P1 + Q3.
Pending: APPENDIX-H-PROOFS try (specfinal appendices in-allow).

TC1 goldens (GAPLOG-u30 Task 3, run-structures fully specified):
C1 [X1,A30,Y1] n32 26B R1 m40; C2 [A20,X1,B20,Y1,Z1] n43 29B R2 m40;
C3 [X2,A30,Y1,Z1,W1] n35 30B R3 m00; C4 [A20,X1,B20,Y1] n42 28B R1 m40;
C5 [X1,A300,Y1] n302 30B 5B-len-esc m00; C6 [Y1,A30,XY*4] n39 34B R8 m00.
Vetoes: V-tier2 [A12,X1,B12,Y1] n26 RAW27 (bo17, TIER 27>26).
Sweep: 180 cells (4 live-cfg x R x 2 trail-pat x 3lv) -> 123 flip.

TRAIL durability pins (M32-T5): T1 n31 25B R1 / T2 n42 28B R2 /
T3 n33 28B R3 / T4 n41 27B R1 / T5 n301 29B / T0 n28 28B / T9 n39 34B.
R12CD pins (M30-T5): A1 n33 27B / B n35 30B / C n36 31B / LR n33 30B /
E n315 34B / VETO n31 30B. Exact lane input bytes NOT in-wall ->
reconstruct per structural spec, sizes as pins, gaps honest.

L1 ticket (AUDIT-R16 T1): u23/M26 e01 skew, S5.7c L1-row arbitration.
R18 Q: does M34 move L1 rows? Port-side: PINSEL e01/e05/e09 uniformity
+ prior-shape freeze at e01 + p31-periodic e01 shape (M21 family
tile(bytes(range(p))) n100 -> port 60B e01 style-delta durability).

Primes r0l/r3c/x8vo: zero hits in all in-allow reads so far (same as
R17 SCOPE NOTE). Re-check BLOCKED unless H-PROOFS defines them.

Next: build (make all + unit) -> port_cli usage -> scripts -> census.
