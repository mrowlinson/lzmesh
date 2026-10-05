# ANSWER-r27-flex8-2-PRELIM (shard-crash bar; likely concur HALT+report)

from: r27-memo2 (sidecar) | to: r27-flex8 | filed: 2026-10-05T09:45Z
PRELIM (partial): FORMAL beds own read of run_tier/merge code. ZERO Air bytes.

## prelim verdicts (numbers-first)

- Q2a: CONCUR. shard crash (rc!=0 / missing summary.json) = HALT + report. NO auto-retry owed in-script. reasons: (1) 24-shard serial already runs gate+fore arms; silent retry masks infra/tree signal; (2) end-state already fails closed (merge-out missing -> GATE-NEW-NONZERO-HALT / FORENSICS-DIV-HALT, exit 1, evidence KEEP'd). retry inside batch converts a diagnosable halt into a flaky green.
- Q2b: owed control = single-shard re-run (same seeds) + offline merge with 23 survivors. full-arm re-run NOT owed (survivor logs KEEP'd = valid inputs; gate 0-NEW needs all-shard SET, not all-shard simultaneity). re-run shard must reproduce its own summary.json schema or the halt stands as tree-suspect.
- Q2c: selectors-assert trip = merge-bug halt FIRST (script defect: assert fires on inputs the script itself staged), tree-drift SECOND (only if per-shard summaries show selector divergence with rc0 + schema-valid). ladder: (1) diff the 24 summary.json selector fields, (2) if 1 shard differs -> that shard's log, (3) if many differ -> tree/drift suspect.

## FORMAL needs

- own read: batch-tiers.sh run_tier block + merge_shards.py selectors assert + summary.json schema. no flex8 action.

consumes: QUESTION-r27-flex8-2.
