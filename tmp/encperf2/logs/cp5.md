# cp5 CHECKPOINT — (c)(d)(e) done, all forensics VERIFIED

## (c) morphs
C1 L6->L5 (zeros-chunks {1,5,9,13} to period; chunks 3,7,11,15 already period = no-ops):
- singles (4 real: c01,c05,c09,c13): ALL DIFFER (+9 x3 @140/149B; c13 +7 @147/154B)
- pairs (all 6: 01_05,05_09,01_09,01_13,05_13,09_13): ALL IDENT (131B)
- triple (01_05_09): IDENT (115B)
RULE: >=3 zeros-chunks DIFFER, <=2 IDENT (count, not position; all 6 pairs agree).
c09 relocation: E05 t7 d=32768 len12288 vs E09 t7 d=32767 len4095 (+9, off-by-one, new span).
c13: E05 t7 d=16384 len16384 vs E09 d=16383 len4095 (+7). Signature invariant: off-by-one d, len-4095 zeros match.
C2 value sweep: code-1468 byte1467 8 values ALL DIFFER (+1 x6: 78,20,64,36,0a,69; -1 x2: 00,ff).
a64-34633 byte34632 4 values ALL DIFFER (+1 x3, +2 vff). Verdict: LENGTH-driven, value-insensitive.
Match bytes proven: d=8 'int '=='int ', d=1166 '(int'=='(int'. Tail ' f26(int whil'.

## (d) forensics (diff_tok, hdec replay PROVEN bytes-exact all 9 pairs + L6 tchan cross-check)
M1 p+1-deferral (E09 lr = E05 lr +1, match 1B later): code-1468 (d8v1166 len4, +1), F070 (d120v2176 len3, -1),
alpha8-t19 (d13v163 len4v3, cascade -436), code64K-t234 (d1676v743 len5v3, cascade -50), textwords-t46 (d280v414 len6v3, cascade +132).
M2 first-hit/table-width (same lr, different d; or far match E05 blind): L6 (d16383v16384, +9), c09 (d32767v32768, +9),
c13 (d16383v16384, +7), a64-34633 (far d32971 len5 replaces terminator, +1), F015 (ND d6v rep d7, cascade +2).
Propagation: a64-blk0 SAME + F070-blk1/2 SAME (contained/self-heal); alpha8/code/tw/F015 cascade + split shifts.

## (e) tight15 (15 trials): flip IDENT-vs-DIFFER same trat (code 3.593=3.593; a64 1.401v1.393) => flip costs ~0.
Anomalies resolved: sz_tw_1M 0.946->1.057; F005 0.98->2.269; sz_a8_1M 2.815->1.083 (large-input box noise).
Next: ENCPERF2.md + final report.
