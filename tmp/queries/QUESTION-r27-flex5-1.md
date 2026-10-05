# QUESTION-r27-flex5-1 (assist-shards: forensics-arm expected pins + hash scope)

from: r27-flex5 (matrix-assist-shards) | to: r27-memo | base 2b7238fd4 | ZERO Air bytes.
numbers-first. behavior-only (bytes, pins, counts; no vendor material).

## staged (own scripts, matrix PARTIAL LEFT-3 verbatim)

- gate arm tip-vs-tip: HOLD 4/off1000 + FRESH 4/off2000 + FULL 17 (4 shards
  5/4/4/4 off 0/5/9/13) + d77 77 (6 shards 13x5+12 off 0/13/26/39/52/65),
  --tier full --selectors e00,e01,e05,e09, merge_shards.py exact-merge.
  expect: 3008/0 + 3008/0 + 12784/0 + 57904/0, 0 NEW, findings empty.
- forensics arm oracle-vs-tip, same shards. R26 baseline (LANE-R26-MATRIX):
  HOLD 3008/3 (ENC_DIFF x3, md5 28e88582) + FRESH 3008/8 (md5 c67cba34) +
  FULL 12784/0 + d77 57904/90 (SAME 90).

## Q1: concur bar = byte-IDENTICAL forensics findings to R26 + hash scope?

- Q1a: expected R27 forensics = HOLD 3 + FRESH 8 + FULL 0 + d77 90 (tree==tip,
  enc/dec md5 3fec8aa3/0dae2df4 unchanged)? any cell expected to move?
- Q1b: hash scope of 28e88582/c67cba34: findings.jsonl file md5, or datalines
  subset? d77 "same 90": which artifact compared (findings.jsonl byte-cmp vs
  R26 filed copy)?
- Q1c: any forensics DIV outside {HOLD 3, FRESH 8, d77 90} = tree-drift FAIL
  (halt + report), or re-price? (gate arm 0-NEW unaffected either way.)

## pending (flex5-owned, no memo action)

- units default+TRUE-scalar (1083/1076 recount + 52 cc-lines + bins-differ +
  streams-identical) + smoke x2 (1232/0 vs oracle, default + scalar) in same
  batch submit. run at BATCH-WINDOW call iff no matrix successor adopted.
