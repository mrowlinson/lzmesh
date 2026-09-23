# RES_W2 — flushed. 20 cells. log: logs/w2.log

2a hash-steps (E01 total-size dependence via hb): ALL pairs show NO step.
- S1/S2 (2047/2048): tok sha 1c405d104b70ac5e IDENTICAL (n=36), lanes identical, elen 834=834. Only litc +1. → P1 X (no DIFFER).
- S3/S4 (4095/4096): tok sha 337c726ebebc23a6 IDENTICAL. → P2 X.
- S5/S6 (8191/8192): tok+dist sha IDENT (7b7ab4d5, 78ce3b89); len sha differs tail-only (n=201 both, +1 content byte in escapes). Lanes ±1B. → P3 ~ (no step ✓, byte-ident over-predicted).
- S7/S8 (16383/16384): b0 ALL FOUR sym-shas identical + same counts/lanes/ds=16161 → b0 bytes identical, diff isolated to b1 (ds 222→223). Prefix-causal across total-size change. → P4 P.
- Verdict: E01 shows ZERO total-size dependence at 2047/4095/8191/16383. E01 hb effectively constant (clamp model unobservable from outside; consistent w/ E05 no-dependence note). Item (4) hash-step sizes CLOSED as NO-STEP (E01 leg).
- P5 P: 8/8 MOK walk-exact.

2b estimator spend=litc+lc+tc+5dc vs budget (non-final blocks only):
- W2E2b0: 16391 (+7). W2E3b0: 16391 (+7). W2E3b1: 32774 (+6 vs 32768). W2E4b0(E05): 16388 (+4). W2E4b1: 32772 (+4). W2S7b0: 16370 (−14).
- Single/final blocks exempt (input-ended): W2E1 15061, W2E5 6353, W2E3b2 33853.
- → P6 ~ (holds ±16 for text; rand-a8 −14 within bound! |−14|≤16 P actually. P6 P: all 4 budget-limited E01/E05 text + 1 rand within ±16. Single-block cells out of scope by design error, correctly exempt.)
- P7 P: E00b0 spend=16391=ds+6, ds=16385 replicates W1M6b0 exactly (also W2E6b0 ds=16385 tc1 lc5 litc16385 dc0).
- P8 P: E01b0 ds 216716 (text) >> 16384.
- Verdict: estimator formula SUPPORTED, slack two-sided [−14,+7] (n=6). Exact stop-rule attribution → B5-predictor scope, stays OPEN there. Item (5) CLOSED-as-fit.

2c fresh-22 (E01 pure run):
- n=18,20,21 → RAW elen 24,26,27 (=n+6) ✓ P9 P.
- n=22,24,26 → COMP elen=23 all, modes [1,1,1,0] tc1 lc1 litc1 dc0 rs=0 ✓ P10 P.
- Gate exactly 21|22, same as E05 → level-independent ✓ P11 P.
- Item (6) fresh-22 gate CLOSED. Bytes: n21 `00 15 00 00 00 41*21 ff` (27B); n22 COMP 23B (fo=12, all-REPEAT/RAW, empty bitstream).

Items: (4) CLOSED (no-step), (5) CLOSED-as-fit, (6) CLOSED.
