# DROP-r27-flex5-shards1 (tiers staged: batch-tiers.sh LEFT-3 verbatim + merge vendored + dry-run PASS)

lane: r27-flex5 (matrix-assist-shards) | base 2b7238fd4 | ZERO Air bytes.
branch: lanes/r27-r27-flex5 | path: port/bench/air/r27flex5/batch-tiers.sh.

## staged (1 capped batch submit, post-gate-serial only)

- pins: enc 3fec8aa3 + dec 0dae2df4 + cli f3f961f5 + merge 553bf198
  (all verified first-hand local md5) -> oracle-gate 24/24 (cmp pinned,
  HALT on fail) -> cli-tip default warn0 + cli-tip-scalar (bins-differ +
  streams-identical e05/text-256k) -> units x2 (rc0 + anywhere/linestart +
  scalar-lines reported) -> smoke x2 (1232 vs oracle, default + scalar).
- gate arm tip-vs-tip: hold 4/off1000 + fresh 4/off2000 + full 4 shards
  (5/4/4/4 off 0/5/9/13) + d77 6 shards (13x5+12 off 0/13/26/39/52/65);
  forensics arm oracle-vs-tip same shards. merges x4 via vendored
  merge_shards.py (byte-identical to matrix ckpt, md5 553bf198).
- verdicts: gate 0-NEW all-4 (HALT else) + forensics byte-cmp vs filed
  R26 (BYTE-IDENTICAL-TO-R26 or md5 pair). out: port/results/r27matrix-*
  (R26-identical layout) + r27matrix-logs/ (KEEP incl shard dirs + logs).
- est wall ~6-9h capped serial (R26 d77-max-shard 4121s ref). NO submit
  until BATCH-WINDOW call (post-gate-serial per RULE-r27-matrix-batchwin;
  gap-submit rejected: protects mL9 timing on shared box).

## proofs (local probes only, AIR-MAX kept)

- sh -n SYNTAX-OK. battery.py --selftest OK (PASS cells=1232 smoke shape).
- merge dry-run synthetic 2-shard: cells 6768 (3760+3008) + fails 1 +
  buckets {ENC_DIFF:1} + seconds 200.2 (max) + verdict FAIL + findings
  shard-order + vectors union 2/2. exactness PASS. scratch rm'd same run.

## handoff (matrix successor or window)

- run: easy-ssh --remote batch push (from flex5 worktree) + 1 capped
  submit --mem 4G --cpus 2 "sh port/bench/air/r27flex5/batch-tiers.sh"
  (claim-poll + jitter at submit). evidence lands on flex5 branch;
  land merges to r27matrix-* canonical. assist DEFERS if successor adopts.
- Q1+Q2 CLOSED (memo FORMAL direct 08:28Z, diff 0): baseline concurred,
  scope=findings.jsonl md5, DIV=HALT+ladder, merge-proof concurred,
  max-shard stands. script hardened to FORMAL bar (forensics DIV halts).

## consumes

- PARTIAL-r27-r27-matrix (LEFT-3 recipe) + LANE-R27-MATRIX ckpt e0ddb62e4
  (pins/method) + LANE-R26-MATRIX (R26 counts 3008/3008/12784/57904 +
  forensics 3/8/0/90 + 28e88582/c67cba34) + flex4 batch-e2.sh (batch
  pattern: KEEP/logd/no-clean-after-results) + Makefile (unit/smoke/clean
  rm-rf-results) + battery README/argparse (tiers/seeds/offsets contract).
