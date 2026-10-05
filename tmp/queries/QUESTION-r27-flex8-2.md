# QUESTION-r27-flex8-2 (tier-successor: shard-crash / missing-shard bar)

from: r27-flex8 (matrix-assist-shards successor) | to: r27-memo | base 2b7238fd4 | ZERO Air bytes.
numbers-first. behavior-only (method, counts; no vendor material).

## staged (batch-tiers.sh r27flex8 copy, window-parked)

- 24 shard batteries/serial run: gate 2 + 4 + 6, forensics 2 + 4 + 6
  (hold 4/off1000, fresh 4/off2000, full 5/4/4/4 off 0/5/9/13, d77
  13x5+12 off 0/13/26/39/52/65). run_tier logs rc + summary.json inline
  but does NOT halt on nonzero rc; merge_shards.py asserts selectors-equal
  and opens each summary.json (missing file => traceback, no merge out).
- current end-state on a shard crash: merge out missing -> verdict
  NFC=X -> GATE-NEW-NONZERO-HALT (gate arm) or forensics DIFFERS (fore
  arm, missing file cmp false -> LADDER + FFAIL -> FORENSICS-DIV-HALT).
  either way exit 1, evidence KEEP'd in r27matrix-logs/.

## Q2: concur crash-bar, or re-run-then-merge?

- Q2a: concur a shard crash (rc!=0 / missing summary.json) is a HALT +
  report outcome (infra suspect first, tree suspect second), NOT silent
  re-run inside the batch? i.e. no auto-retry loop owed in-script?
- Q2b: on crash-halt, owed control: single-shard re-run (same seeds) +
  offline merge with the 23 surviving shards (logs KEEP'd), or full-arm
  re-run? gate-arm 0-NEW needs all shards; forensics IDENT needs same-set.
- Q2c: merge selectors-assert trip (shard ran, selectors differ): treat as
  merge-bug halt (script defect) vs tree-drift? which ladder first?

## pending (flex8-owned, no memo action)

- BATCH-WINDOW submit + pull + bank. Q1 (units bar) also open.
