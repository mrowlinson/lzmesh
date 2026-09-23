# GAPLOG-u6s — P1 racer-S (e00-8 REV + ZA-417) — STAGE-6 BUILD

Wall: SPEC-v2 + lane + AUDIT + R6 only. Base: dec.c + u6p wrap-split + u6r #53 match-FAIL.
R6 falsifies wrap for BOTH classes. Sibling racer-Q on u6q — re-read before each edit.

## FLUSH1 — task1 partial (R6 + u6q + dec.c full read)
- R6: 107520 muts, REV 8/8 carried e00 plen==raw (R6R1 s01-n100-sparse e00 swap2 m13
  raw100 len51 oracle-refused/port-ok-100B), ZA 417/417 set-identical (R6R2 s06-n33-run
  e00 byte1 m39 raw33 len23 oracle-ok-33B/port-refused). e00 288/e01 50/e05 44/e09 35.
  both-ok 27785, both-refused 81550, DIFF 0, TRUNC gone, expansion gone. No row tables.
- u6q FLUSH1: v2 accept/reject map noted; wrap falsified; e00-8 NON-WRAP NON-CAP.
- dec.c current (1508 lines): u6p decode_len saturate+wrapped flag; lit_run FAIL on wrap;
  u6r match_len FAIL on wrap/mc+2 overflow; u6k stop-at-fill + EXP guards + cap-stop;
  fetch exact-match + u6l empty-lanes-iff-no-Huffman; lanes_parse Q3; Huffman Q4 chain;
  suffix strict; E1 replay + end C17..C21 numeric. AUDIT D-B1/B2/B3 now landed (stale).
- Hypotheses (unproven, need v2 text): e00-REV = port over-accepts (missing oracle-strict
  gate, non-wrap); ZA = port over-refuses (one of fetch-exact/lanes/Huffman/suffix/count/
  scratch/end-checks/stop-at-fill too strict vs oracle leniency). e00 dominates ZA (288).
- Next: read SPECFINAL-v2 + lzmesh.h + DECISIONS + GAPLOG-u6p/u6r deltas, then hypothesize.
