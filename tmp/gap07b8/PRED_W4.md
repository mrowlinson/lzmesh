# PRED_W4 — locked before run
Basis: S5.8.3 (39-threshold), S5.4 budgets, S5.6.b (pad-zero), S5.5 test4.

4a rem≤39 cap (W4R1..R5; E00 text-s2 n=111601+R, R=30,36,39,42,45; b0..b2 ds 16385/32768/62448 formulaic):
- P1: b0..b2 ds exactly 16385/32768/62448 in all 5 (E00 ds formulaic).
- P2: R=30,36,39 → MERGED (nblk=3, no tiny trailing block); R=42,45 → SEPARATE final block (nblk=4, last ds=R or R-ish). Threshold exactly at 39|42 (i.e., rem≤39 merges).
- P3: separate-finals are RAW (E00 tiny → fallback).

4b final≠full (W4F1..F3; E01/E05 text-s2 4594304/4994304):
- P4: all nblk ≥ 7; non-final 62K-level blocks spend within ±16 of 62448; final block spend < 62448 − 1000.
- P5: final tc < full-block tc at same level; modes same family ([1,2,2,2] E01).
- P6: F1/F3 (E01 vs E05 same n) nblk differ ≤1.

4c contents/step4/pad (W4H1,H2 sweep; W4S manual lldb; W4P1,P2 sweep+padcheck):
- P7: H-census: lit u≈31 maxl 6..7; tok u ≤ 15 maxl ≤ 6; len u ≥ 50; dist u ≥ 20 (text/matchdist carriers).
- P8 (lldb): br on msh_encode_buffer hits under E01 encode; record regs + dispatch note. step4-code-site stays OPEN (needs symbolized target per 03§7.7; out of B8).
- P9: padcheck: ALL unused lane-tail bits == 0 on both cells (S5.6.b), every H block.

4d window-END (W4W1..W5; tailmerge n=30000 E01 tails 64,70,106,112,158):
- P10: ≥1 last-block shape flip across the ladder (COMP/RAW or nblk or counts step) locating ≥1 of 67/109/158; exact point via overflow if found. (Locate-mode; null result also recorded.)

4e tot65186 (W4T1,T2; E01 text-s2 65180, 65192):
- P11 (null pred): nblk equal, b0 bytes identical (prefix-causal, smooth trend). Anomaly → OPEN + overflow.
