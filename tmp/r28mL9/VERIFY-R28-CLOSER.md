# VERIFY-R28-CLOSER-mL9 (counts-verify vs banked evidence, first-hand @6695fb79d)

by: r28-closer | utc: 2026-10-05T15:19Z | branch: lanes/r28-r28-mL9 | worktree: $NVME/wt-r28-closer-mL9 (orig untouched).

## counts (committed port/results/r28mL9-H1N1/, read first-hand)
- full17: cells 12784, fail 0, PASS. hold: 3008/0/PASS. fresh: 3008/0/PASS.
  d77: 57904/0/PASS. smoke1: 1232/0/PASS. smoke4: 4928/0/PASS.
- total 82864 cells, 0 fail. findings.jsonl 0 bytes x6 (NEW=0).
- 6/6 PASS cells-exact vs NOTE-r28-DONE-r28-r28-mL9 carry record: MATCH.
- ORACLE-GATE 24/24 GREEN (batch.log). units: s3padsim pass=12 fail=0,
  oracle-ident PASS (default + scalar logs). profdata + -S + .o banked.
- LANE tmp/byteexact/LANE-R28-ML9.md FINAL present (T1 BANK / T2 KILL /
  T3 HOLD / T4 STANDS).

## slot
- mL9 carry released at 15:08Z (verified: current CLAIM-air-slot holder =
  r28-land LAND-WINDOW). nothing owed by mL9.

## verdict
- counts-verify PASS. T1 bytes GREEN banked, no timing run (none authorized).
- H1N1 timing window: DENIED (RULING-r28-closer-1, R7, 15:20Z; not deferred:
  memo PRELIM BINDING no-authorized-arm + bytes-sufficient rule, +0.005%
  200x below floor, timing adds zero info). no gate run, per protocol.
- verdict: BANK-bytes-only (T1 bytes GREEN 82864 cells/0 fail/oracle 24/24;
  prize micro +0.001-0.005%). NO ship claim. HOLD/BANK stands.
