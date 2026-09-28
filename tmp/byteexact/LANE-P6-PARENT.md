# LANE-P6-PARENT (parent landing report; lanes/lane-4 past 2eec7385)

Merge: lanes/p6-merge @ c0c69d58 (0 conflicts). Landing port/ == merge
port/ (diff 0). Ship: match_copy word path + d<8 overlap tuning +
decode_sym bounds hoist + u35 word accumulator + edge vectors.

DECISION (parent, autonomous): SHIP despite 1/3 headline (L1 +10.8%
SEP pass; L5 +5.3% and L9 +7.5%-overlap short of +10%). Rationale:
real flips (L0 dec +30.3% SEP, L0 enc +27.6% SEP, L5/L9 dec +5-8%),
zero regressions (worst cell -2.2% noise), code 3/3 sound, 0 NEW
incl PGO. Holding a fully-green wave for W7 is bad economics; W7
moves to P7 with fresh re-profile targeting. Second straight headline
miss but flips both times = PROGRESS, no halt.

FIRST-HAND (fresh clean rebuild 0 warn, default env, base verify-p5):
- merged-full 12784: 0 rows NEW 0 PASS. merged-hold 3008: 0 NEW.
- merged-fresh 3008: exact same 5 rows (byte-identical). NEW 0.
- PGO-binary FULL 12784: 0 rows NEW 0 PASS.
- Unit: 41 suites fail-sum 0 in default, LZMESH_SCALAR=1, AND pgo-unit.
- Bench recompute: L1 dec 202.10->224.01 (+10.8% SEP) matches filed.
- Review: overlap width-capped (k<=d invariant) + guard-page vectors;
  hoist checks preserved; accumulator flush exact (63-bit proof).
- Evidence: tmp/verify-p6/ (untracked) + committed tmp/p6-merge/.
