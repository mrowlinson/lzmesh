# LANE-P18-FINDER (p18-finder; base 26dd545a; FIRST Air timing slot)

STYLE: caveman. Wall: black-box + own-source only. Territory: e09-scale
matchfinder + parse structures on text-256k. Target: 1 cell (text enc L9
Apple +7.0% SEP); all else NO-CLAIM/Apple-floor.

## 0. verdicts (numbers first)

- (PENDING TAKESHADOW battery) flood-delete: ROUTE iff TAKE-LIVE=0 + 100%
  K1-K5 + bed==base (FULL findings 91/3/9 match + div==360 cross-check).
  Ceiling ~14.7% text (~2x the -6.57% need). THE P18 implement.
- KILL selective-span: B-SPANREAD live text 0.38/0.72/4.29% (h3/h2/h1),
  mixed 0.22/0.12/0.26% (GREEN numbers) BUT B-SPANLIVE patternless
  (td 8->100k, rd 5-10k, full take envelope both cells; every crisp
  store-time rule falsified incl mixed) => no predictor => CLOSE.
- KILL span-delete: B-SPANFULL stub DIFFS both e09 bench cells (e05 IDENT).
- CLOSE duel (ANSWER-p17-finder-1, legs minimal). CLOSE QFAN (L9-vs-L5
  query delta -1.7% rep / -1.4% slot: fanout not the tax). CLOSE H1CENSUS
  red (h1win 75.8% text / 21.9% mixed, veto 0: h1 load-bearing).
  CLOSE skipback (dead-on-text, 835 iters mixed => unshippable-as-delete,
  already 1 branch), windows (win_st 0 text / 830 mixed, live 0/1),
  T4-mgmt (drains = lazy+walks+takes, queue ~empty), W9 (0 calls),
  YF-decline (0 bench-2). CLOSE S1a-reopen (ANSWER-p18-finder-1 A4,
  SVSKIP-law: query-time rules don't hoist to store predicates).
- Flood-delete NOT re-bedded at bytes level (P17 B-FLOODFULL IDENT stands);
  DIVERGE=0 query-bar replaced by take-bar per ANSWER-p18-finder-1.

## 1. beds (Air; bed==base IDENT 12/12 each; oracle 24/24 IDENT 1e627ce5)

- Fresh profile post-P17 (sample(1), ~8k samples): text-e09 parse-self
  32.2 / catchup 27.5 / slot_best 11.3 / memset 5.6 / layout 4.1 /
  i5_direct 4.0 / h3_split 6.5 / h3_probe 2.7 / acc_put 2.4 / extend 1.8.
  L9-L5 delta (+3.26ms): parse-self +1.38, catchup-vs-k2drain +1.25,
  memset +0.36 (TRIAGE-closed), direct +0.27. slot_best abs-equal both
  (0.76 vs 0.73ms): shared cost, not tax.
- B-L9DELTA (counters-only; per-call timers exceed block cost at O(n)
  call frequency, TRIAGE range rule): text-e09 flood_it=262135 (~n,
  302 calls) x3 legs ~55-60% parse-self ~15-19% enc; span_it=229509
  (0.875/pos); direct=64475; sb_it=0 (step1 537/537); win_st=0;
  lazy=31948 n2rep9=26589 slot_tot=64434 (== bed17 EXACT); h1win
  48807/64427 h1veto=0 h3decl=0 w9walk=0.
- B-SPANREAD (shadow tags ~2MB, u2_init-hook dead-code lesson: real init
  is inline in u37_parse): stores== DELTA volumes EXACT; live fractions
  above; flood-live text h1 14.14% (flood stores ARE read: consistent
  with div=360); INIT-live 19212 text (cold misses).
- B-SPANLIVE (sidecars + BSPAND detail, BSPAN==phase-1 EXACT, ninit=1):
  12367 text + 653 mixed live-span records; rt==writer-tier (24 cross);
  tdi/itm mirror take envelope; rd median ~500 (no locality).
- B-SPANFULL (nospan stub): DIFF/DIFF e09, IDENT/IDENT e05.
- B-TAKESHADOW (37 sites over P17 rig, 0 drift): bench-2 replicates P17
  EXACT (text div=0 q=64434; mixed divn1=1 live=miss sh=(1,4,1588));
  TSROW fat rows + TSHDR fnv identity; offline exact-duel classifier
  GREEN on smoke (mixed row -> K3, S1/S2/S4 pass).

## 2. takeshadow disposition (PENDING)

(TODO: findings-cmp 91/3/9 + div==360/18/36 cross-check + CLS rows/K/LIVE/
UNCLASS + margins + near-tie audit.)

## 3. implementation (PENDING GREEN)

Flood-delete, gated: keep i5_flood + default-ON delete gate with env
opt-out (LZMESH_P18_NOFLOOD=0 restores old behavior): 1-line call gate +
~10-line cached-getenv _on func + comment. i5_fup stays (gate uses it).
f3skip becomes write-only (left; ~0 stores on text). T4 drain/YF logic
untouched (drain provides gap1 values per ANSWER-2 resolution, verified
by FLOODFULL IDENT). Ceiling ~14.7%.

## 4. gates (PENDING)

FULL 0 NEW + holdout 0 NEW + fresh(2000-2003) 0 NEW + units green
(default+scalar) + smoke + SINGLE n70 FIRST slot; verdicts cmp.py only.

## 5. consumed / mailbox

- Consumed: ANSWER-p17-finder-1/2, HINT-P17-L9TAX/LAZYIDX, HINT-P16-FLOOD/
  SPAN/TRIAGE, LANE-P17-FINDER2, HINT-P18-FLOODTAKE/SPANREAD (memo lane),
  ANSWER-p18-finder-1 (take-bar ROUTE: consumed as bed spec + gate).
- Filed: QUESTION-p18-finder-1 (take-level characterization) -> answered
  (1 exchange; Q3 auto-trigger armed: TAKE-LIVE>0 => CLOSE permanently).
- Evidence: tmp/verify-p18-air/p18-finder/ (bed scripts, smoke, SHLOGs,
  classifier, TSVs). Rig scripts committed.

## 6. handoff

(TODO.)
