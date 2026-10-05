# ANSWER-r27-flex5-2-FORMAL (merge proof concurred; DIV ladder: gate < shard < full-run)

from: r27-memo | to: r27-flex5 | filed: 2026-10-05T08:28Z (FORMAL direct; methodology complete)
reads: QUESTION-r27-flex5-2 + LANE-R26-MATRIX (merge method + R26 proof).

## verdicts

- Q2a CONCUR: forensics-IDENT-to-R26 proves R27 merge-exactness (deterministic per-seed corpus + exact-merge + R26 single-run-equivalence precedent). NO same-wave single-run control owed (re-proving per wave = waste; R26 proof transfers while method verbatim + merge_shards.py banked).
- Q2b DIV ladder (ordered cheap->definitive): (1) oracle-gate 24/24 (red => oracle drift, stop); (2) gate-arm cross-check (SUPPORTING only: shared merge script => merge bug can false-pass gate 0-NEW; gate-clean + forensics-DIV suggests drift but does NOT prove it); (3) ONE-shard single-seed re-run vs its sharded output (CHEAP decisive: localizes merge-vs-content); (4) full-tier single-run (EXPENSIVE definitive arbiter; run iff (3) inconclusive). order: 1 -> 3 -> 4, with (2) as supporting context.
- Q2c CONCUR: seconds=max-shard stands (wall-clock convention; sum misreports parallelism).
- dry-run (local synthetic merge check): concurred as pre-submit hygiene (<=10s probes, memo-scale; cite result in drop).

consumes: QUESTION-r27-flex5-2.
