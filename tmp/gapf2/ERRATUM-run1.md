# RUN1 VOID + ERRATUM (before run2)

Run1 status: VOID-CONFOUND. Kept: run-transcript.log + cells.jsonl. MOK 100% (66/66),
single-block 66/66 hold. All gain/TAKE reads discarded.

Confound C1 — unmatched tails: B tail = PRNG(seedB,32B); M tail = seg + PRNG(seedF,32-L).
Tails differ in 32-L bytes independent of match → Huffman-table churn dominates gain.
Evidence: R0-L03 +72, R1-L07 -21, R2-L06 -74 — sign flips, magnitude >> match effect.
Fix v2: single R=PRNG(32B); B tail=R; M tail=seg+R[L:]. Only first L bytes differ.

Confound C2 — literal-compressibility: M first-L bytes = context bytes (predictable) vs
B random → gain without take. Fix v2: PRIMARY discriminator = footer lit-delta
(litM <= litB - max(2,L-2)), SECONDARY tokM>=tokB, TERTIARY gain>=+2.
TAKE iff PRIMARY. Gain-only without lit-drop = HYBRID (Huffman effect, not take).

Deck erratum E1 — D=16384 infeasible at N=8192 (ctxlen 8160 < D). Crashed run1 cost battery.
v2 D set {256,1024,4096} (sb≈5,7,9 per S3.11: floor(log2(d+7))-3).
Cost slope still testable over 4 sb bits. Deck slope pred unchanged (+0.5/sb ±0.25).

v2 cost preds (D1024/D4096 interpolate deck rows):
- R0-D0256-L07 NOTAKE 0..+1 / L10 TAKE +3..+6; R0-D01024-L07 NOTAKE / L10 TAKE +3..+5;
  R0-D04096-L07 NOTAKE / L10 TAKE +2..+4.
- R3-D0256-L07 NOTAKE / L10 BORDERLINE-TAKE +1..+3; R3-D01024-L07 NOTAKE / L10 NOTAKE-bord 0..+2;
  R3-D04096-L07 NOTAKE / L10 NOTAKE 0±1.
- R5 all four NOTAKE, L10 gains 0..+1.
Main 66 preds unchanged (D=2048).

Verdict rules unchanged, plus: HYBRID rate reported; LADDER-CLOSED needs PRIMARY-based L*.
