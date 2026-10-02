# LANE-R10-PARENT (R10 land: SHIP textdec, RANKED, l1cont NO-SHIP; PROGRESS)

verdict: PROGRESS (1 flagship SHIP fully-gated + fresh R10 ranking + memo; 2nd flagship NO-SHIP with cause) | base: lanes/lane-4 @0eb167199
branch: lanes/r10-land | worktree: tmp/wt-r10-land
style: caveman. fragments. numbers-first.

## 0. HEADLINE

- SHIP: textdec d646f7e72 fast-loop v2 (match-inline take<=16 + scalars +
  sel-dedup + check-fusion + suffix-reorder, dec.c +129/-37 bb5f2b9a).
  0-conflict merge. 1 file port/src. enc untouched 41ec58b7.
- ranking: fresh 24-cell tip n=70 R10 RANKED (23 SEP / 1 OV, same OV cell
  zeros-L0-dec n=66/70; EXACT-24/24 recompute first-hand) + PGO 8/16
  re-measured (8 faster, 0 slower; L0-enc slower caveat GONE; EXACT
  first-hand). oracle green cc1e7e4b == R5/R7/R9. warmup protocol live.
- R9 re-confirm: 2/2 CONFIRM (bands disjoint-above R9, both conventions;
  S26 predictions within 0.4pp). text1 tL1: warmup killed the 43.47 cold
  floor (band now 120.25-123.33 tight). no unship. details sec2d.
- narrowed: textdec flagship tL9d +63.6 SEP (n=35, 0 slower) SHIP.
  L5 KILL-rule HOLDS (L5s SEP-faster: tL5d +63.8, mL5d +41.9).
  cmp EXACT first-hand (cmp-local IDENTICAL).
- l1cont: NO-SHIP (env-blocked ENOSPC, 0 commits, clean tree, no scratch
  on disk; V-h3 priced ~3.5-5% static-only, PMU unrun, nothing green).
  carried to R11 (memo HINT-L1-THIRD + owed gcov/PMU = seeds).
- bytes first-hand: textdec FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0 =
  18800 DIV=0. units 1074/0 x3 (default+scalar+base tally EXACT; file
  diff = 2 build-log lines only). smoke 1232 PASS. failparity 482/0.
  staged dec-new == ship bb5f2b9a, dec-base == R9 5fa2dea5.
- gap-share vs R10 ranking (projected, cross-run; R11 matrix pins):
  tL9d +17.9pp (-72.1->-54.2), tL5d +18.0pp, tL1d +21.2pp,
  mL1d +9.6pp, mL5d +15.3pp, mL9d +15.8pp.
- Q/A: 2Q/1A + 1 HINT. Q1 answered (7/7 anchors, consumed). Q2 owed
  (post-patch PMU, disk-blocked; not blocking, no cell abandoned).
- SKIPPED: S26 CLOSED (dec frontier shipped). S27 opened (post-R10
  residual + l1cont re-staff).
- README: R10 fold (R10 tables + ship + PGO, CURRENT numbers only).
- public: export.sh x2-identical + push (SHA in land reply).

## 1. COLLECTION (committed-only; 4/4 tips, drift 0)

| lane | SHA | verdict | port delta |
|---|---|---|---|
| r10-matrix | e00e71100 | RANKED + PGO + R9-CONFIRM | 3 harness files ONLY |
| r10-textdec | d646f7e72 | SHIP-CANDIDATE -> SHIP | dec.c +129/-37 |
| r10-l1cont | 0eb167199 | NO-SHIP (blocked, 0 commits) | none |
| r10-memo | 2e6a9d821 | RESIDENT + L1-THIRD | zero-diff |

- merge-base all == 0eb167199. file overlap between branches = 0.
  md5s match claims (bb5f2b9a/5fa2dea5/41ec58b7/cc1e7e4b).
- worktrees: matrix/memo/l1cont clean (0 uncommitted). textdec dirt =
  uncommitted tmp/matrix-regate2 deletions only (disk-war thinning,
  NOT committed, left alone). l1cont: no scratch on disk (d3-r10.*
  bins are Sep-23, unrelated). no lane carries except Q2-owed PMU.
- mailbox (main tmp, uncommitted by design): 2Q (textdec branch) + 1A
  (110 lines, 2fd3341f) + 1 HINT (47 lines, c098dccc), landed.
- main dirt untouched (staged bulk-deletes + port/src WIP in flight
  by other party; left strictly alone).
- claims at land: CLAIM-r10-l1cont.md + CLAIM-r10-memo.md (main tmp,
  ignored). matrix claim was committed on branch (dropped at land
  per precedent: no lane CLAIM lands). textdec claim already removed
  by lane. all r10 claims removed at end. no air-slot files live.

## 2. GATES (narrowed: 0 slower + >=5 rel-pts SEP flagship)

Both pp conventions: rel% = (opt-base)/base x100 (within-run A/B);
gap-pp = port-vs-Apple gap delta vs R10 ranking apple medians
(projected cross-run for ship; matrix pins next round).

### 2a. textdec SHIP-CANDIDATE -> SHIP (green, flagship text-L9-dec)

- Air n35 EXACT first-hand (cmp-local.txt IDENTICAL to cmp.txt):
  tL1d +71.9 SEP (416.67->716.33), tL5d +63.8 SEP (428.82->702.25),
  tL9d +63.6 SEP (431.78->706.21); mL1d +28.6 SEP, mL5d +41.9 SEP,
  mL9d +41.0 SEP. 6 SEP all opt-faster / 18 OV / 0 slower (grep
  SEPARATED(base faster) = 0). enc all OV (+-0.5%). zeros OV.
- AFFECTED-CELLS: shared fast loop touched -> full 24-cell A/B run
  (all dec + all enc + zeros). L1/L5 covered. L5 KILL-rule: HOLDS
  (0 SEP-slower; both L5 decs SEP-faster).
- GATE.log: 10/10 PASS (5 runs x 2 sides), load1 1.27 flat, pin
  taskpolicy-t0l0 uniform, ab-rc=0, PINS-OK, builds warn 0/0.
- bytes: FULL/HOLD/FRESH div.tsv header-only + summary div 0
  (12784/3008/3008). smoke-new PASS 1232/0. failparity 483 lines
  = header + 482 rows, out_equal!=1 count 0. 6-cell roundtrip IDENT.
- units: PASS-tally 1074/1074/1074 (default/scalar/base). FAIL-grep
  hits = 6 pre-existing XFAIL + 1 summary line (0 FAIL). default-vs-
  base file diff = 2 compile lines (build-log header only).
- ship == tested bytes: merged port/src/lzmesh_dec.c md5 bb5f2b9a ==
  staged Air-tested dec-new.c; dec-base.c == R9 5fa2dea5; enc.c ==
  41ec58b7 (untouched). no land rebuild needed (single-lane ship,
  no union). generic loop byte-verbatim (lane; R-014 clean).
- PMU caveat (disclosed, non-blocking): hardware PMU env-blocked
  both sides (ENOSPC); priced by R4-method static model (-14.4
  br/tok, -1 call/tok) + memo cross-check (B1 ranked #1 OPEN).
  margins (+63.6 vs +5 bar) don't need PMU to clear.
- gap-share: tL9d +17.9pp (-72.1->-54.2), tL5d +18.0pp (-71.7->-53.7),
  tL1d +21.2pp (-70.5->-49.3), mL1d +9.6pp (-66.7->-57.1),
  mL5d +15.3pp (-64.8->-49.5), mL9d +15.8pp (-63.8->-48.0).

### 2b. l1cont NO-SHIP (blocked, nothing to gate)

- branch == base (0 commits). worktree clean. claim live. no scratch.
- lane priced V-h3 (gate-hoist + B/M-cache) ~10br/token ~3.5-5% tx
  static-only; gcov union-tip (tx h3 20.3%, mx parse 10.7%); PMU
  unrun; no build; no gates; nothing green. verdict NO-SHIP with
  parent-visible cause (disk-full round). carry sec6.

### 2c. R9-ship re-confirm: CONFIRM x2 (fresh n=70 vs R9 n=70)

- text-L1-enc: R10 122.61 (120.25-123.33) vs R9 103.52
  (102.48-104.31). disjoint-above. rel +18.4% (union A/B +17.8).
  gap -68.1->-62.3 (+5.8pp; S26 predicted -62.7, within 0.4pp).
  level vs union A/B opt 121.24: +1.1%, inside. warmup killed the
  43.47 cold floor (suspect-opt run1 gone). CONFIRM.
- mixed-L1-enc: R10 158.33 (153.90-160.69) vs R9 135.28
  (132.14-137.67). disjoint-above. rel +17.0% (union A/B +17.4).
  gap -70.7->-65.5 (+5.2pp; S26 predicted -65.6, within 0.1pp).
  level vs union A/B opt 158.83: -0.3%, inside. CONFIRM.

### 2d. matrix + PGO (RANKED, first-hand)

- matrix: recompute-out.txt ranking lines == RANKING.md lines (top-5
  + all 24 medians/bands/verdicts/n match cmp-matrix.txt heads
  first-hand). 23 SEP / 1 OV (zeros-L0-dec n=66/70, same floor cell
  as R9; ns==0 drops). MATRIX.log: WARMUP present, bytes IDENT=9
  DIV=3 X-OK=12 XB=0 every run, rows 168/168, side order flips,
  pin uniform. oracle-now.bin md5 cc1e7e4b == R9 oracle (re-derived
  both sides). DIV data-lines == R9 (mixed L1 34181 DIV@1151, L5
  32799/32796, L9 32708/32707 -- timing-only round confirmed).
- top-5: text-L9-dec -72.1 (#1), text-L5-dec -71.7 (#2), text-L1-dec
  -70.5 (#3), mixed-L0-enc -69.7 (#4), mixed-L9-enc -67.1 (#5).
  decode owns 3 of top 5. R9 ships moved out (tL1e #6->#12, mL1e
  #3->#8). verdict pattern identical (19 Apple-faster / 4
  port-faster). zero flips. noise disclosed (text L0 dec +1.7pp
  wide-band; zeros quanta flips display-only).
- PGO: recompute-pgo-out.txt == RANKING.md PGO table first-hand
  (8 SEP all opt-faster / 16 OV). L0-enc slower caveat GONE:
  text L0 enc +3.0 SEP faster (was -16.0 SEP slower), mixed L0 enc
  +3.6 OV (was -12.9 SEP slower); cause = R9 E-stack emit codegen
  changed PGO layout. 0 SEP-slower anywhere. R9-touched uplifts
  hold or grow (mL1e +12.0 vs +11.0, tL1e +10.6 vs +10.4).
  PGO-IDENT 12/12. load1 1.34 flat. builds warn 0/2 (profile-data
  text, same as R4/R7/R9).

## 3. MAILBOX (2Q/1A + 1 HINT; Q2 owed, diff 1)

- Q-r10-textdec-1 (shipped-tip decode residual PMU) -> A1 (7/7
  anchors EXACT: TOK 32083+1 partial, SB 78/9694/22067, calls/tok
  1.1225/1.1326/1.2229 interpose PC-resolved, static 39.2/39.3/40.3
  br/tok BL-verified, match-memcpy 10.5/tok biggest leg, recents
  DEAD; PMU taken/cycles owed). consumed by textdec (B1 built).
  beds tmp/r10memo/dec-census/ + pmu/.
- Q-r10-textdec-2 (post-patch PMU + generic last-block takes) ->
  OWED (memo disk-blocked too; static model + census stand in).
  not blocking (no cell abandoned). carry sec6.
- memo HINT-L1-THIRD-R10 (mixed-L1 hist closes R9-NEEDS-b: 76.1/
  16.5/0.8/6.6; 343 long takes carry 67.7% extend-B, d6 x86 25%;
  J4 take-level KILL x2 cells chw 0/5178+0/34626; last-block
  generic PROVEN 6/6 sole room==ds reason, 11.8-20.6% tok, NEXT
  attack after textdec). beds tmp/r10memo/l1/.
- global Q/A otherwise paired (no drift; no other lanes owed).

## 4. LAND COMMITS (lanes/r10-land, then FF lanes/lane-4)

1. merge matrix (bench warmup protocol + RANKED evidence).
2. merge textdec SHIP (dec.c bb5f2b9a + gates + Air n35 + 2Q).
3. merge memo (beds + LANE; zero port diff).
4. land docs (LANE-R10-PARENT + SKIPPED S26 closed/S27 + README R10
   fold + ANSWER + HINT; CLAIM-r10-matrix dropped per precedent).
5. FF lanes/lane-4 -> r10-land tip (ref-only; main worktree dirt
   untouched; other party mid-flight).

## 5. PUBLIC + CLEANUP

- export: port/release/export.sh @ lane-4 tip, twice-identical
  (tree-sha256 in reply) -> gh clone/cp/commit/push ->
  clone-verify TREES-IDENTICAL.
- public SHA: in land reply.
- cleanup: CLAIM-r10-l1cont.md + CLAIM-r10-memo.md removed (main
  tmp). no air-slot files. worktrees kept. main dirt kept.
  /tmp scratch (cmp tallies, md5 checks) kept for review.

## 6. CARRIES (R11 seeds)

1. S27 post-R10 residual: textdec gaps projected tL9d -54.2 / tL5d
   -53.7 / tL1d -49.3 / mL9d -48.0 / mL5d -49.5 / mL1d -57.1
   (cross-run; matrix refresh for strict ranking).
2. l1cont re-staff: HINT-L1-THIRD lead (long-extend 343 takes) +
   owed gcov region map + PMU matrix (recipes staged, <1h green).
3. Q2 owed: post-patch PMU confirm of -14.4 br/tok static model +
   generic last-block take-dist for follow-up (+0.9/tok sized).
4. last-block generic 11.8-20.6% tok (room==ds cap semantics) =
   next decode attack after textdec ships.
5. PGO L0-caveat-gone: verify once more next round before closing.
6. disk war: round lost 1 flagship to ENOSPC; thin /tmp + stale
   scratch BEFORE staffing R11 (13Gi free at land).
