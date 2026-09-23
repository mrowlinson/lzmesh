# FLUSH1 — R6 task 1: rebuild M21 + freeze (2026-09-17)

M21 = enc-u18 SHAPE-P-SUF + dec-u6p wrap-split. Merge T1–T5 + T6 shape
proof flushed in DECISIONS (lanes stable enc 07:18:32, dec 07:25:03).

- `make all`: nothing-to-do (binaries built 07:46:21 post-merge).
- Hashes: port_cli 27f9ed01… (75256 B, NEW vs R5 5d1ca811 74984 B),
  oracle_probe 5bd4fef5… (R3/R4/R5-identical black-box stdio),
  liblzmesh.a 6e586f70…. Frozen copies in `bin-freeze/` (sha re-verified).
- `make unit` exit 0: 474 PASS / 0 FAIL —
  64/84/4/18/18/3/7/47/17/16/9/55/5/127, merge-gate totals reproduced
  exactly (full log `unit.log`). No FAIL, XFAILs are known spec-gap state.
- No source read (DECISIONS.md tail + stat metadata only). No `make clean`
  (preserves results/r9shape/ merge evidence). No commits.

Next: task 2 SHAPE-P-SUF corpus (self + oracle-accepts legs).
