# PRED_W3 — locked before run
Basis: S5.5 tests 1-5, S5.7.c ladder, S5.3 fallback, S5.4 budget.

3a S5.5 (W3T1..T6):
- P1: T1 (ABAB n=80 E01) single COMP, litc=2 modes_lit=0 (test3: 2 distinct, count≤10 → RAW).
- P2: T3 (run25) modes [1,1,1,0] (test2 REPEAT ×3, test1 dc0→RAW).
- P3: T4 (rand-a256 n=30) single RAW elen=36 (S5.3.4 fallback).
- P4: T6 (text12) single RAW elen=18.
- P5: test4 footprint EXISTS in corpus: smallest multi-distinct RAW-mode substream with count>10 has count ≤ 200 (scan W1–W3 logs + T2/T5 byte-region distinct census).
- P6: T2/T5 modes observed, no firm pred (lit-H iff litc>10 & H wins).

3b ladder fair-seed (W3L1..L6):
- P7: L1 esha == e599fb7f4294ff36 (==W2E3, determinism), L2 esha == b2fd8ee247af63c2 (==W2E4).
- P8: text1M-s2 strict: elen L3 < L2 < L1 (E09<E05<E01).
- P9: rand64K-a8 strict: elen L6 ≤ L5 ≤ L4 with ≥1 strict (predict L6<L5<L4).
- P10: all MOK; E05/E09 b0 ds differ from E01 b0 (different parse → different split).

3c >1M (W3B1..B4):
- P11: B1 (E01 text2M) nblk 5..7, ratio 0.02..0.035.
- P12: B2 (E01 text4M) nblk 9..13.
- P13: B3 (E01 rand2M-a256) single RAW elen=2000006.
- P14: B4 (E05 text4M) nblk within ±2 of B2.

3d E00-106/186 (W3N1..N4; E00 text-s1 n=100,112,180,192):
- P15: N1 RAW (tiny → fallback), N4 COMP (text compressible at 192B).
- P16: ≥1 RAW/COMP or mode flip located among N1..N4 (106/186 neighborhoods informative); exact flip point may stay OPEN (bisect = overflow if budget allows).
