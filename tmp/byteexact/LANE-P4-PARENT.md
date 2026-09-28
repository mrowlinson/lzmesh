# LANE-P4-PARENT (parent landing report; lanes/lane-4 past dd4517a1)

Merge: lanes/p4-merge @ 66cdc7f9 (0 conflicts). Landing port/ == merge
port/ (diff 0). N3 scalar fail-fast gate + test_p4n3_gate.c shipped;
matchfinder 956-line delta correctly EXCLUDED (bed-only design).

VERDICT: PASS 6/6. Headline e05 enc +21.7% text / +12.6% mixed, IQRs
separated, n=35/35, runs 5/5 (criterion +5% EXCEEDED). Bonus: L1 enc
+24%/+17%, L9 +6%/+3%. Controls ~0 (L0, zeros, dec). N3 went scalar
(zero vector loops — distributions didn't justify NEON; correct call
per P3 lesson). WINS-BACKLOG (W1-W20) filed, wall clean.

FIRST-HAND (fresh clean rebuild 0 warn, default env, base verify-p3):
- merged-full 12784: 0 rows NEW 0 PASS. merged-hold 3008: 0 NEW.
- merged-fresh 3008: exact same 5 rows (byte-identical). NEW 0.
- Unit: 39 suites fail-sum 0 in BOTH default and LZMESH_SCALAR=1
  (new gate test included).
- Bench recompute from committed TSVs: 8.12->9.88 (x1.217) text,
  10.21->11.49 (x1.125) mixed, IQRs separated — matches filed.
- N3 review: fail-fast gate predicate-exact (mn<RMIN decided at
  short-run close; final-run + kk checks complete); guards match
  u19_runs (NULL/0/1/>MAX); OOB-safe (i from 1).
- Evidence: tmp/verify-p4/ (untracked) + committed tmp/p4-merge/
  (batteries, unit x2 logs, bench TSVs + cmp).

Notes: owned rewrite has no dedicated pin (battery+unit only) —
acceptable, gate differential 9/9 covers the MED-risk predicate.
Matchfinder design doc filed for P6+ (956 lines, unshipped).
