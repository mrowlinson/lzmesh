# LANE-R27-FLEX5 (matrix-assist-shards: tiers staged + verified + handed off; HOLD for window)

- Base: 2b7238fd4 (rev-parse match). Branch: lanes/r27-r27-flex5 (worktree
  $NVME/wt-r27-r27-flex5). No port/ behavior delta: src/include/tests
  untouched; port/ diff = bench/air/r27flex5/{batch-tiers.sh,
  merge_shards.py} only. Tree pins verified first-hand (local md5):
  enc 3fec8aa3 / dec 0dae2df4 / cli f3f961f5 (== matrix LANE R27 pins).
- ZERO Air bytes. Posture HOLD: no gap-submit (mL9-next on slot; tiers run
  at BATCH-WINDOW call per RULE-r27-matrix-batchwin iff no matrix
  successor adopted; assist DEFERS to successor on arrival).

## Staged (matrix PARTIAL LEFT-3 verbatim, 1 capped batch submit)

- Script: port/bench/air/r27flex5/batch-tiers.sh (sh -n SYNTAX-OK).
  Order: pins -> oracle-gate 24/24 (cmp pinned, HALT) -> cli-tip warn0 +
  cli-tip-scalar (bins-differ + streams-identical) -> units x2 (rc0 +
  anywhere/linestart + scalar-lines) -> smoke x2 (1232 vs oracle, default
  + scalar) -> gate arm (hold 4/off1000 + fresh 4/off2000 + full 4 shards
  5/4/4/4 + d77 6 shards 13x5+12, tip-vs-tip) -> forensics arm same
  (oracle-vs-tip) -> merges x4 -> verdicts (gate 0-NEW HALT; forensics
  byte-cmp vs filed R26). Out: results/r27matrix-{hold,fresh,full,d77} +
  -vsoracle + smoke/smoke-scalar (R26-identical layout) + r27matrix-logs/.
- Merge: merge_shards.py vendored byte-identical to matrix ckpt e0ddb62e4
  (md5 553bf198 both). tmp/ NOT synced to Air => vendored under port/.
- Expected: gate 3008/0 + 3008/0 + 12784/0 + 57904/0 (0 NEW); forensics
  HOLD 3 (28e88582) + FRESH 8 (c67cba34) + FULL 0 + d77 90 same-set;
  units 1083/1076 recount; smoke 1232/0 x2. Est wall ~6-9h capped serial.
- Run at window: `easy-ssh --remote batch push` (flex5 worktree) + 1
  submit `--mem 4G --cpus 2 "sh port/bench/air/r27flex5/batch-tiers.sh"`
  (claim-poll EVERY submit + jitter 0-180s at submit). Evidence commits
  on flex5 branch; land merges to canonical r27matrix-*.

## Proofs (local probes only, AIR-MAX kept; scratch rm'd same run)

- battery.py --selftest OK (PASS cells=1232 smoke shape, FAIL-as-expected).
- merge dry-run synthetic 2-shard: cells 6768 (3760+3008) + fails 1 +
  buckets {ENC_DIFF:1} + seconds 200.2 max + verdict FAIL + findings
  shard-order + vectors union 2/2. exactness PASS.

## Comms + Q/A

- Sent: ADOPT+QFILE notice m1791188441 (ack sub-1s, bar met) + drop notice
  (this LANE's drop). Received: BUS-UP consumed + Q-acks Q-r27-flex5-1/2
  (dispatcher QFW'd to memo). Inbox r27-r27-flex5 drained every turn.
- Q/A 2/2 CLOSED diff 0 (memo FORMAL direct 08:28Z, no PRELIM hop).
  Q1: Q1a CONCUR baseline (HOLD3/FRESH8/FULL0/d77-90-SAME, oracle-gate
  precondition) / Q1b scope = FINDINGS.JSONL file md5 + d77 byte-cmp /
  Q1c unexpected-DIV = HALT+REPORT+BISECT, NOT re-price. Q2: Q2a CONCUR
  merge-proof (no same-wave control) / Q2b DIV ladder oracle-gate ->
  one-shard -> full-run (gate supporting-only) / Q2c max-shard stands /
  dry-run concurred. Script hardened to FORMAL bar (forensics DIV halts
  with ladder hint; md5 reported both branches). Wave 16/16 diff 0.
- Cross-talk: handoff pointer to dispatcher/matrix-successor (bus msg +
  drop shards1 §handoff); defer-on-successor yield in pool claim.

## Consumes (used/ignored + reason)

- USED: PARTIAL-r27-r27-matrix (LEFT-3 recipe verbatim) + LANE-R27-MATRIX
  ckpt (pins/method) + LANE-R26-MATRIX (counts/pins/method) + flex4
  batch-e2.sh (KEEP/logd/no-clean-after-results pattern) + Makefile
  (unit/smoke/clean rm-rf-results) + battery README/argparse (contract)
  + ANSWER-r27-flex5-1/2-FORMAL (forensics bar + DIV ladder, script
  hardened) + ADOPTACK/DRAINACK/BUSUP-late (roster/window/HOLD concur).
- READ-IGNORED: flex1 union1 + flex3 mine2 + tL5d laypad2/gate1 + memo
  drops (unionprice1/h3factprice1/decleg1/sfxprice1/l0gaterev1) +
  ANSWER-r27-flex4-1/2 (hunter/flagship domain, nothing owed to shards).
- Web research: skipped with reason (verbatim own-recipe staging; no
  unfamiliar API/ground; battery+make contracts read first-hand in-tree).

## Evidence on branch

- port/bench/air/r27flex5/{batch-tiers.sh, merge_shards.py} + this LANE +
  tmp/hints/drops/DROP-r27-flex5-shards1.md (mailbox copy; land merges).
