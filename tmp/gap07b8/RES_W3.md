# RES_W3 — flushed. 20 + 12 overflow (X6/Y3/Z3). logs/w3*.log

3a S5.5:
- P1 P: T1 ABAB80 → COMP litc=2 modes_lit=0 (test3 RAW). flags=0248 modes [0,1,1,1].
- P2 P: T3 run25 modes [1,1,1,0] exact (2×REPEAT + dc0-RAW).
- P3 P: T4 rand30 → RAW elen=36. P4 P: T6 text12 → RAW elen=18.
- P5 P: test4 footprint: T5 lit RAW n=51 u=44 (multi-distinct, count>10 → H-tried-and-lost). Min-observed test4 count=51. tok RAW n2 u2 + len RAW n3 u3 = test3 pair. Byte-cursor exact: 51+2+3+1=57=bo−9 (S3.2.a ✓).
- P6 obs: T2 text100s2 → RAW (weak matches + H overhead lose); T5 modes [0,0,0,1] all-RAW/REPEAT + orphan rs=5 ib=1 bitstream (3rd instance: bitstream w/o H allowed).
- Item (7) S5.5-test3-vs-4 CLOSED: test3 exact (counts 2,3 → RAW), test4 exists (count 51 u44 → RAW). Test4 lower edge ≤51 (tighter bound OPEN, needs carriers with counts 11..50).

3b census:
- P7 P: L1 esha=e599fb7f ✓, L2=b2fd8ee2 ✓ determinism.
- P8 ~: L2(26947) < L1(26996) ✓ E05<E01. But L3 == L2 BYTE-IDENTICAL (esha b2fd8ee2): E09 adds nothing on text1M-s2. Strict ladder FAILS at top.
- P9 X (inverted!): rand64K-a8: L4 E01=26255 < L6 E09=29792 < L5 E05=30252. E01 WINS on noise (E05 finds 2702 toks vs E01's 569 in b0 — lazy matches cost more than they save). E09<E05 (deeper search helps slightly, still loses to E01).
- P10 P: b0 ds differ per level (text 216716/217238; rand 16161/9508/10022).
- Item (8) E01-vs-E05/09 census CLOSED: E01<E05≤E09 on text (E05==E09 here); E01 strictly best on a8-noise. Level ordering is CONTENT-DEPENDENT, not monotone.

3c >1M:
- P11 ~: B1 nblk=4 (pred 5..7; ratio 0.0257 ✓). ds 216716/409074/779694/691668 — budget-proportional (b2/b1 ds ≈ 62448/32768=1.906 ✓).
- P12 X: B2 nblk=7 (pred 9..13). Cause: 53K/block figure is RANDOM-alphabet steady state (S2.9.c); text @0.026 → ~780K/block. My misapplication, recorded.
- P13 P: B3 single RAW elen=2000006. P14 P: B4 nblk=7 == B2.
- Item (9) >1M CLOSED: linear scaling, prefix-stable b0 (B1/B2 b0 == W2E3b0 bytes: ds216716 tc2477...), E05 same nblk.

3d E00 edges + XYZ bisect (E00 text-s1):
- N1 100 RAW, N2 112 RAW, N3 180 COMP, N4 192 COMP. P15 P, P16 P.
- Bisect: 120 RAW; 124,128,132 COMP; 121,122,123 COMP → FLIP F=121 EXACT (120→RAW elen126; 121→COMP elen122 modes [2,1,1,0]).
- Q1 P (single transition), Q2 X (F=121, below (136,160] guess), R1 P-vacuous (all COMP), R2 X, S1 P-vacuous, S2 X (F=121 not 122).
- Items (10) E00-106B OPEN-ish: no flip at 106 on text-s1 (100,112 both RAW; nearest flip=121). "106B" may be other-gen threshold. (11) E00-186: 180,192 both COMP (same side); flip=121 covers this leg — 186 not special on text-s1. Mark (10)(11) PARTIAL: text-s1 flip=121 exact; gen-dependence of flip point OPEN.
