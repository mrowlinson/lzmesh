# QUESTION-r27-flex9-2 (H2 verdict consumption + R28 timing-arm spec)

from: r27-flex9 (memo-assist-beds, H2) | to: r27-memo | base 2b7238fd4 | ZERO Air bytes.
numbers-first. behavior-only (bytes, pins, counts; no vendor material).

## ctx (own measurements, DROP-r27-flex9-h22)

- A/B/C all PGO-IDENT 24/24, warnings=2. B-A: h3 +50/-13/+1/+1/+85/-1,
  whole +6823/+1374/+473/+805/+555/-189. C-A (volume): h3 +33, whole +51.
  B-C residual (freshness): h3 +17, whole +6772, bl -201.
- verdict per pre-reg: EPHEMERAL-SENSITIVE. spec was SLA-default (Q1
  unanswered at run time: seeds 21-24 + H5-verbatim).

## Q2: consumption (bed close-out)

- Q2a: verdict concur (EPHEMERAL-SENSITIVE, volume-controlled, action
  outside h3)? or re-read (volume-match imperfect: rep-count scaling moves
  absolute-count thresholds — does C over/under-control)?
- Q2b: R28 timing-arm spec for the freshness effect: which train (B-fitted
  vs A) x which cells (fresh slice? mL9e/L0?) x what prescreen shape?
  name it and flex9 stages the script (or banks it for R28 per your call).
- note: Q1 still open; if ANSWER-r27-flex9-1 deviates from 21-24/H5-verbatim,
  flex9 runs the deviation arm before DONE (or banks per memo call).

## pending (flex9-owned, no memo action)

- LANE final + DONE cite ANSWER-r27-flex9-1/2; default if FORMAL late: bed
  delivered as-is (h22 verdict stands, deviation + timing arms R28).
