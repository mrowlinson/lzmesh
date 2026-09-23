# Byte-Identity Verdict Procedure — Stage 6

## Verdict levels

- PASS: ship-eligible on battery evidence (all gates below green).
- CONDITIONAL: pass on one Apple build only, or coordinator-named warn buckets nonzero. Blocks ship until resolved.
- FAIL: any FAIL-bucket cell. Blocks ship.
- INVALID: harness/oracle/coverage gate red. Verdicts nothing; fix battery, rerun whole tier.

## Gate 0 — harness + oracle sanity (else INVALID)

- `battery.py --selftest` green in this campaign.
- Zero `ORACLE_BAD` (Apple round-trips every corpus input). Nonzero → corpus or oracle-build problem, not port evidence.
- Zero skipped cells: executed cells == seeds × inputs × selectors × checks. Any gap → INVALID.

## Gate 1 — byte-identity, both directions (else FAIL)

Full tier, 77 seeds, mandated selectors, every cell:

| Bucket | Threshold | Meaning |
|---|---|---|
| ENC_DIFF | 0 | port encode bytes != Apple encode bytes |
| ENC_ZERO_ASYM | 0 | refusal asymmetry on encode |
| DEC_DIFF | 0 | decode-of-same-bytes differs |
| DEC_ZERO_ASYM | 0 | refusal asymmetry on decode |
| CROSS_FAIL | 0 | decoded output != original input |
| ROUNDTRIP_FAIL | 0 | port fails own round-trip |
| NONDET | 0 | same side+input encodes twice differently |
| CRASH | 0 | signal/traceback/harness error |
| TIMEOUT | 0 | per-invocation timeout exceeded |

No warn-only buckets initially. Coordinator may move a bucket to warn-only by naming it + rationale; unlisted buckets stay blocking.

## Gate 2 — two Apple builds (else CONDITIONAL, blocks ship)

- Same full-tier PASS against both coordinator-named Apple builds (per 03 R3.41).
- Single-build PASS → CONDITIONAL. Builds disagree with each other → report to coordinator, no verdict.

## Gate 3 — determinism + cross-matrix

- Covered by Gate 1 buckets (NONDET, DEC_A/DEC_P/CROSS_FAIL). Listed separately because flaky-green reruns are forbidden: a PASS must come from one uninterrupted campaign per build, not assembled from reruns.

## What blocks ship (any one)

1. Any FAIL verdict.
2. Any CONDITIONAL (single-build pass, warn buckets, partial evidence).
3. Any INVALID campaign standing as latest evidence.
4. Missing artifact: summary.json + findings.jsonl + vectors + verdict line + oracle build ids, per build, per lane.
5. Framework edited mid-campaign without full-tier rerun.

## Sign-off checklist (battery lane fills, coordinator countersigns)

- [ ] selftest green (paste output hash)
- [ ] full tier PASS, build 1 (id + sha): cells, buckets all zero
- [ ] full tier PASS, build 2 (id + sha): cells, buckets all zero
- [ ] zero skipped cells both campaigns
- [ ] artifacts archived per lane per build
- [ ] verdict line: PASS — ship-eligible on battery evidence
