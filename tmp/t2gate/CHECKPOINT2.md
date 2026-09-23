# CHECKPOINT2 — original deck executed (black-box 49/49 runs). lldb pending.
NUMBERS: REFUTED (generator variant differs: OUR b0+b1=31520 vs pred 31552; OUR B1spend 32770 vs 32769).
MECHANISM SHAPE so far: holds everywhere testable.
- B0 spend 16390=0x4000+6, B1 32770=0x8000+2: budget+small x2 budgets. bytes identical ALL cells.
- clamp: 19/19 non-final k>=2 spends in [62448,62553] = 0xF3F0+0..5. sticky across B2..B20. B2<0x10000 strict.
- tail: all A/B lens (tails 32..50) -> split nb3. consistent w/ tail>=9 rule, edge untested (needs OUR t8/t9).
- B tail-muts: B0/B1 FNV UNCHANGED (tail bytes do not move cut). MOK 53/53 so far... (all runs MOK 1).
- S01 PASS exact. nb ranges D01..D07: 7/7.
strict fails: A01..A09 nb (all nb3, pred nb2); A10..A19 B2raw (t+32 shift); B01..B04 nb; B05..B08 B2raw;
C01..C03 flip-pattern; C07..C10 nb; D06/D07 window edge (62448 == 0xF3F0 exactly, open-interval miss by 1 tick).
passes: A10..A19 nb (=nb3, 10/10); B05..B08 nb only; C04..C06; C11..C14; D01..D05; S01; GLOBAL-GHOST pending verify.
next: GATE2.md addendum (OUR edge 31528/31529) -> G2 runs -> lldb find + L1'-L4' -> T2GATE.md verdict.
