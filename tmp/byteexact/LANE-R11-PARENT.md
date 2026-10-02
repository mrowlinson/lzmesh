# LANE-R11-PARENT (R11 land: SHIP lastblock, RANKED, l1cont2 HOLD; PROGRESS)

verdict: PROGRESS (1 flagship SHIP fully-gated + fresh R11 ranking + memo; 2nd flagship HOLD green-below-bar) | base: lanes/lane-4 @4962f2277
branch: lanes/r11-land | worktree: tmp/wt-r11-land
style: caveman. fragments. numbers-first.

## 0. HEADLINE

- SHIP: lastblock 33df9b9ab outlined EQ leg (room==ds exact-cap last
  block, dec.c +324/-0 db4ae6b7). 0-conflict merge. 1 file port/src.
  enc untouched 41ec58b7. generic loop byte-verbatim.
- ranking: fresh 24-cell tip n=70 R11 RANKED (23 SEP / 1 OV, same OV cell
  zeros-L0-dec n=65/70; EXACT-24/24 recompute first-hand) + PGO 9/15
  re-measured (9 faster, 0 slower; L0-enc caveat CLOSED; EXACT
  first-hand). oracle green cc1e7e4b == R5/R7/R9/R10. warmup live.
- R10 re-confirm: 6/6 CONFIRM (bands disjoint-above R10, both conventions;
  2 medians reproduce A/B opt EXACTLY). no unship. details sec2d.
- narrowed: lastblock flagship exact text-L1-dec +26.0 SEP (n=35v2,
  0 slower over 48 std+exact cells) SHIP. L5 KILL-rule HOLDS (0
  SEP-slower; std L5s OV-or-better x2 shapes). cmp IDENT first-hand.
- l1cont2: HOLD (green below bar: text-L1 +3.8 SEP < 5, land recompute
  EXACT 2/22/0). bytes + units + smoke green. enc NOT merged.
  carries as H123 base + memory-side lead (sec6).
- bytes first-hand: lastblock FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0
  x2 cap-modes = 37600 DIV=0. units default 1083 + scalar 1074
  PASS-lines md5-IDENTICAL base (land-rebuilt on merged tree, warn 0).
  smoke 1232 PASS. failparity 964/0. staged dec-new == ship db4ae6b7.
- gap-share vs R11 ranking: rel% exact-shape +26.0/+15.7/+15.7 (within-run
  A/B); gap-pp N/A (no Apple exact-cap baseline) + ranked cells UNMOVED
  (std-shape A/B 0 SEP/24 OV, text-dec +3.9/+3.5/+3.2 OV noise).
- Q/A: 52Q/89A on base, 1 open (r10-textdec-2) -> ANSWER landed (beds
  cross-checked first-hand). diff 0 after land. R11 Qs: none filed.
- SKIPPED: S27 CLOSED (R10 residual consumed). S28 opened (R11 residual).
- README: R11 fold (R11 tables + ship + PGO, CURRENT numbers only).
- public: export.sh x2-identical + push (SHA in land reply).

## 1. COLLECTION (committed-only; 4/4 tips, drift 0)

| lane | SHA | verdict | port delta |
|---|---|---|---|
| r11-matrix | 0e94bf651 | RANKED + PGO + R10-CONFIRM | 1 harness file ONLY (pins) |
| r11-lastblock | 33df9b9ab | SHIP-CANDIDATE -> SHIP | dec.c +324/-0 |
| r11-l1cont2 | 00d6e89a3 | HOLD (below bar) | NONE merged (enc 859286b6 held out) |
| r11-memo | 7dea4579c | RESIDENT JOB0 done | zero-diff |

- merge-base all == 4962f2277. file overlap between lanes = 0 (6/6 pairs).
  md5s match claims (db4ae6b7/bb5f2b9a/41ec58b7/cc1e7e4b/93e58ca0).
- worktrees: matrix/lastblock/memo clean (0 uncommitted). l1cont2 dirt =
  untracked port/results/smoke/ scratch only (regenerable smoke outputs;
  evidence committed; left alone). no other lane carries.
- mailbox: ANSWER-r10-textdec-2 existed UNCOMMITTED (main tmp, ignored,
  md5 4163de8a, memo "filed" but never committed). land cross-checked vs
  committed beds (sec3) then committed it. Q-file was on base already.
- main dirt untouched (13510 staged bulk-deletes + port/src WIP in flight
  by other party; left strictly alone).
- claims at land: CLAIM-r11-memo.md (main tmp, ignored) + CLAIM-r11-matrix
  (committed on matrix branch, dropped at land per precedent: no lane
  CLAIM lands). l1cont2/lastblock claims already removed by lanes.
  all r11 claims removed at end. no air-slot files live.
- lane-nit log (all non-blocking, evidence authoritative): N1 lastblock
  LANE "std load1 1.28" vs committed GATE/cmp 1.73 flat (v1 number
  copied); N2 l1cont2 LANE "units 1076" vs committed 1083 x4 IDENTICAL
  (stale count, parity holds); N3 lastblock v2air build logs 0-byte
  (warn-0 unattested) -> land rebuilt first-hand warn 0; N4 memo ANSWER
  uncommitted (above).

## 2. GATES (narrowed: 0 slower + >=5 rel-pts SEP flagship)

Both pp conventions: rel% = (opt-base)/base x100 (within-run A/B);
gap-pp = port-vs-Apple gap delta vs R11 ranking apple medians
(N/A when the ship shape has no Apple baseline; then ranked-cell
movement is quoted instead).

### 2a. lastblock SHIP-CANDIDATE -> SHIP (green, flagship exact text-L1-dec)

- Air n35v2 EXACT first-hand (cmp-local md5 IDENTICAL both shapes):
  exact text-L1/L5/L9-dec +26.0/+15.7/+15.7 SEP (593.82->748.50 /
  629.72->728.86 / 626.57->724.64); mixed-dec +6.9/+7.7/+6.1 OV;
  enc/zeros OV. std shape 0 SEP/24 OV (text-dec +3.9/+3.5/+3.2 OV).
  grep SEPARATED(base faster) = 0 both files. 0 slower over 48 cells.
- AFFECTED-CELLS: additive EQ leg (+324/-0, generic verbatim) -> full
  24-cell A/B run x2 shapes (all dec + all enc + zeros). L1/L5 covered
  both shapes. L5 KILL-rule: HOLDS (0 SEP-slower; exact L5s SEP-faster,
  std L5s OV-or-better).
- GATE.log: WARMUP present, load1 1.73 flat, pin taskpolicy-t0l0 uniform,
  rows=168, rc=0 (N1: LANE text says 1.28, log says 1.73; log wins).
- bytes: 6/6 summary div 0 (12784/3008/3008 x exact+slack) + div.tsv
  header-only x6. failparity 482+482 rows, out_equal!=1 count 0.
  smoke-new PASS 1232/0 (28.5s). 6-cell roundtrip IDENT (lane).
- units: land-rebuilt on MERGED tree: default 1083/0 + scalar 1074/0,
  PASS-lines md5 IDENTICAL committed base (2154ee69/4142825b).
  builds rc=0 warn 0 (cli + default + scalar-clean; N3 closed).
- ship == tested bytes: merged port/src/lzmesh_dec.c md5 db4ae6b7 ==
  staged Air-tested dec-new.c; dec-base.c == R10 bb5f2b9a; enc.c ==
  41ec58b7 (untouched). no land re-gate needed (single-lane ship,
  no union). v1-kill rows confirmed (n35 std text-dec -5.4/-6.6/-6.8
  SEP slower, 3/21; layout-pollution kill stands).
- gap-share: rel% +26.0/+15.7/+15.7 exact-shape (flagship cell +26.0,
  bar 5 cleared 5x). gap-pp: ranked cells UNMOVED (std A/B all OV;
  text-dec std uplifts noise-level, NO-CLAIM). no Apple exact-cap
  baseline exists -> no projected gaps (mixing shapes refused).

### 2b. l1cont2 HOLD (green below bar, land recompute EXACT)

- Air ab1 n25 land re-derive from committed TSVs (min-max bands):
  text-L1-enc +3.8 SEP (122.73->127.36, bands disjoint) + text-L5-enc
  +1.7 SEP, 22 OV, 0 SEP-base. TALLY 2/22/0 = LANE verbatim.
  No committed cmp file (lane compared out-of-tree); land script
  /tmp/r11land/l1c2_cmp.py kept for review.
- bar: SHIP needs >=5 SEP an L1 cell. +3.8 fails. HOLD stands.
  no mirror (mirrors confirm means; bar needs mechanism).
- bytes: FULL/HOLD/FRESH div.tsv header-only + summary div 0
  (12784/3008/3008). smoke 1232/0 PASS. units 1083 x4 PASS-lines
  md5-IDENTICAL (N2: LANE text 1076 stale). Air build warn 0,
  bins de14f862/d9ddf287 match LANE. GATE 5 runs warmup+PASS,
  load1 1.27 flat, pin uniform, rows=120, DONE.
- enc 859286b6 NOT merged (HOLD: verdict + evidence only). banked as
  H123 base for R12 (sec6). 343-extend + load-fusion + J4 + span-vol
  KILLs banked with cause.

### 2c. R10-ship re-confirm: CONFIRM x6 (fresh n=70 vs R10 n=70)

- text-L1-dec: R11 716.33 (698.32-728.86) vs R10 417.01
  (404.47-420.24). disjoint. rel +71.8% (A/B +71.9).
  gap -70.5->-49.0 (+21.5pp). vs A/B opt 716.33: +0.0% EXACT. CONFIRM.
- text-L5-dec: R11 704.23 (686.81-712.45) vs R10 428.08
  (422.30-430.29). disjoint. rel +64.5% (A/B +63.8).
  gap -71.7->-53.2 (+18.5pp). vs A/B opt: +0.3%. CONFIRM.
- text-L9-dec: R11 702.25 (690.42-714.49) vs R10 430.29
  (424.38-434.03). disjoint. rel +63.2% (A/B +63.6).
  gap -72.1->-54.5 (+17.6pp). vs A/B opt: -0.6%. CONFIRM.
- mixed-L1-dec: R11 1041.67 (983.48-1127.15) vs R10 816.99
  (771.60-862.07). disjoint. rel +27.5% (A/B +28.6).
  gap -66.7->-57.5 (+9.2pp). vs A/B opt: -0.8%. CONFIRM.
- mixed-L5-dec: R11 1344.09 (1157.41-1455.20) vs R10 936.34
  (822.37-961.54). disjoint. rel +43.5% (A/B +41.9).
  gap -64.8->-49.5 (+15.3pp). vs A/B opt: +0.0% EXACT. CONFIRM.
- mixed-L9-dec: R11 1237.62 (1058.43-1288.66) vs R10 871.09
  (786.16-912.41). disjoint. rel +42.1% (A/B +41.0).
  gap -63.8->-48.5 (+15.3pp). vs A/B opt: -1.0%. CONFIRM.
- R10 refs spot-checked vs lanes/lane-4 RANKING (tL1d + mL5d EXACT).
  R11 medians/bands == recompute-out.txt 24/24 first-hand.

### 2d. matrix + PGO (RANKED, first-hand)

- matrix: recompute-out.txt rows 1-24 == RANKING.md 24/24 (medians/
  bands/verdicts/n). 23 SEP / 1 OV (zeros-L0-dec n=65/70, same floor
  cell as R10; ns==0 drops). MATRIX.log: WARMUP present, bytes
  IDENT=9 DIV=3 X-OK=12 XB=0 every run, rows 168/168, pin uniform.
  oracle-now.bin md5 cc1e7e4b == R10 (re-derived both sides).
  DIV data-lines md5 93e58ca0 x10 AND == R10 run1 EXACT (mixed L1
  34181/34181 DIV@1151, L5 32799/32796, L9 32708/32707 -- timing-only
  round confirmed, enc bytes untouched).
- top-5: mixed-L0-enc -69.7 (#1), mixed-L9-enc -66.9 (#2),
  mixed-L5-enc -65.7 (#3), mixed-L1-enc -65.4 (#4), text-L9-enc
  -65.3 (#5). top-8 ALL enc; decode evicted (#9 mixed L1 dec -57.5).
  verdict pattern identical (19 Apple-faster / 4 port-faster).
  zero flips. noise disclosed (zeros quanta, text-L0 wide bands).
- PGO: recompute-pgo-out.txt == RANKING.md PGO table first-hand
  (9 SEP all opt-faster / 15 OV, verdicts line 9/15). text-L5/L9-dec
  newly SEP (+8.4/+8.3; fast-loop v2 is PGO-responsive). text-L1-dec
  SEP->OV (+7.8 suspect-run, median holds). L0-enc caveat CLOSED:
  text L0 enc +2.7 SEP faster, mixed L0 enc +1.7 OV, 0 SEP-slower
  2nd straight round. PGO-IDENT 12/12. load1 1.58 flat. builds
  warn 0/2 (profile-data text, same as R4/R7/R9/R10).

## 3. MAILBOX (52Q/90A; r10-textdec-2 CLOSED, diff 0)

- Q-r10-textdec-2 (post-patch PMU + generic take-dist) -> A2 (landed
  this round). land cross-checks vs committed r11-memo beds: TOK_G
  3784/32084 = 11.79% EXACT (cnt file), MT_G buckets 0/19/2387/1371/
  6/0 EXACT, CAP_G_ROOMMATCH=1 rest 0 EXACT, br/tok arithmetic
  1.563e9/1500/32083 = 32.48 EXACT (cells11.csv). static-delta
  verdicts CONFIRM (dBr -13.5/-13.4/-12.8 vs -14.4; dCalls -0.87/
  -0.86/-0.78 vs -1.0 rounding-noted); absolute pedestal ~12 owed
  (open, not asked). consumed by lastblock (Q2b sizing +0.94 holds;
  room==ds semantics proven). beds tmp/r11memo/.
- R11 Qs: none filed (0 queries-diff on all 4 lanes; memo polls P1-P4
  diff 0). global Q/A otherwise paired (full comm diff: only
  r10-textdec-2 was open on base).

## 4. LAND COMMITS (lanes/r11-land, then FF lanes/lane-4)

1. merge matrix (bench pin-only + RANKED evidence). CLAIM dropped at tip.
2. merge lastblock SHIP (dec.c db4ae6b7 + gates + Air n35v2 + v1 n35).
3. merge l1cont2 HOLD (LANE + evidence; enc.c restored to base).
4. merge memo (beds + LANE; zero port diff).
5. land docs (LANE-R11-PARENT + SKIPPED S27 closed/S28 + README R11
   fold + ANSWER-r10-textdec-2; CLAIM-r11-matrix dropped per precedent).
6. FF lanes/lane-4 -> r11-land tip (ref-only; main worktree dirt
   untouched; other party mid-flight).

## 5. PUBLIC + CLEANUP

- export: port/release/export.sh @ lane-4 tip, twice-identical
  (tree-sha256 in reply) -> gh clone/cp/commit/push ->
  clone-verify TREES-IDENTICAL.
- public SHA: in land reply.
- cleanup: CLAIM-r11-memo.md removed (main tmp). CLAIM-r11-matrix dropped
  in land (step 5). no air-slot files. r10 worktrees pruned iff clean
  (no --force); other worktrees kept. main dirt kept. /tmp/r11land/
  scratch (cmp tallies, md5 checks, TSV stage) kept for review.

## 6. CARRIES (R12 seeds)

1. S28 post-R11 residual: lastblock exact-shape wins (+26.0/+15.7/+15.7
   SEP) have no Apple baseline; ranked gaps unmoved (mixed-L0-enc
   -69.7 still #1, top-8 all enc). matrix refresh for strict ranking.
2. H123 HOLD base: text-L1 +3.8 SEP banked; stack +1.5-2% (probe-diet?)
   to clear 5, or land as L5-safe filler with a bigger flagship.
3. memory-side L1: branches -7.7% -> time +0/+3.8 = tables dominate
   (head 2^hb random; skip path 40% mixed untouched). l1d PMU owed
   (xctrace call-mode hung once; rerun).
4. probe-diet: per-take fixed arms ~30br x takes (12% text branches);
   needs bound-hoist design (measure/fill 2-pass?).
5. PGO text-L1-dec suspect-run: single-run excursion or new variance?
   watch next re-measure.
6. static-absolute ~12 br/tok pedestal (loop/lib cost) + same-loop base
   bottlenecks + mixed-cell PMU (memo open, not asked).
7. disk war: no ENOSPC/EMFILE this round (410Gi free at land). keep
   /tmp + stale scratch thin before staffing R12.
