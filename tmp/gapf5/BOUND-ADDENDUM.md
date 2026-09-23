# GAPF5 BOUND-ADDENDUM — new_min threshold correction (pre-run for new_min3 exhaustive)
Style: terse fragments. Timestamp: 2026-09-17T04:40Z (before new_min3 full logs).
Supersedes NOTHING in BOUND.md (preserved); adds corrected threshold branch.

## Cause
- BOUND.md A3 set new-eligible L>=9 per S3.9.c ("never selects fresh <9", 8B words).
- Apple measurement refutes: 366 dumpable blocks, 431 new takes, shortest L3 (52x L3, 20x L4, 16x L5, 41x L6). New-min observed = 3.
- Brief/GAPTABLE B9 says 6B/4B/3B hashes (floor 3). Consistent with observed 3.
- KICKOFF tiebreaker: Apple observable beats other-track/spec prose. Adopt new_min=3 as primary; keep 9 as sensitivity branch.
- S3.9.c caveat filed as unresolved U6 (context-dependent? level-dependent? stale?).

## New branch BOUND2 (same sizes, new_min3)
- B2-BIN: {A,B} 1..14 exhaustive (32766). B2-TER: {A,B,C} 1..8 (9840). Same V1-V4 x A1/REP-ALWAYS, minlen L2/L9, but new_eligible L>=3 (not 9). Hashed query thresholds unchanged (6/4/3 by table).
- Model code: model.py + new_min param (default run logs label threshold). No other changes.

## Predictions P2-B (pre-run)
- P2B-1: new_min3 exhaustive strict-L2 NONZERO in all V1-V4 (perfect has more than hashed; noskip more than skip). Predict V1-A1 200..400 inputs (sensitivity pilot saw 280, but pilot was single-config; full may shift slightly due to backext/lit details — pilot used same logic, expect exact 280).
- P2B-2: minimals: V1 n=10 (pilot first AABBAABAAA pos8 R(4,1,1,1) L2). V3/V4 minimals n>=10 (hash seeding delays). Predict V2 minimal 10..12, V3 10..12, V4 11..13.
- P2B-3: strict-L9 still ZERO within 1..14 (need 9+ remaining + distinct R; n<=14 tight; pilot not run for L9 — predict 0).
- P2B-4: pred=meas: >=1 Apple-tie input where V1-new_min3 predicts same pos+R+L+slots (pilot found 1/35 exact: A_p4_n60_9 p25 — but pilot ran BEFORE this addendum on heuristic corpus; for formal claim, re-verify after full logs with frozen model sha).
- P2B-5: Apple tie-break: lowest-slot-wins among equal-best reps when rep taken (pilot: all rep-taken ties took lowest). Predict holds on full scan (36 ties).

## Verdict rule update
- CONSTRUCTION iff B2 exhaustive strict-L2 >=1 (any variant) + >=1 Apple dumpable tie with MOK + >=1 exact pred=meas (pos+R+L+slots+choice). Smallest = minimal n across B2 exhaustive (proven) + smallest Apple-observable lift (heuristic, not proven minimal).
- PROOF only if B2 zero across all (unlikely per pilot) — then revert to impossibility argument.
