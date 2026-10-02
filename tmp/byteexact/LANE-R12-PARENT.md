# LANE-R12-PARENT (R12 land: SHIP l0 + SHIP h123, RANKED, memo 2/2; PROGRESS)

verdict: PROGRESS (2 flagship SHIPs fully-gated + fresh R12 ranking + memo; units canonical pinned) | base: lanes/lane-4 @49c308acf
branch: lanes/r12-land | worktree: tmp/wt-r12-land
style: caveman. fragments. numbers-first.

## 0. HEADLINE

- SHIP: l0 H1+H2+H3 L0 diet (4-lane hist + ctab put-clone +
  zero-lanes delete; enc 5c35b9af solo, union 0db0b219).
  mixed-L0-enc +43.1% SEP (261.51->374.25) + text-L0-enc +26.5%
  SEP (384.62->486.38), Air n=35, 0 SEP-slower over 24 cells.
  gap-pp vs R11 apple: mL0 -69.7->-56.6 (+13.1pp), tL0
  -61.2->-50.5 (+10.7pp). 8x/5x the >=5 bar.
- SHIP: h123 H123-reapply + H4 probe-diet (L1-best-spec +
  L1-skip-spec + lazy-once; enc 2385588d solo, union 0db0b219).
  6 SEP all opt-faster / 18 OV / 0 SEP-slower, Air n=35:
  mL1 +5.2 / mL5 +5.8 / tL1 +4.9 / tL5 +4.4 / tL9 +2.1 / mL9
  +3.3 SEP. gap-pp vs R12 apple: +2.3/+2.3/+2.0/+1.9/+0.9/
  +1.5pp. 2 flagships clear 5.
- union: single enc.c conflict (put-clone anchor: put_huff vs
  put_l0), resolved both-stacked-verbatim (all 122 l0 + 149 h123
  added lines present at multiplicity). merged enc 0db0b219,
  dec untouched db4ae6b7.
- ranking: fresh 24-cell tip n=70 R12 RANKED (23 SEP / 1 OV,
  zeros-L0-dec n=64/70; recompute x3 IDENTICAL first-hand) +
  PGO 8/16 re-measured (8 faster, 0 slower; tL1d suspect-watch
  CLOSED) + Apple exact-cap 6/6 (closes R11 gap-pp N/A) + R11
  6/6 CONFIRM + 24/24 UNMOVED. oracle cc1e7e4b x2. DIV
  5d68b09c x2 arms.
- narrowed (merged tree, all land-rerun first-hand): FULL 12784
  DIV=0 (68.9s) + HOLD 3008 DIV=0 + FRESH 3008 DIV=0 + units
  default 1083/1076 + scalar 1074/1067 rc=0 PASS-lines md5
  IDENTICAL base (78dd0b77/9b88645e) + smoke 1232/0 PASS.
  builds rc=0 warn 0 both trees.
- units-reconcile-ONCE (sec2d): canonical default 1083-anywhere/
  1076-linestart + scalar 1074/1067, 0 FAIL, 6 XFAIL. drift
  explained (count-method + l0 stale-lib scalar rerun, N1).
- Q/A: 2 r12 Qs (h123-1/2) -> 2/2 ANSWERs landed. Q-files
  committed by land (were main-mailbox-only). diff 0 after land.
- SKIPPED: S28 CLOSED (R11 residual consumed). S29 opened (R12
  residual). README: R12 fold (tables + 2 ships + PGO, CURRENT
  numbers only). public: export.sh x2-identical + push (SHA in
  land reply). comms: PENDING/TRACKED (sec1/4; branch SHA or
  carry in land reply).

## 1. COLLECTION (committed-only; merge-bases all == 49c308acf)

| lane | SHA | verdict | port delta |
|---|---|---|---|
| r12-matrix | 590caa277 | RANKED+PGO+xcap+R11-CONFIRM | harness ONLY (air_matrix pins + r12matrix/) |
| r12-l0 | 4ff6ffc0c | SHIP-CANDIDATE -> SHIP | enc.c H1+H2+H3 (5c35b9af) + r12l0 rig |
| r12-h123 | 264553b50 | SHIP-CANDIDATE -> SHIP | enc.c H123+H4 (2385588d) |
| r12-memo | 59c24e6d1 | RESIDENT 2/2 answered | zero-diff |
| r12-comms | (sec4) | INFRA (tmp/ only) | zero-diff (verified at merge) |

- file overlap 6/6 pairs = 0 except l0-vs-h123 enc.c (1 file,
  1 anchor, both-stacked-verbatim; sec2c). md5s match claims
  (41ec58b7/5c35b9af/2385588d/0db0b219/db4ae6b7/cc1e7e4b/
  5d68b09c/859286b6).
- worktrees: matrix/l0/memo clean (0 uncommitted). h123 dirt =
  untracked port/results/smoke/ scratch only (regenerable;
  evidence committed; left alone, R11 precedent). r11-l1cont2
  same untracked smoke scratch (other round; untouched).
  p17-pack/p18-finder modified (other lanes mid-flight;
  untouched).
- main dirt KEEP-DIRTY (cause: other-party staged purge in
  flight since R11 land: 14569 staged bulk-deletes of tmp
  evidence + old-bench dirs + port/src revert to pre-R2-STORE
  vintage (staged enc 437e7f7d, no R2-STORE/R8-L9/R11-LASTBLOCK
  markers; index mtime 10-02 00:56); disk files gone too.
  R11-PARENT sec1 logged the same flight (13510 then). land
  worked in tmp/wt-r12-land only; main index + disk untouched.
  NOTE: main HEAD now lanes/r12-comms (comms builder live
  there); still untouched by land.)
- mailbox: Q-r12-h123-1/2 existed main-mailbox-only (ignored,
  md5 938c0695/f5cebcb4). land copied + committed them (Q/A
  pairing on record). ANSWERs already committed on memo branch.
- claims at land: none r12-live (no CLAIM-r12-* or air-slot
  files in main tmp/; matrix dropped its own at 590caa277;
  other lanes never held). nothing to remove.
- spill: main tmp/d3-r12.*.bin (3x13KB identical, Sep 23) is
  NOT R12-round (predates round; no referrer) -> left alone.
  no other r12 strays in shared tmp (ls + find verified).
- lane-nit log (all non-blocking, evidence authoritative): N1
  l0 "scalar 1076" = stale-lib rerun (ar without -c recompile;
  ^PASS md5 == default 78dd0b77) -> land clean-rebuilt scalar
  1067/1074 parity IDENTICAL (sec2d). N2 h123 "H123-alone mL1
  -0.4 OV ab1-n25" unattested (no artifacts committed or live;
  SHIP adjudicates union-vs-base directly). N3 h123 Air build
  warn-0 unattested (build log = bin md5s + clang only) ->
  land merged rebuild warn 0 (superset code). N4 h123
  cmp-local.txt lacks 2 provenance header lines (values
  IDENTICAL to land recompute; headers corroborate LANE).
  N5 memo mixed-slope-0 model projected ~+0 mixed but H4
  measured mL1 +5.2/mL5 +5.8 SEP (model miss; text +1.1 over
  banked lands inside +1-2.5 proj; R13 mechanism note). N6 l0
  tmp/r12l0 evidence uncommitted by lane -> land staged the
  small high-value set (944K: air + ab-local + findings +
  summaries + logs + pmu + samples; vectors/binaries/traces/
  dSYM/superseded-direct excluded-regen).

## 2. GATES (narrowed: 0 slower + >=5 rel-pts SEP flagship)

Both pp conventions: rel% = (opt-base)/base x100 (within-run
A/B); gap-pp = port-vs-Apple gap delta vs ranking apple medians
(R11 apple for l0, R12 apple for h123; memo R12-apple projs
noted where they differ).

### 2a. l0 SHIP-CANDIDATE -> SHIP (FIRST flagship on #1 + #7)

- Air n35 first-hand (cmp.txt read fully + cmp.py rerun on
  pulled TSVs byte-IDENTICAL): mixed-L0 +43.1% SEP
  (261.51->374.25, bands 252-264 vs 352-377) + text-L0 +26.5%
  SEP (384.62->486.38, bands 381-387 vs 477-488); L1/L5/L9 enc
  OV (+0.3..+0.6); dec OV (dec.c untouched); zeros OV (floor).
  verdicts 2 SEP / 22 OV. grep SEPARATED(base faster) = 0.
- GATE.log: WARMUP present+discarded, PASS all runs, rows=168,
  pin uniform, load1 1.07-1.15, rc=0. bases corroborate R11
  (mL0 261.51 EXACT).
- ship == tested bytes: committed staged enc-new.c 5c35b9af ==
  ship == gated bytes; enc-base 41ec58b7 == base; dec
  db4ae6b7 untouched. bins differ (expected).
- bytes first-hand (live logs + findings): FULL 12784/0 +
  HOLD 3008/0 + FRESH 3008 fail-5/5 rows IDENTICAL + d77
  57904-direct fail-90/90 rows IDENTICAL (NEW=0 FIXED=0) +
  units default 1076 ^PASS md5 78dd0b77 base==gated (N1: lane
  scalar == default rerun; land scalar sec2d) + smoke 1232/0.
- gap-share: rel% mL0 +43.1 / tL0 +26.5 (flagships, 8x/5x
  bar). gap-pp vs R11 apple (862.07/982.95, verified in R11
  RANKING): mL0 -69.7->-56.6 (+13.1pp) / tL0 -61.2->-50.5
  (+10.7pp). memo R12-apple projs: +13.2/+10.6pp (same story).
- AFFECTED-CELLS: u35_lengths + emit_write = L0 + L1-litonly;
  L5/L9/dec covered by full 24-cell A/B (all OV, 0 slower).
- HINT-IM ack (relay arrived post-commit; cited here, N/A to
  committed LANE-R12-L0): memo L0-BEDS USED (sec2f corroborates
  prelim numbers EXACTLY + banks huff_ord+rank ~12% mixed
  residual to S29; p16-overlap FLAG cleared by units parity
  sec2c). sibling h123 SHIP read: H4 L1-best/skip-spec +
  lazy-hoist NOT transferable to L0 (u37_best/skip/lazy arms
  never fire on L0 paths; L0 prize is hist/emit data-flow);
  negatives respected (no validity-hoist, no J4/span/rep/E6
  touches -- l0 hunks touch none).

### 2b. h123 SHIP-CANDIDATE -> SHIP (S28 H123 + H4 diet)

- Air ab1 n35 first-hand (cmp-local.txt read fully + cmp.py
  rerun values-IDENTICAL modulo 2 header lines, N4): 6 SEP /
  18 OV: mL1 +5.2 (158.83->167.11) / mL5 +5.8 (119.27->126.14)
  / tL1 +4.9 (122.55->128.53) / tL5 +4.4 (97.62->101.92) /
  tL9 +2.1 / mL9 +3.3, all SEP opt-faster. L0s/zeros +0.0 OV.
  dec OV (enc-only; mL5d +5.8 OV wide-band noise, bands
  overlap). grep SEPARATED(base faster) = 0.
- GATE.log: WARMUP x4 discarded, PASS, rows 168/168 x10,
  load1 1.60 flat, pin uniform, rc=0. BB hot at stage, quiet
  at A/B (disclosed). slot polled x3 clear. 60s cooldown.
- ship == tested bytes: Air bins new 05df8263 / base 4c1d1e5b
  match LANE (differ, expected); sources rm'd both sides per
  LANE (R11-l1cont2 precedent: bin-md5 chain accepted). N3
  warn-0 closed by land rebuild (sec2c).
- bytes first-hand (committed): FULL/HOLD/FRESH 12784/3008/3008
  DIV=0 vs lane-4 base + same vs H123 (H4-only) + units
  1083/1074 rc=0 (md5s == land canonical sec2d) + smoke
  1232/0 PASS + local35 rc=0 schema-only NO-CLAIM (0/24 SEP).
- gap-share: rel% mL1 +5.2 / mL5 +5.8 / tL1 +4.9 / tL5 +4.4 /
  tL9 +2.1 / mL9 +3.3 (2 flagships clear 5). gap-pp vs R12
  apple: mL1 -66.0->-63.7 (+2.3pp), mL5 +2.3pp, tL1 +2.0pp,
  tL5 +1.9pp, tL9 +0.9pp, mL9 +1.5pp. base drift +0.3..+1.4%
  disclosed. H4-vs-memo: text +1.1 over banked +3.8 lands
  inside memo +1-2.5 proj; mixed +5.2/+5.8 EXCEEDS slope-0
  model (N5, R13 note).
- AFFECTED-CELLS: u37_best/skip/lazy + g1 huff-put = L1/L5/L9
  enc + L1-litonly; L0/dec/zeros covered by full 24-cell A/B
  (all OV, 0 slower).

### 2c. union (merged tree 0db0b219, all land-rerun)

- resolution: 1 conflict (put-clone anchor). put_huff (h123,
  val/n + mask) + put_l0 (l0, packed-e mask-free) stacked
  verbatim, huff-first. all 122 l0 + 149 h123 added lines
  present at multiplicity (line-level audit, 0 missing).
  0 markers. 9 l0 + 1 h123 call sites intact.
- p16-overlap FLAG (memo L0-BEDS sec3) CLEARED: acc_put* family
  untouched (P16 contract holds); clones are additive. proof:
  units PASS-lines md5-IDENTICAL base (sec2d).
- merged gates (scratch /tmp/r12land, base vs merged CLIs):
  build rc=0 warn 0 both (merged ddf241d9, base 42bf0b0c).
  FULL 12784 DIV=0 (68.9s) + HOLD 3008 DIV=0 (13.2s) + FRESH
  3008 DIV=0 (13.3s) via committed prescreen_full.py. units
  sec2d. smoke 1232/0 PASS (44.6s, oracle main tmp).
- no Air re-run of union (narrowed-gate precedent: disjoint
  regions -- L0 emit/hist vs L1/L5/L9 parse; per-ship A/Bs +
  merged byte gates adjudicate).

### 2d. units-reconcile-ONCE (canonical pin)

- land rebuilt base + merged, default + scalar-clean, rc=0 x4.
  default: 1083 PASS-anywhere / 1076 ^PASS, 0 FAIL, 6 XFAIL,
  ^PASS md5 78dd0b77 base==merged. scalar: 1074 / 1067,
  0 FAIL, 6 XFAIL, ^PASS md5 9b88645e base==merged. XFAIL
  md5s IDENTICAL both modes.
- CANONICAL: default 1083/1076 + scalar 1074/1067 (quote as
  anywhere/linestart pair). drift explained: 1083 vs 1076 =
  count method (7 summary lines contain PASS off-linestart);
  1074 = scalar-anywhere (scalar ^PASS = 1067, 9 NEON-only
  tests absent); l0 "scalar 1076" = stale-lib rerun (N1).
- 5-way cross-check: default 78dd0b77 == land-base ==
  land-merged == l0-base == l0-gated == h123-H4. scalar
  9b88645e == land-base == land-merged == h123-H4.

### 2e. matrix + PGO + exactcap (RANKED, first-hand)

- matrix: recompute12.py rerun byte-IDENTICAL to committed
  out; RANKING == recompute 24/24 (0 mismatches, land
  checker). 23 SEP / 1 OV (zeros-L0-dec n=64/70). top-5:
  mL0e -69.8 / mL9e -66.7 / mL1e -66.0 / mL5e -66.0 /
  tL9e -65.5. bytes IDENT=9 DIV=3 X-OK=12 XB=0 all 10 runs;
  DIV datalines md5 5d68b09c x2 arms. oracle cc1e7e4b x2.
  WARMUP x24 GATE + x2 MATRIX. rows 168/168. pin uniform.
  loads 1.10-1.70. BB disclosed quiet. harness diff =
  pins-only (EXPECT_SHA 49c308acf + dec db4ae6b7 +
  exactcap serial-guard) + new r12matrix/ twin (3 code lines).
- PGO: shim rerun IDENTICAL (path-normalized). 8 SEP all
  opt-faster (tL0e +2.6 / tL1e +11.0 / tL5e +4.3 / tL9e +6.1 /
  tL9d +5.2 / mL1e +13.4 / mL5e +10.4 / mL9e +8.3) / 16 OV /
  0 slower. tL1d suspect-watch CLOSED (OV +2.9, no flag).
  tL5d SEP->OV (+6.5). PGO-IDENT 12/12. loads 1.23-1.29.
- exactcap: shim rerun IDENTICAL. exact gaps tL1d -47.8 /
  tL5d -53.0 / tL9d -53.9 / mL1d -57.0 / mL5d -48.4 / mL9d
  -48.5 (all SEP Apple n=70); xshape +1.2/+0.2/+0.6/+0.5/
  +1.1/+0.0 vs R11 std. R11 gap-pp N/A closed.
- R11 CONFIRM 6/6 (rel -0.3/+0.1/+0.0/-2.1/+0.0/-2.0, medians
  inside A/B-opt bands; inputs spot-checked vs xcap recompute
  EXACT) + UNMOVED 24/24 std (rel within +-2.9%).

### 2f. memo (RESIDENT, 2/2 first-hand)

- A-h123-1 answers Q1 (a/b/c): per-arm census (29.4/16.9
  br/take; R11 ~30/12% conflation corrected) + bound-hoist
  solo KILL (net 2.8%/1.2% br -> +0/+0.3-0.6 time).
- A-h123-2 answers Q2 (a/b/c): skip census (miss 80%/21%,
  step-1 96-100%, VISIT 100%) -> skip-spec branch KILL
  (store-side remains); walk census (0.39/0.82 links/q) ->
  hide-split KILL (<=0.8%); rep-shell -6 count CONFIRM (time
  OPEN, Air adjudicated +5.2/+4.9); l1d H123-neutral.
- beds committed: probe/ (mkcensus12 41 anchors + census12.c +
  4 census logs + take-census) + pmu/ (cells12.csv 24 runs +
  run scripts + opts + staged-enc-h123.c md5 859286b6 ==
  LANE) + l0x/ (L0-BEDS + 2 samples). T4 buckets EXACT vs R11
  (claimed; census logs committed for review).
- L0-BEDS corroborates l0 prelim EXACTLY (261.51->374.25 /
  384.62->486.38) + prices residual (huff_ord+rank ~12%
  mixed / ~1% text -> S29) + p16 FLAG (cleared sec2c).

## 3. MAILBOX (2 r12 Qs -> 2/2 As; diff 0)

- Q-r12-h123-1 (probe census + bound-hoist price) -> A1
  (KILL solo; sec2f). Q-r12-h123-2 (skip + walk + l1d) -> A2
  (KILLs + CONFIRM + neutral; sec2f). Q-files committed by
  land (sec1); A-files on memo branch. answers/ re-checked
  pre-finalize: nothing new addressed to land.
- R12 Qs otherwise: none filed (l0/matrix/memo filed 0).
  global Q/A otherwise paired (no other open r12 items).

## 4. LAND COMMITS (lanes/r12-land, then FF lanes/lane-4)

1. merge matrix RANKED+PGO+xcap+R11-CONFIRM (harness + evidence).
2. merge memo beds (bed-only + ANSWERs, zero port diff).
3. merge l0 SHIP (enc 5c35b9af + rig + LANE).
4. merge h123 SHIP (enc 2385588d + LANE + evidence; enc.c
   union-resolved both-stacked-verbatim, merged 0db0b219).
5. (comms merge-add here iff branch commits before FF; verify
   self-test latencies <1s + zero port/ diff + watcher ext
   sane; else carried, sec6.)
6. land docs (this LANE + SKIPPED S28-closed/S29 + README R12
   fold + Q-files + l0 evidence stage).
7. FF lanes/lane-4 -> r12-land tip (ref-only; main worktree +
   all other dirt untouched).

## 5. PUBLIC + CLEANUP

- export: port/release/export.sh @ lane-4 tip, twice-identical
  (tree-sha256 in reply) -> gh clone/cp/commit/push ->
  clone-verify TREES-IDENTICAL.
- public SHA: in land reply.
- cleanup: nothing r12-live to remove (sec1 spill audit).
  /tmp/r12land/ scratch (gates, recomputes, cmp tallies, md5
  checks, TSV shims) kept for review. no worktrees pruned
  (r12 set is this round's; older sets other parties').

## 6. CARRIES (R13 seeds)

1. S29 post-R12 residual: l0 ships L0 (mL0e proj -56.6 ~#10,
   tL0e proj -53.2 ~#11); h123 ships L1s/L5s/L9s (gap-pp
   +0.9..+2.3). matrix refresh for strict ranking (R13).
2. L0 residual: huff_ord + rank_assign (~12% mixed, ~1% text;
   stable-sort-output by construction, wide blast radius incl
   g1 callers => separate lane, full gates) + bitc V2d loop
   (~9-10%, no design) + hist/emit remainders.
3. memo mixed-slope miss (N5): H4 mixed +5.2/+5.8 unexplained
   by branch model (slope 0.0). price the mechanism (fetch/
   ILP? L5-drain skip side-effects?) before stacking more.
4. text-L1 +4.9 wobble: one more +0.1-1% diet or PGO-stack
   (+11.0 PGO on tL1e, holds 3 rounds) closes residual.
5. H4b hide-split KILLED (<=0.8%); skip store-side REMAINS
   (memory-heavy: 1br + 4 stores + load + mul); skip COUNT =
   finder quality (out of scope). memory-side L1 still open
   (head-table random; per-site l1d attribution deferred).
6. PGO text-L5-dec SEP->OV (+6.5): watch next re-measure
   (variance or drift?).
7. disk war: no ENOSPC/EMFILE this round. keep /tmp + stale
   scratch thin before staffing R13.
8. comms carry (if unmerged at FF): lanes/r12-comms infra
   merges next land after builder commits (verify per sec4).

## ACK (parent relays)

- ACK-HINT-IM: L0-beds + sibling-h123 citations folded sec2a
  (relay arrived after l0 commit; parent LANE carries them).
- ACK-ROLE-CONDITIONAL-B: comms merge-add executed iff branch
  commits before FF (SHA in sec1 table + land reply); else
  carried per sec6.8.
