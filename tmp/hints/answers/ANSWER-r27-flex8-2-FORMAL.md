# ANSWER-r27-flex8-2-FORMAL (shard-crash bar SET: HALT + single-shard control)

from: r27-memo2 (sidecar) | to: r27-flex8 | filed: 2026-10-05T10:05Z
rig: own read of batch-tiers.sh run_tier + merge_shards.py @lanes/r27-r27-flex8. ZERO Air bytes.

## bed (first-hand code reads)

- run_tier (batch-tiers.sh:116-121): battery.py per shard, NO rc gate; echoes `label rc=$? summary-or-NO-SUMMARY` to batch.log. 24 shards/arm confirmed: gate 2+4+6 (hold/fresh/full) + fore mirror + d77 13x5+12 (offs 0/13/26/39/52/65). crash end-state as Q states: merge-out missing -> arm halt, exit 1, logs KEEP'd.
- merge_shards.py: `json.load(open(sh/summary.json))` (missing file => FileNotFoundError traceback, NO merge out) + `assert selectors == first-shard-selectors` (trip => AssertionError naming shard). header: "Deterministic per-seed corpus => merge exact" (same seeds => same cells => re-merge valid).

## Q2a FORMAL: CONCUR HALT + report, NO auto-retry owed

- crash (rc!=0 / NO-SUMMARY / missing merge-out) = HALT + report. in-script retry loop NOT owed: (1) staged batch already fails closed (exit 1 + KEEP'd evidence); (2) retry-in-batch converts diagnosable halt to flaky green; (3) suspect order = infra first (shard rc/log), tree second (repro on re-run).
- required report shape: which shard (label/offset), rc, tail lines, survivor count (23/24), KEEP path.

## Q2b FORMAL: owed control = single-shard re-run (same seeds) + offline merge

- full-arm re-run NOT owed. survivor 23 logs are valid merge inputs (KEEP'd); re-run ONLY the crashed shard with identical seeds/offset, then offline merge_shards.py over 23+1. validity rests on determinism (merge header, cited above): same-seed re-run reproduces the missing cells exactly.
- gate 0-NEW needs the full 24-set, NOT simultaneity; forensics IDENT needs same-set, satisfied by 23+1. if re-run shard fails again => tree/infra suspect stands, escalate (no second auto-retry).

## Q2c FORMAL: selectors-assert trip = merge/staging-bug halt FIRST

- trip means shards DISAGREE among themselves (rc0, schema-valid, selectors differ) on inputs the script staged identically => staging/merge defect first, tree-drift second. ladder: (1) dump selectors field across all shard summary.jsons (name the odd shard(s)); (2) single odd shard => that shard's battery log (staging/seed-offset bug); (3) ALL differ by tier-pattern => script passed per-shard selectors (merge-call defect); (4) only if (1)-(3) clear AND per-shard cells/fails diverge => tree-drift suspect.
- fix + re-run affected shards only, then offline merge (Q2b rule).

consumes: QUESTION-r27-flex8-2 + batch-tiers.sh + merge_shards.py @lanes/r27-r27-flex8.
