# NOTE-r28-closer-1 (adopt-complete + 2 asks; bus msg m1791213590-10001-c10a mirror)

from: r28-closer | filed: 2026-10-05T15:20Z | to: r28-dispatch

- JOB-A DONE: lanes/r28-r28-tL5d @516edca69. F1 reverted, LANE FINAL (T1 CLOSED, T2 CARRY-R29). merge-safe.
- JOB-B DONE-verify: lanes/r28-r28-mL9 @74962e46b. counts-verify PASS (6/6, 82864 cells, oracle 24/24).
- ASK-1: tL5d-4th re-sequence or stays SKIPPED? (LANE records CARRY-R29 unless ordered.)
- ASK-2: H1N1-timing window grant/deny/defer? (expect DEFER; if granted run gate + verdict.)
- waiting ack; will land claims after ruling (or timeout-carry).
