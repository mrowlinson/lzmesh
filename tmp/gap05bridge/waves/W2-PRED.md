# W2 PRED — BEHAV-FORGE-B (30 cells). Committed pre-run.
All encoder cells: round-trip decode+MOK PASS expected (Decode+MOK rule).
Leg host27, selectors E00/E01/E05/E09. enc harness explicit-scratch dumps.

## R S5.5-test-4 + rollback (12)
- R00 rand1K s0 L5: pred ≥1 substream RAW via test4 (flat dist), round-trip PASS.
- R01 zeros1K L5: pred REPEAT modes (test2 single-val), PASS.
- R02 text4K L5: pred ≥1 HUFFMAN, PASS.
- R03 rand10K L5: pred RAW modes, PASS.
- R04 rand100 L5: pred single block, modes recorded (likely RAW/small), PASS.
- R05 rand500 L5: pred modes recorded, PASS.
- R06 rand2K L5: pred modes recorded, PASS.
- R07 rand8K L5: pred modes recorded, PASS.
- R08 text4K L0: pred literals-only parse, higher enclen than L5, PASS.
- R09 text4K L5 x2: pred byte-identical outputs + scratch-identical (determinism), PASS.
- R10 text4K NULL-vs-explicit scratch: pred same bytes, PASS.
- R11 rollback-residue: test4-RAW (R00) vs test3-RAW (small-count) encoder scratch + output lanes: pred output lane pads zero both (S5.6.b), scratch lane region zero beyond counts (overwritten per S5.5.b). Stale-found → OPEN + bytes; clean → CLOSED.

## T symbol-stale survey (10)
Per cell: lane pad-bits census (pred all zero S5.6.b) + decoder-scratch slack/stale nonzero map (zeroed pre, dump post).
- T00 text4K L5: pads zero. slack recorded.
- T01 rand4K L5: pads zero / no-HUFFMAN-note.
- T02 zeros4K L5: REPEAT, no HUFFMAN pads.
- T03 binary-pat4K L5: pads zero.
- T04 text4K L0: pads zero / modes recorded.
- T05 text4K L1: pads zero.
- T06 text4K L9: pads zero.
- T07 text4K(seed1) L5: pads zero.
- T08 text200K L5 multi-block: pred stale-carryover nonzero beyond current counts (prior-block residue). Found → rule-fit attempt; absent → record clean.
- T09 rand200K L5 multi-block: same as T08.

## Q Q-DC2-1 asymmetry search (8)
- Q00..Q03 single-match: base rand2K + 100B copy at D=256/1K/4K/16K (base sized to fit; 16K needs 20K base — use base 20K for all, copy at D). pred enclen monotonic non-increasing as D shrinks; absolute values recorded; 391/446 sought (pred: observed-or-OPEN).
- Q04..Q07 swap-symmetry: inputs AB vs BA (A=text1K,B=rand1K halves; two seeds): pred enclen(AB)≠enclen(BA) (prefix-causal parser); pairs recorded; 391-vs-446 match sought.
Q verdict: CLOSED if 391/446 reproduced with construction; else OPEN with search bounds + curves.
