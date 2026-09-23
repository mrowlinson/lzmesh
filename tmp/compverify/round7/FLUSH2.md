# FLUSH2 — R7 task 2: SHAPE-R corpus (2026-09-17)

Probe `shaper.py` -> `shaper.jsonl` (124 cells), `SHAPER.txt`. Two
families (A = 0x41+i runs; B = LCG-offset runs). Legs: port tag,
self-exact, oracle-accepts (o_dec_p), p_dec_o, byte-ident, determinism,
header (ds,bo,fo).

- Sweep k2 (10 patterns) + k3/k4/k5/k8/k10 (6 patterns) x e01/e05/e09
  x 2 fams = 96 cells: port COMP 42/96, self 42/42, ORACLE-ACCEPTS
  42/42, p_dec_o 96/96, ident 96/96, nondet 0. Every COMP byte-identical
  with Apple; every RAW agrees RAW at equal length.
- COMP cells (7 patterns x 3 sels x 2 fams): (12,12) 25B, (20,20) 25B,
  (100,100) 25B, (300,12)/(12,300) 30B len-RAW, (12,12,12) 27B,
  (10x5) 31B. Headers equal both sides (bo==fo, no suffix).
- Lane pin EXACT: k2-12+12-e05-famA = 25B
  `01180000000e000e00 4142 0747 02 40 000200020002000000 ff`
  (ds24 bo14 fo14, lit 41 42, tok 07 47, len 02, modes 0x40,
  footer 2/2/2/0, END) — and oracle emits the SAME 25 bytes.
  SHAPE-R is Apple's actual shape for this class; no style delta.
- RAW-agree cells: small patterns (3,3),(5,5),(4,7),(3,12),(12,3),
  (3,5,8),(4x4),(4x8),(3x10) — both sides RAW, plen==olen. TIER gates
  align, not just port fail-closed.
- e00 exclusion: (12,12),(3,3,3) both-RAW ident; (100,100) port-RAW vs
  oracle-COMP 67B = lane-predicted open Huffman-lit gap (legal RAW).
- Vetoes: TIER-1 n6, TIER-2 n20, D==fo n15, short-run (12,2,12),
  boundary (11,11) x3 sels — ALL agree-RAW ident. k>10 (11x5):
  port-RAW vs oracle-COMP 47B = lane-predicted open (Huffman lane).
- Harmonic: u9 runs (22/64/100, e01/e05/e09) ident; u12 p2 fo==bo
  ident; u18 p9 fo==bo+5 ident; u15 aaba 28v29 nonident = carried
  U15-G4LONG style delta (pre-existing, unchanged).
- Zero crashes, zero nondet, zero misses in 124 cells.

VERDICT task 2: SHAPE-R CONFIRMED — 42/42 COMP byte-identical with
Apple across 2 families / 7 patterns / 3 selectors, oracle accepts
every byte. E1 k-run class closed; remaining open = k>10 + e00-Huffman
(both lane-predicted, fail-closed RAW).

Next: task 3 E2a split corpus (self + oracle-shape-match legs).
