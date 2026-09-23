# FLUSH2 — SHAPE-R12B corpus verdict (2026-09-17)

New shaper12b.py (45 cells) vs frozen M26 binary. Merge-T5 CONFIRMED cell-for-cell.

MERGE7 x e01/e05/e09 (21): port_COMP 21/21, SIZE PINS 21/21
(29/27/29/29/30/33/27 lane-predicted EXACT, zero misses), SELF 21/21,
ORACLE-ACCEPTS 21/21, p_dec_o 21/21, nondet 0, crash 0, ident 18/21,
plast=ff 21/21 (END-exact). Pre-merge these were RAW n+6 (merge-T5
M25-baseline reconstruction); post-merge COMP = 21/21 RAW->COMP flips.
- LIT3 (g2a/g2b/g11/leadg2/g2esc x3 = 15, the u23 risk point):
  SELF 15/15, ORACLE-ACCEPTS 15/15, p_dec_o 15/15, IDENT 12/15.
  Non-first lit3+extra0 is oracle-verified: every lit3 cell the oracle
  also frames COMP is byte-identical; the 3 non-ident are the g2b
  reverse-delta below (oracle accepts port's lit3 COMP byte-exact).
- LEAD11 (lead11/vetoadj x3 = 6, proven alphabet): legs 6/6, IDENT 6/6.
  The m25-shaper12-veto red pins assert oracle-REFUTED bytes: oracle
  emits byte-identical COMP 27B on vetoadj [X1,Y1,A12,B12] x3 sels.
- g2b [A9,X2,B9,C9] x3: port COMP 29B vs oracle RAW 35B (tag 00),
  all legs PASS both directions = merge-T5 reverse style delta
  CONFIRMED (S5.9.a both-valid; T6 reading stands, not a defect).

E00 x merge-7 (7): port_RAW 7/7, all legs 7/7 (L0 excluded holds;
g2esc-e00: oracle COMP 87B, port decodes PASS — L0-general gap, same
class as R9 lead1esc-e00).
VETOES x e05 (7): port_RAW 7/7, all legs 7/7 (trail/g3a/g3b/lead3/
tier2/tier1 all hold, oracle agrees RAW+ident; V-lithuf: oracle COMP
42B, port decodes PASS — Huffman-lane gap, fail-safe RAW, same class
as R9 V-lithuf).
EXTRAS x e05 (6): 4 COMP (E-g2lead2/E-g2multi/E-mix/E-g2long, all
byte-identical to oracle) + 2 both-RAW agree (E-trailg2 trailing-short
veto; E-g11lead lead[1,1]+interior[1,1] combo RAW on BOTH sides =
shared gate behavior, fail-safe, not a gap). Legs 6/6, ident 6/6.
FREEZE run22 x e00/e01/e05/e09 (4): COMP 23B pins 4/4, ident 4/4 (u9 frozen).

SHAPE-R12B VERDICT: PROVEN. G==2-gap k-run COMP live at 1/5/9,
non-first lit3 oracle-verified (accepts everywhere + identical where
oracle frames COMP), vetoes fail-safe, no crash/nondet. Only delta vs
Apple = g2b reverse style delta (port COMP / oracle RAW, both valid).

Next: full battery reruns + R9 diffs (FLUSH3), then COMP-VERIFY-R10.md.
