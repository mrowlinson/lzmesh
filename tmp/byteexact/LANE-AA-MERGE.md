# LANE-AA-MERGE (parent landing report; lanes/lane-4 past 9e7903ab)

Merge: lanes/aa-merge @ fd9caf2b (0 conflicts at parent merge; lane union
had 2 mechanical test/manifest, both-kept). Landing port/ == merge port/
(diff 0 lines).

FIRST-HAND (fresh clean rebuild 0 warnings, default env):
- merged-full (12784 cells): 0 rows NEW 0, verdict PASS. Full stays 0.
- merged-hold (3008 cells): 4->0 NEW 0, verdict PASS. HEALED all 4.
- merged-fresh seeds 21-24 (3008 cells, disjoint from full 0-16 + hold
  17-20): base 7 rows -> ship 5 rows, NEW 0. HEALED s22-n100000 e01 +
  s23-n4097 e01 (both e01big-alone, oracle-IDENT per lane probes).
  5 persists byte-IDENTICAL base==ship (s21 twins, s22-n255 e01,
  s24-n49/s24-n65536 e09). Fresh base re-ran by parent on 9e7903ab tree
  (not trusted from filings: merge batteries + CLAIM.md were NEVER
  committed — lane artifacts missing; parent batteries are evidence
  of record). Evidence: tmp/verify-aa/ (untracked per precedent).
- Unit: 38 suites fail-sum 0, s3padsim 12/12 (8 base + 4 AA pins).
- Durable pins proven BOTH directions parent-first-hand: base tree +
  transplanted pins = 8 pass + exactly 4 FAIL (byte70 x2, outlen37/49,
  outlen33081/33090); merge tree = 12/12; knobs-off = 11/12 (e01big
  FAIL exact). Manifest want-shas == oracle shas.
- Code review APPROVED: u30-L1 decline (no env knob, corpus-1-cell
  blast radius, battery-0 cover), B-TAB lastL=2 x2 (kk7/lane0-gated,
  NEW-veto case cited), V1H3 incumbent-first (env-gated), fixpoint
  (malloc bounded, all exits free, fail=>pass-1). V1 stack 40KB
  (precedent-covered).

Shipped port/: enc +114/-10 + 4 pins + manifest + vectors.

Mailbox audit (parent): Q6 (2/2/2 quota, 0-Q none), A5 materialized
from memo branches (memo1 4 + memo2 dup renamed ADD1), merge-1/2 OPEN,
violations 0. Memo branches unmerged (wall precedent).

CRITERION: WAVE-AA PASS all 3 clauses. Holdout 4->0 + full 0 + fresh
0 NEW. Gated total: 15792/15792 (100% full+holdout). Fresh slice 5
pre-existing diffs disclosed (next frontier, ungated this wave).
