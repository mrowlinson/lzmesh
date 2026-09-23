# OVERSHOOT PREDICTIONS2 — wave2 compressible T-bounds, committed pre-run

Wall: same as PREDICTIONS.md. Wave1 showed alph256→whole-RAW (A30+C9+B13-15+D04-06=45 cells), no COMP, over N/A. Root cause S5.3-step4 fallback. L0 COMP exact where compressible (B01,B04,B07,B10,B11,D01 6/6). L1/L5 deviation 8/8 as predicted. B12 miss (a64 L5 deviates where L1 exact).
Wave2: redo T1..T5 last/split with compressible alph4 seed9999 (fresh seed; alph4 COMP-proven FA). 30 cells E01..E30. L0 predict exact chain; L1/L5 predict DEVIATION (matches) with bounded over.
Formulas same: B=[16384,32768,62448..]. Full b0+7/19056 b1+6/35408 b2++6/65104. Tiny R9 sum11 tot2672 over-32757/-62437.
Flags: alph4 large predict 0x000a (lit HUFFMAN) accept 0x0008; tiny litc<=10 predict 0x0008. Bonus.
Collapse: predict NO collapse all 30 (L0 sums<62480; L1/L5 sums smaller). MOK all. Enc<<n (COMP, not RAW).

## E L0 exact (10 cells, alph4 seed9999, 0xE00)
E01 n16393 L0: 1blk [16393] b0F sum16399 over+15 tot19056.
E02 n16394 L0: 2blk [16385,9] b0+7 b1F 11/-32757/2672.
E03 n49161 L0: 2blk [16385,32776] b0+7 b1F sum32782 over+14 tot35440.
E04 n49162 L0: 3blk [16385,32768,9] b0+7 b1+6 b2F-62437/2672.
E05 n111609 L0: 3blk [16385,32768,62456] b0+7 b1+6 b2F+14/65104.
E06 n111610 L0: 4blk [16385,32768,62448,9] b0+7 b1+6 b2+6 b3F-62437/2672.
E07 n174057 L0: 4blk [16385,32768,62448,62456] b0+7 b1+6 b2+6 b3F+14/65104.
E08 n174058 L0: 5blk [16385,32768,62448,62448,9] b0+7 b1+6 b2+6 b3+6 b4F-62437/2672.
E09 n236505 L0: 5blk [16385,32768,62448,62448,62456] b0+7 b1+6 b2+6 b3+6 b4F+14/65104.
E10 n236506 L0: 6blk [16385,32768,62448,62448,62448,9] b0+7 b1+6 b2+6 b3+6 b4+6 b5F-62437/2672.
PASS E01-10: blocks+splits+every(sum,over,tot) exact. NO collapse. MOK. Enc COMP (<<n, ~n/4 for alph4 L0).

## E L1/L5 deviation (20 cells, alph4 seed9999)
E11 n16393 L1: DEVIATION. 1blk likely (absorb, n small) but tc>1 dc>0 litc<<16393. sum<B? over negative? tot follows r32. Splits N/A (1blk). PASS if tc>1 + root-caused + MOK + COMP.
E12 n16393 L5: same DEVIATION shape (tc/dc differ from L1).
E13 n16394 L1: DEVIATION. 1-2blk? L0 splits 2blk; L1 matches may absorb 1blk (like D03) or split 2blk with different ds. tc>1. PASS if deviation + root-cause.
E14 n16394 L5: same.
E15 n49161 L1: DEVIATION. 1-2blk? L0 2blk; L1 likely fewer blocks or same count diff ds. Full overs small (|over|<=50). Root-cause terms. MOK.
E16 n49161 L5: same.
E17 n49162 L1: DEVIATION. 2-3blk. Full overs small. Final over negative if absorb partial. MOK.
E18 n49162 L5: same.
E19 n111609 L1: DEVIATION. 2-3blk (L0 3blk). Overs small on full. MOK.
E20 n111609 L5: same.
E21 n111610 L1: DEVIATION. 3-4blk. Overs small. MOK.
E22 n111610 L5: same.
E23 n174057 L1: DEVIATION. 3-4blk. Overs small. MOK.
E24 n174057 L5: same.
E25 n174058 L1: DEVIATION. 4-5blk. Overs small. MOK.
E26 n174058 L5: same.
E27 n236505 L1: DEVIATION. 4-5blk. Overs small. MOK.
E28 n236505 L5: same.
E29 n236506 L1: DEVIATION. 5-6blk. Overs small. MOK.
E30 n236506 L5: same.
PASS E11-30: deviation from L0 splits/counts (tc>1 or ds differ) + full-block |over|<=50 (bounded overshoot, formula holds qualitatively) + tot=r32 exact (by construction, verify) + NO collapse + MOK + COMP (enc<<n). If any cell matches L0 exactly (no matches found), also PASS + note (like B11). Root-cause every deviation: which term (tc/lc/litc/dc) drives sum delta vs L0.
Residuals: report measured over minus L0 predicted over per block (for same block index, even if ds differ). Nail deviations >50 as MAJOR.

## Score wave2
Exact 10 (E01-10). Deviation 20 (E11-30). Combined with wave1: total 90 cells. Verdict OVERSHOOT-EXACT on L0-COMP set + deviation catalog L1/L5 + RAW catalog alph256.
Checkpoint: PREDICTIONS2 mtime precedes E*.bin/.lz creation.
