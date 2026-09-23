# F1 wave logs WJ–WJ5 (true-rep0 program; MOK=1 all; walk=True all)

## WJ-bx backext proper-cap (p=56; k=8,9,10)
- F1-J01/02/03: EXT-8/9/10 FULL (starts 48/47/46, ml 20/21/22, d40). pred CAP-7 wrong
  ×3. Cap is NOT 7.

## WJ-bx2 (p=72; k=12,16,20,24)
- F1-K01..04: EXT-12/16/20/24 FULL (starts 60/56/52/48, ml 24/28/32/36). No cap to 24.
  C1: "up to 7" FALSIFIED; extent = to-mismatch (≥24).

## WJ-bx3 (D0=40, confounded: M0src-late shadows M1 in probe)
- F1-K05/K06 (k=5/2): TAKE-extended. F1-L09 (k=0 control): TAKE (pred LAZY wrong) →
  M1 shadowed (probe→M0src-tail 131 > M1src 111). CONFIRMED probe-recency (reverse);
  immediacy UNPROVEN here → bx3b.

## WJ-bx3b (D0=150, M1 most-recent; M1 (60,23) Δ+11)
- F1-M04/M05 (k=5/2): BACKEXT5/2 TAKE-extended (starts 165/168, d150).
- F1-M06 (k=0): LAZY+1 (60,23). Control ✓. Take-immediately CONFIRMED (Δ+11 ignored
  iff backext triggers). C1b CLOSED.

## WJ-s6 step6/H-path edge (L0=20, rep1-60; Δ=-1,0,+1)
- F1-J04: TAKE ✓. J05 (Δ0): TAKE (pred LAZY wrong). J06 (Δ+1): LAZY+1 (60,21,new) ✓.
  Edge 0→+1. Model: 4Δ > ΔC+4 (ΔC=-2): 0>2 F, 4>2 T ✓.

## WJ-s6b nvn edge (L0=16, fresh130; Δ=0,+1,+2)
- F1-K07/K08: TAKE ✓✓ (Δ+1: 4>4 strict-FAIL ✓ operator). K09 (Δ+2): LAZY+1 ✓.
  Model: 4Δ > 0+4: 0/4 F, 8 T ✓. C3(+5)/C4(4x)/strict> CLOSED (2 dist-pairs agree).

## WJ-s5 (L0=9, believed-rep0; side (90,8) TAKEN → actually rep1)
- F1-J07 (Δ0): TAKE ✓. J08..J13 (Δ+1..+6): ALL LAZY+1 NEW-coded (pred TAKE ×3 wrong
  for +1..+3). = H-path data (rep1), consistent w/ s6 (Δ≥+1). s5b redid as true-rep0.

## WJ-s5b TRUE rep0@+1 (D0=120 aligned; L0=9; Δ=0..+6 + L01 Δ=-1)
- F1-K10 (Δ0): LAZY+1 (60,9) REP-coded (tie wins!). pred TAKE wrong.
- F1-K11..16 (Δ+1..+6): ALL LAZY+1 REP-coded ✓. F1-L01 (Δ-1): LAZY+1 (60,8) REP ✓?!
  rep0@+1 wins Δ≥-1 (floor; -2 untestable: M0-tail len8 shadows). ALL REP-coded.
  C5(+4-as-rep-penalty): FALSIFIED (no +4 bar); rep0-bonus huge (C_rep0<4 units).

## WJ-s5d L0-hunt (TRUE rep0, Δ+3; L0=4,5,6,7,8) + M03 (L0=3)
- F1-L04..L08: ALL LAZY+1 REP-coded. F1-M03 (L0=3, no rival): LAZY+1 (60,6) REP.
  No L0-gate on REP-coding without rival (3..9 all REP). Short-path (coding) DEAD;
  rival-gate stands (K25/K27 NEW iff rival+M0-3).

## WJ-s7 (L0=9 +2, believed-rep0; side (90,7) TAKEN → rep1)
- F1-J14..18 (Δ+4..+10): ALL TAKE (pred LAZY ×3 wrong for +8..+10). rep1@+2 never
  (step7 = rep0-only ✓ consistent). s7b redid as true-rep0.

## WJ-s7b TRUE rep0@+2 (D0=120; Δ=+1..+10 + L02 Δ0 + L03 Δ-1)
- F1-K17..24 (Δ+1..+10): ALL LAZY+2 REP-coded. F1-L02 (Δ0): LAZY+2 (60,9) REP
  (pred TAKE wrong). F1-L03 (Δ-1): TAKE ✓. Edge -1→0. C6(+8-as-penalty):
  FALSIFIED; +2 rule = +1 rule + 1Δ (literal-cost +4 exactly).

## WJ-ord (L0=9/16; recency)
- F1-J19 (tie-early rep14v120): LAZY+1 rep0-14 REP-coded ✓. (Prelude: (30,8)@51
  taken = first min8 evidence; S0-extended len25.)
- F1-J20 (tie-late rep14v20): LAZY+1 fresh20-14 NEW ✓. → probe-recency (not ORDER).
- F1-J21/J22 fresh-only controls: LAZY+1 fresh (130/20) NEW ✓✓ (probe finds alone).
- Preludes: len8 taken ((20,8),(130,8)) ✓ floor evidence.

## WJ-nvn (L0=16 nvn Δ+4/+8)
- F1-J23/24: LAZY+1 (130,20/24) NEW ✓✓. (Superseded by s6b edge.)

## WJ-code (L0=3, sides dead, TRUE rep0 + rival)
- F1-K25 (tie-early rep14v100): LAZY+1 rep NEW-coded (pred REP wrong).
- F1-K26 (tie-late rep14v20): LAZY+1 fresh20 NEW ✓ (recency ✓).
- F1-K27 (rep14 v fresh10): LAZY+1 rep NEW (pred ?; rep-longer wins).
- F1-N01 (tie-small 6v6, Δ+3): TAKE M0 (M0-3 wins!). Rival+M0-3+Δ3 loses.
- F1-N09 (tie 12v12, L0-9, Δ+3): LAZY+1 rep12 REP-coded. Rival+M0-9+Δ3 wins.
  → rival-gate = M0-3-specific: (rival+M0-3): win-edge (+3,+11], NEW-code (K25/27);
  else rep0-wins REP-coded. OPEN-micro (edge + mechanism).

## WF-b2 S2046: enc 345 (same-class). Byte-diffs = Huffman coupling (see WF-b3).
## E05vE09: 37/37 paired cells byte-SAME (all waves). L9-full: zero divergence.
