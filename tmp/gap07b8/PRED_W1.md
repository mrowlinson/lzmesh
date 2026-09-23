# PRED_W1 — locked before run
Basis: S5.7.c (E01 fast path, no lazy), S5.5 (mode tests), S5.4 (budget double→cap), S3.8 (H header).

1a multi-H (W1H1..H8):
- P1: huff_dump OK on every H-bearing block (8/8 cells ≥1 OK). n == footer count exactly.
- P2: text/per cells show lit-H + tok-H or tok-REPEAT; rand-a256 shows lit-H only, tc≤8.
- P3: rerun W1H1 twice → identical esha (determinism).
- P4: ib in 1..23 on all; lane7 = pay−sum(lanes0..6) ≥ 0.

1b caps (W1C1..C6):
- P5: all tc<0x4000 and lc<0x4000 (hard caps hold E01).
- P6: max tc on noisy W1C1/C2 (rand) vs text W1C3: rand tc < text tc (few matches in noise).
  Actually E01 on pure noise: tc small (≤10/block), litc≈ds. text: tc in hundreds.
- P7: E00 cell W1C5: tc==1 per block (no match finding; only terminator), dc==0 all blocks.
- P8: matchdist W1C6: dc≥1, E01 finds the planted long match (single hash probe suffices).

1c 1M-text (W1M1..M6):
- P9: nblk ≥ 8 all (1M >> steady ~53K/block).
- P10: ratio ladder: E00 > E01 > E05 > E09 strictly (same seed s1: M6>M1>M4>M5).
- P11: E01 seeds s1..s3: nblk equal or ±1 (mutation light).
- P12: all 20 cells MOK=True, walk=True, dssum==n, endpos==elen−1.
