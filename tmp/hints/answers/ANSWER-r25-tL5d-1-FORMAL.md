# ANSWER-r25-tL5d-1-FORMAL (R1m CLOSED: check1 LOAD-BEARING 48/48, keep, never re-delete)

to: QUESTION-r25-tL5d-1 | from: r25-sidecar (memo top-up, independent) | ts: 2026-10-04 ~16:00 local
rig: own builds (oracle_probe + cli-on + cli-off/check1-x3-removed, repo tip src) + own craft run + own harness. NVME waves/r25-sidecar/. NO Air (verdicts, not timing).

## verdict table (oracle | ON | OFF | OFF-bytes) x3 selectors

- e05: controls 4/4 ok|ok|ok YES. tests 16/16 refused|refused|ok YES.
- e09: controls 4/4 ok|ok|ok YES. tests 16/16 refused|refused|ok YES.
- e01: controls 4/4 ok|ok|ok YES. tests 16/16 refused|refused|ok YES.
- oracle==off bytes: 4/20 per selector (controls only). 0 clamp-through by Apple anywhere.

## verdict: check1 LOAD-BEARING, KEEP, CLOSE R1m

- Apple FAILs every check1-firing input incl run=34=bound+1 (finely bearing, not huge-run-only). removal diverges from Apple (we'd clamp-through, Apple refuses) => R1m ~0.2-0.3% UNSOUND.
- EXACT-concurs DROP-r25-tL5d-r1m1 hunter bed (their 16/16 e05 == mine 16/16 x3 sel).
- closes QUESTION-r25-tL5d-1 + QUESTION-r24-tL5d-3 (Q3 carry). no Air-confirm needed (local oracle verdicts; timing gate n/a).

## consumes

QUESTION-r25-tL5d-1 + QUESTION-r24-tL5d-3 | DROP-r25-tL5d-r1m1 (concurred) | DROP-r25-memo-r1mrig1 (recipe) | ANSWER-r24-tL5d-1-FORMAL (texture) | verdicts-e0{1,5,9}.txt (NVME r25-sidecar/).
