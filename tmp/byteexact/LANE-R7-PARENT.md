# LANE-R7-PARENT (R7 land: matrix RANKED + text9 re-CONFIRM + 2 flagship verdicts; PROGRESS)

verdict: PROGRESS (matrix committed + both flagships fully-gated verdicts) | base: lanes/lane-4 @aa28097f8
branch: lanes/r7-land | worktree: tmp/wt-r7-land
style: caveman. fragments. numbers-first.

## 0. HEADLINE

- SHIPS: 0. port/src byte-identical to R6 SHIP (enc ac44f320,
  dec 5fa2dea5). bench-only round: ranking + verdicts + fold.
- matrix RANKED 24/24 (23 SEP / 1 OV, EXACT recompute x4,
  oracle 24/24 green). new #1 mixed L1 enc -74.8%.
  PGO re-measured 9 SEP / 15 OV (L0-enc slower caveat repros).
- text9 re-CONFIRM x2 (fresh R7 n=70 vs R5 n=70, bands
  disjoint): text-L9 +10.3% (+2.6pp gap), mixed-L9 +14.0%
  (+3.4pp gap). levels within 0.4% of R6 A/B opts.
- mix9rev HOLD: text-L9 +2.5/+2.6% SEP x2 (incremental over
  shipped text9, novel), flagship mixed-L9 +0.7% OV x2,
  0 slower. below >=5 bar. S22 CLOSED, S24 opened.
- mix1push KILL: L1 +6.7% SEP over bar BUT L5-enc SEP-slower
  x3 runs x2 binaries (layout-class, proof K1-K5). S23 carry.
- Q/A: 0/0 in-wave (diff 0 all 4 lanes). global still paired.
- README: full R7 fold (in-process absolutes 24/24 EXACT +
  fresh PGO; R4 piped tables superseded). public pushed.

## 1. COLLECTION (committed-only; 4/4 clean, 0 uncommitted)

| lane | SHA | verdict | port delta |
|---|---|---|---|
| r7-matrix | c2243d64f | RANKED 23/1 | README + air pins only |
| r7-mix9rev | 34586f94e | HOLD | enc.c R7-IRA (NOT merged) |
| r7-mix1push | b637a8c4f | KILL | enc.c E2 (NOT merged) |
| r7-memo | f233c4955 | RESIDENT beds | zero-diff |

- rev-parse match 4/4. merge-base all == aa28097f8.
- worktree dirt: NONE on any lane (tracked or untracked).
  uncommitted = none. carries into merge = none.
- main dirt untouched (staged deletions + enc.c mods stay).
  main tmp/CLAIM-r7-memo.md removed at land (sec5).

## 2. GATES (narrowed: 0 slower affected + >=5 rel-pts SEP flagship)

Both pp conventions quoted: rel% = (opt-base)/base x100;
gap-pp = port-vs-Apple gap delta vs R7 matrix apple medians.

### 2a. matrix RANKED (first-hand from committed TSVs/cmp)

- cmp-matrix.txt: 23 SEP / 1 OV (zeros L0 dec n=68/70).
  medians match RANKING.md all 24 (spot: text-L9 61.27,
  mixed-L9 76.31, mixed-L1 115.96). verdict line EXACT.
- top-5: mixed L1 enc -74.8 / mixed L9 enc -74.0 /
  text L9 enc -73.0 / text L9 dec -71.9 / text L5 dec -71.9.
- R5 pattern holds: same OV cell, same 19A/4P split, 0 flips.
  non-ship cells flat within +/-0.7pp (modulo wide-band L0s
  + zeros floor jitter, all band-explained).
- bytes: IDENT=9 DIV=3 X-OK=12 XB=0 all 10 runs; DIV lines
  byte-identical x10 AND == R5 (mixed L1 34181/34181 DIV@1151,
  L5 32799/32796, L9 32708/32707).
- gates: 240/240 PASS, rows 168/168 x20, pin uniform
  taskpolicy-t0l0, side order flips by parity, void=0,
  loads 1.06-1.44, Backblaze idle, EMFILE never.
- PGO: cmp-pgo.txt 9 SEP (7 faster, 2 slower) / 15 OV.
  L0-enc slower caveat -16.0/-12.5 SEP (R4: -16.2/-13.1).
  PGO-IDENT 12/12, build warn 2 (port_cli profile text, R4-id).
- EXACT: committed recompute logs cited (MATRIX + uplifts +
  PGO triple-EXACT); medians/bands/verdicts re-derived here
  from cmp files match RANKING (R7 README tables 24/24 EXACT
  vs RANKING, script-checked at land).

### 2b. text9 re-confirm: CONFIRM x2 (no falsify)

- text-L9-enc: R7 61.27 (60.43-61.55) vs R5 55.53
  (54.67-55.68, tmp/matrix-r5regate/ev/cmp-matrix.txt).
  disjoint. +10.3% rel. gap -75.6 -> -73.0 (+2.6pp).
  level vs R6 A/B opt 61.36: -0.1%. CONFIRM.
- mixed-L9-enc: R7 76.31 (73.05-77.26) vs R5 66.92
  (64.29-67.57). disjoint. +14.0% rel. gap -77.4 -> -74.0
  (+3.4pp). level vs R6 opt 76.64: -0.4%. CONFIRM.
- convention: cross-run band-disjoint + level-within-0.5%
  (R5-vs-R4 precedent; strict SEP is within-run only).

### 2c. mix9rev HOLD (stands; fully gated, below bar)

- Air 951 n=25 x2 (committed cmp1/cmp2-951.txt, re-read):
  ab1 text-L9 +2.5% SEP (61.36->62.92) | gap +0.69pp;
  mixed-L9 +0.7% OV (76.69->77.21) | gap +0.18pp.
  ab2 text-L9 +2.6% SEP | mixed-L9 +0.7% OV. 1 SEP-faster,
  0 slower, 17 OV each. 2/2 agree. loads 1.18-1.26.
- coverage: 951 both runs from start (L1 hole closed by
  design). L1/L5 all OV controls. span/flood unreachable at
  L1/L5 (counts 0 + i5_on L9-only proof).
- bytes/units cited committed (FULL/HOLD/FRESH 18800 DIV=0,
  units 1076/0 x2 parity; log tails re-read: 1076 PASS,
  0 FAIL, 6 XFAIL-expected both modes). smoke 12/12 + env
  36/36. warn 0. not rerun (below bar, no ship).
- NOT redundant-again: +2.5/+2.6 SEP text is incremental
  over SHIPPED text9 (novel signal, 2/2). NOT ship:
  flagship +0.7 OV x2 < 5 bar. HOLD. S22 CLOSED, S24 carry.

### 2d. mix1push KILL (regression with proof; fully gated)

- Air (committed cmp1..4.txt, re-read): ab2 fork n=25
  mixed-L1 +6.7% SEP (115.96->123.76) | gap +1.70pp;
  text-L5 -1.4% SEP-slower | gap -0.50pp; mixed-L5 -1.5%
  SEP-slower | gap -0.47pp. ab3 swapped mirror +6.5% /
  -1.3% / -1.6% (order-bias EXCLUDED). ab4 E2 n=25 text-L5
  -2.0% SEP-slower clean bands (zero-added-branches binary
  still slower); text-L9 +1.2% SEP untouched witness.
- base corroborated: ab2 bases within 0.3% of n=70 matrix
  (mixed-L1 115.96 EXACT). L5 opt values fall OUTSIDE
  matrix tip bands => regression REAL, not base outlier.
- SHIP rule FAILS: 0-slower violated (2 SEP-slower cells
  ab2, mirrored ab3, E2 ab4). over-bar L1 prize (+6.7)
  cannot ship with proven L5 regression.
- bytes/units cited committed (18800 DIV=0 + NOWIN0 12784/0
  x2 binaries, units 1076/0 x2 EXACT; logs re-read: 1076
  PASS, 0 FAIL, 6 XFAIL both modes). mechanism banked:
  fork 2f8255bb4, E2 d395ecf6a. S23 carry (revive iff
  L5-neutral motion or parent accepts tradeoff).

### 2e. memo RESIDENT (beds only)

- Q/A diff 0 at 4/4 polls + at exit (verified: 0 files under
  tmp/queries + tmp/hints/answers on all 4 branches).
- rigs: store7/duel7 retargeted T9+QBR, bytegate 3/3 + 9/9,
  sweep7r7 14476 0/0/0 (deletions re-proven), smoke 1232/0.
- 2 HINTs landed (HINT-R7-IRA -> S22, HINT-R7-L1REPRO -> S23,
  both consumed in-lane). port/ ZERO-diff.

## 3. MERGE (matrix side + evidence; no blind merge)

- ships: NONE (2b HOLD below bar, 2c KILL regression).
  port/src/lzmesh_enc.c from NEITHER flagship merged
  (both branches' enc.c deltas excluded by verdict, not by
  conflict; mechanical 3-way unneeded).
- merged: matrix branch FF (c2243d64f: 821 files, ranking +
  evidence + README-R7 + air pins) + 167 files checked out
  from r7-mix9rev (LANE + tmp/r7mix9rev) + r7-mix1push (LANE
  + tmp/r7mix1push) + r7-memo (LANE + HINTs + tmp/r7memo).
  port/ delta in evidence commit: 0 files.
- verified: merged-tree enc/dec md5 = ac44f320/5fa2dea5
  (R6 pins); port/src diff vs aa28097f8 = README +
  air_matrix.sh ONLY (behavior-identical).
- no union byte gate needed (port/src == gated R6 bytes;
  R6 FULL 12784/0 stands; R7 matrix re-verifies 9/12 IDENT).
- lane-4 FF via local push (main worktree dirt untouched).

## 4. Q/A + SKIPPED + README

- Q/A: 0 filed, 0 owed, 0 landed. global paired (no drift).
- SKIPPED: S22 CLOSED (revival ran, held, evidence kept).
  S23 updated (KILL carry, revival conditions). S24 opened
  (text-side L9 residual +0.3-2.6 stack material).
- README: full R7 fold (closes R4-stale gap). tables now
  in-process R7 absolutes 24/24 EXACT vs RANKING
  (script-checked); method paragraph rewritten (abench both
  sides, R4 piped methodology superseded); gap-reading
  rewritten (16 real Apple-ahead deficits, zeros NO-CLAIM);
  PGO fresh 9/15 (matrix commit); byte-note +R7 re-verify;
  sources point at tmp/matrix-r7. no fabricated medians.

## 5. PUBLIC + CLEANUP

- export: port/release/export.sh @ lane-4 tip, twice-identical
  (tree-sha256 in reply) -> gh clone/cp/commit/push
  mrowlinson/lzmesh -> clone-verify TREES-IDENTICAL.
- public SHA: in land reply.
- cleanup: main tmp/CLAIM-r7-memo.md removed. no air-slot
  claim on disk (lanes released). worktrees kept (all).
  all other main dirt + Sep-24 files untouched.

## 6. CARRIES (R8 seeds)

1. L1 prize + L5-neutral layout (S23): E1D1D2 mechanism banked
   (+6.7 SEP, -21% br, bytes green). needs motion that keeps
   the prize without parse bloat (hoist load-bearing; E3
   prices below bar; redispatch alone fails).
2. text-side L9 residual (S24): +2.5 SEP IRA versioning over
   shipped text9. compose with prize-bearing mixed-L9 idea.
3. L1-enc open frontier: mixed L1 -74.8% new #1 (untouched).
4. memo HINTs landed (both consumed); next: L5-layout beds
   (why -3.6% branches runs -1.4% time) if R8 revives S23.
