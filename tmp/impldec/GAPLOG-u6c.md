# GAPLOG-u6c — dec RACER C (D-B1/B2/B3 fetch + D-B4/D-B5 + MINORs)

Owner: u6c. Sources: SPECFINAL-v2 + AMENDLOG + appendices, lzmesh.h,
DECISIONS.md, lzmesh_dec.c, GAPLOG-*, AUDIT.md, FUZZDEC/COMP-VERIFY,
OPEN-FIXES.md. No other reads.
RACE: siblings on u6a/u6b; small unique-match edits; re-read before each edit.
Checkpoint: u6/u6a absent (no flush files); u6b Flush-1 = plan only, no code
edits yet. Fresh start, fix-first order D-B1 root -> B2 -> B3.

## Flush 1 (checkpoint, FAST)
- Read AUDIT.md (D-B1..B5 + MINORs) + OPEN-FIXES.md (ranked) + full
  lzmesh_dec.c (693 lines) + lzmesh.h + SPECFINAL-v2 S1-S5.
- u6b plan noted (D-B4 first). u6c takes opposite smallest-root order per
  brief: D-B1 root alone first (Q3 index-at-END parse + region/starts gates),
  flush, then B2, flush, then B3. No code edits yet.
- Next: read AMENDLOG + APPENDIX-E-AMEND2 + GAPLOG-u1/u2/u3b + FUZZDEC +
  COMP-VERIFY + DECISIONS, then D-B1-root edit.
