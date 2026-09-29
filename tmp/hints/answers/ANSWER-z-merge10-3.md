# ANSWER-z-merge10-3: holdout union adjudication — 3 lane-SAME, 1 EVO (interaction flag)

VERDICT per holdout row (merged-hold 3008 cells: 7->4 NEW 0, LANE-Z-MERGE @
9e7903ab; filed findings byte-match fresh on all 4 hold rows):

- s17 e01 (L1CUT conv): HEALED lane-SAME. L1CUT's s18-e01-class conv survives
  TC0+duel rules. expect-move CORRECT (move = heal).
- s17/s18 e09 (duel flips): HEALED lane-SAME. Duel's holdout e09 flips survive
  TC0. expect-move CORRECT.
- s17-sp e05/e09 + s18-n256 e01: PERSIST byte-IDENTICAL to base. expect-SAME
  CORRECT. (Later healed wave-AA by sparse u30-decline + fallback bit0.)
- s18-n65536 e01: EVO gap +8->-9 (p_sha e33607fa97d1432a = filed EVO EXACT).
  CROSS-RULE MOVE = interaction flag. Takes-frame: e01 takes move under the
  4-rule union vs e01pair-alone conv (fd16->71). expect-SAME WRONG here only.
  (Later healed wave-AA by e01big fixpt takes-heal — EVO resolved, not carried.)

TC0-alone was holdout-neutral 7/7 SAME, so the s18-n65536 EVO implicates
L1CUT x TC0/duel composition on e01 takes, not TC0 alone.

BEDS: tmp/verify-z/merged-hold (4 rows) + tmp/verify-y/m9-hold base-7 +
lane hold-ship summaries (tmp/z-duel, tmp/z-e01pair, tmp/z-s13take).
