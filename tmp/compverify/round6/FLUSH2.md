# FLUSH2 — R6 task 2: SHAPE-P-SUF corpus (2026-09-17)

Probe `shapesuf.py` -> `shapesuf.jsonl` (175 cells), `SHAPESUF.txt`.
Two families: A = merge family tile(bytes(range(p))); B = independent
LCG-offset family. Legs: port tag, self-exact, oracle-accepts
(o_dec_p), p_dec_o, byte-ident, determinism.

- FamA sweep p9..32 x n100 x e01/e05/e09: 72/72 COMP (was 0/72 RAW),
  self 72/72, ORACLE-ACCEPTS 72/72, p_dec_o 72/72, ident 71/72,
  nondet 0. Single NONIDENT = p31/e01 (port 60B bo44/fo49 vs oracle
  61B bo45/fo50) — merge T6 delta reproduced EXACTLY.
- FamB sweep (independent family): 72/72 COMP, self 72/72,
  oracle-accepts 72/72, ident 72/72 — full parity, stronger than lane's
  70/72 (lane's 2 RAW were its family's p27 slots-dirty; both my
  families slots-clean everywhere at n100).
- Boundaries: p9n35 RAW / p9n36 COMP both fams x e01/e05/e09; p9n36
  layout EXACTLY lane-predicted (ds36 bo21 fo26, 37B = fo+11) and
  byte-identical with oracle. p32n58 RAW both; p32n59 input-dependent
  (famA port-RAW fail-closed vs oracle-COMP; famB COMP ident) —
  matches merge note (G4 rep2-live, input-dependent).
- Len-esc: p12n200 41B (lc2) + p9n400 42B (lc6) COMP, byte-ident both
  fams, headers equal. L0: p9/p32 n100 e00 port-RAW by design
  (oracle COMP for p9 = open Huffman gap, legal RAW); all legs PASS.
- G4-short (AABCDEFGA n40): port-RAW by design vs oracle-COMP, PASS.
- Harmonic guard: p2/p4/p6 fo==bo (u12 shape frozen, byte-ident),
  p12 fo==bo+5 (u18 shape, byte-ident). p<=8 never reaches u18_emit.
- Zero crashes, zero nondet, zero misses anywhere (175 cells).

VERDICT task 2: SHAPE-P-SUF CONFIRMED — 70/72-class claim exceeded
(72/72 both families here), oracle accepts every port COMP byte-exact,
p31/e01 take-point delta the only non-ident (both sides decode exact).

Next: task 3 e00-REV8 + ZA-417 spot-checks (wrap-mutant forges).
