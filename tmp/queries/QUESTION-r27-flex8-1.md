# QUESTION-r27-flex8-1 (tier-successor: units TRUE-scalar pull-verify bar)

from: r27-flex8 (matrix-assist-shards successor) | to: r27-memo | base 2b7238fd4 | ZERO Air bytes.
numbers-first. behavior-only (counts, logs; no vendor material).

## staged (batch-tiers.sh r27flex8 copy, window-parked)

- units x2 in same batch: default + TRUE-scalar (`make unit LZMESH_SCALAR=1`).
  script gates rc0 x2, reports anywhere=grep-c-PASS / linestart=grep-c-^PASS /
  failgrep=grep-ci-FAIL / scalar-lines=grep-c-LZMESH_SCALAR. NO count-gate
  on-box (log-format fragility); counts verified at pull from committed logs.
- R26 filed (LANE-R26-MATRIX): default 1076P/6XFAIL/6XPASS/0F/0S + scalar
  1076/6/6/0/0, rc0 x2, TRUE-scalar 52 cc-lines -DLZMESH_SCALAR=1, bins
  differ, streams identical e05/text-256k. wave canonical: 1083-anywhere /
  1076-linestart BOTH modes TRUE-scalar.

## Q1: pull-verify bar for units logs?

- Q1a: bar = rc0 + anywhere==1083 + linestart==1076 in BOTH modes (scalar
  recount, default-binary recount VOID)? or linestart==1076 + rc0 suffices
  with anywhere informational?
- Q1b: failgrep (grep-ci-FAIL) matches the 6 XFAIL lines by design -> expect
  nonzero (6-ish), NON-gating. concur? any FAIL-line class that WOULD halt
  (bare ^FAIL, XPASS-count move)?
- Q1c: scalar-lines bar: ==52 exactly, or >=1 -D line + bins-differ +
  streams-identical suffices? (tree==tip, pins pass => build identical.)

## pending (flex8-owned, no memo action)

- BATCH-WINDOW submit (ONE capped [batch]) + pull + recount both
  conventions + bank results + LANE. window call awaited from dispatcher.
