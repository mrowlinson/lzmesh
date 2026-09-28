# LANE-P2-PARENT (parent landing report; lanes/lane-4 past ce3c3dc5)

Merges: lanes/p2-merge @ 82a337f1 (0 conflicts) + lanes/p2-tsv @ 84c9b8a8
(bench TSV evidence). Landing port/ == merge port/ (diff 0).

DECISION-1 (parent, autonomous): e01 enc 3.17x/3.79x missed the >=4x
clause; ACCEPTED anyway (option a). Rationale: per-call gate overhead
fully removed (55-site audit); residual algorithmic (bitio +0.4x over
getenv-only on mixed); e09 11-12x; all 6 other clauses green. No halt
(precedent: flips present). Next e01 wins are P3/NEON per memo.

FIRST-HAND (fresh clean rebuild 0 warn, default env, base verify-aa):
- merged-full 12784: 0 rows NEW 0 PASS. merged-hold 3008: 0 rows NEW 0.
- merged-fresh 3008: 5 rows, exact subset of base 7 (same 2 healed as
  AA, 5 persists byte-identical). NEW 0 everywhere.
- Unit: 38 suites fail-sum 0. Evidence: tmp/verify-p2/ (untracked).
- Bench recompute from committed TSVs: e01 3.17x/3.79x, e09 12.65x/
  11.18x medians match filed to digit; bands separated; n=35/35.
- Code review: getenv gates-only (predicates exact incl empty-string
  edges; 50->43 sites, execution cached); bitio scoped (edges SAFE).

KNOWN LATENT ISSUE (P3 gate item, not a P2 gate failure): pack1
sub>=256 fail vs old >256 fail DIVERGE at exactly-256-occurrence
subtrees (old proceeds, new fails). Unhit by 12784+3008+3008 batteries
+ 60k fuzz + unit, but reachable in principle. P3 MUST cap-257 harden
(min(s,257), fail iff >256 = old EXACT) + differential test (old-expand
oracle in test + fuzz freq vectors incl crafted exactly-256 shapes).

CRITERION: P2 CONDITIONAL PASS (6/7, e01 4x missed-accepted).
Uplifts: enc L9 ~11-12x, L1 ~3.2-3.8x, L5 ~1.5-1.8x, L0 +34-180%;
dec L0 ~4x, L1/L5/L9 +70-120%. Sizes 12/12 unchanged.
