# GAPLOG-u6g — racer G (D-B1/B2/B3 fetch chain)

Owner: u6g. Wall: SPEC-v2 + lane + AUDIT + reports only. No port-source, no evidence.
Sibling: u6b alive (D-B4/D-B5 + ss_byte replay LANDED, do NOT redo).

## Checkpoint 0 (flush-fast)
- Read: AUDIT.md (D-B1/B2/B3 + D-B4/B5), OPEN-FIXES.md, lzmesh_dec.c (head+mid),
  lzmesh.h, SPECFINAL-v2.md S1-S7 + App A-E, AMENDLOG.md, FUZZDEC.md, COMP-VERIFY.md.
- Pending reads: dec.c tail (sizer), GAPLOG-u6b (avoid redo), FUZZPERF.md,
  appendices (E-AMEND2), DECISIONS.md (path TBD).
- Plan fix-first order: D-B1 root alone → flush → B2 → flush → B3.
- D-B1 root = Q3 index-at-END (LANDED by u6b lanes_parse) + Q4 header chain
  + S3.7 tables (OPEN: Huffman fetch FAILs). B2 (decode_len/lit_run/match_len)
  + B3 (suffix i%8) appear LANDED in file — verify vs u6b log before touching.

## G-u6g choices (TBD)
- None yet.
