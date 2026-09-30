# LANE-P14-STRUCT (p14-struct; base 12c845b0; S1 SHIP)

STYLE: caveman. wall: black-box + own-source only.

## 0. verdicts (numbers first)

- SHIP S1 (P11-B want/emit single-build fusion): n=70 6 SEP all
  faster (text-L1 +69.4/L5 +80.6/L9 +90.3, mixed-L1 +63.8/L5 +77.1/
  L9 +89.0), 0 slower, 18 OVERLAP (L0/dec/zeros untouched).
- Bed ceiling: want-build = 43-49% of build time (twant/temit tx/mx:
  e01 44/43%, e05 46/45%, e09 49/49%); build = 94-98% of encode =>
  S1 ceiling +41-48% on kept-u37 cells. Bar was >=10%: CLEAR.
- KILL STRUCT-2 (F1 fixpoint re-parse skip): takes IDENT 36/36 on bench
  but load-bearing by design (s18/stale-cuts); no skip predicate.
  QUESTION-p14-struct-1 filed for memo (p15).
- PARK S2 (want-chain census): chain wants absent from profile top-25;
  build >=94% => chain <=6% << 10% GREEN bar. Data, no bed.
- Micro remainder declined out-of-scope: W10 hist, W13 replay(dec),
  W14-catchup remainder, W20 remainder (see sec1).
- Gates: FULL 91=91 NEW=0 FIXED=0 (per-shard = p13 base), holdout
  3=3 NEW=0, fresh 9=9 NEW=0, units 1076 PASS/0 fail x2 (default+
  scalar), smoke 12/12 + 99 small 0 diff, capdiff 1602 cases 0 diff.
- Timing: slot3 n=70 (above), 20/20 gate PASS, 0 refusals, pin
  taskpolicy-t0l0 both sides, load 1.22-1.26. cmp.py only.

## 1. backlog remainder triage (vs lane-4 @12c845b0)

- SHIPPED (skip): W1 (P5 pred-hoist), W2+W19 (P5 PGO+train),
  W3 (P5 word-load + P11-C2 u64), W4 (P6 u35acc), W5 (P6 mcopy8),
  W6 (P6 symphoist), W8 (P12 skip-solve, P13 census 0 solves),
  W9 (P11-C2 s2-hoist + P13 S2), W11 (P13 rank msort),
  W12-shape (P10 x8 sym rounds, dec-side), W16 (CLOSED ~0).
- HELD (skip): W7 owned (P8 HOLD, P9 corpus-NOISE + ownedheavy-SEP;
  bench profile: owned absent from top-25 => memoize ceiling ~0 here).
- KILLED (skip): W14-fusion (P13 V1 -10.6%/V2 -3.5% SEP slower),
  W20-full (P12 D5a -17.7% SEP; D5c-hoist SHIPPED).
- OPEN-micro (declined, out-of-scope): W10 hist-4bank, W13 replay,
  W14 loop-micro remainder, W20 memo remainder.
- OPEN-structural: NONE in backlog => fresh profile drove S1 (below).

## 2. fresh profile (Air, base, prof_harness + sample 18s/cell, ~13.5k samples)

- enc-e01 tx/mx: parse-self 42/42%, s2 14/19%, split 14/6%, probe 6/4%.
- enc-e05 tx/mx: parse-self 29/24%, k2_drain 20/20%, slot_best 20/27%,
  split 9/6%.
- enc-e09 tx/mx: parse-self 40/38%, i5_catchup 28/29%, slot_best 9/11%,
  memset 5/3%.
- u37_build = 94/94/97/97/99/98% of encode (all cells). Single biggest
  hotspot: the duplicated build itself (2x front+measure per encode).
- Raw: prof/*.sample + prof/parsed.txt + run_prof.sh.

## 3. beds (Air; rig: bed_patch*.py, capdiff.py, smoke.sh)

- B1 census (9 cells): kept-u37 = 2 builds (1 want + 1 emit), 4 parses
  (2 pass-1 + 2 F1 re-parse), 4 owned, h3multi every build; zeros = 0
  builds. twant/(twant+temit) = 43-49% => S1 ceiling +41-48%.
- B2 take-delta: fixpoint takes IDENT 36/36 bench => STRUCT-2 KILLED
  (no predicate; load-bearing elsewhere by design).
- B3 differential base-vs-fused: 1602 cases (6 shapes x 18 sizes x 3
  levels x caps {huge,need-1,need,need+1}) 0 diffs (rc+len+bytes).
  Slow-path rate 148/197 on adversarial tiny/decline set, 0 on gap
  cells (disclosed: declines pay +1 build, sub-ms inputs only).
- Smoke: 12/12 corpus cells byte-ident + roundtrip; 99 small cases 0 diff.
- Captured: bed-all.log (B1+B2+B3 re-run, deterministic repro).

## 4. implementation (commit 507b2e18; +78/-30, 1 file)

- TRY arms replace u37_want in p11_arm (L5 + L1/L9 positions);
  p14_u37_try runs ONE build(dst) (= emit-build verbatim); w!=0 =>
  d1-check (L1/L9) => bytes. Slow (build fail): want re-check =>
  exact original flow (u36/u36m via u37_emit; L5 u35-tail in arm
  order; RAW via exact-motion p14_raw_emit).
- No stash, no resume, no new memory plumbing (differs from memo S1
  stash design; saves whole want-build incl tail-measure, not front
  only). O(1) branches/encode, branch-neutral class.

## 5. gates (Air, oracle-gated 24/24 IDENT sha 1e627ce5, x-venue byte-ident)

- FULL (jobs-full 16 shards): base 91 (0/0/17/13/24/11/17/9, = p13
  base exactly), new 91 same shards; cmp-batt NEW=0 FIXED=0.
- Holdout (seeds 1000x4): 3=3 NEW=0. Fresh (seeds 2000x4): 9=9 NEW=0.
- Unit: 1076 PASS-lines/0 fail default (rc=0) + 1076/0 scalar (rc=0);
  port_cli rebuilt default after scalar, RT-OK.
- Logs: batt-full.log, batt-hf.log, unit-new-*.log.

## 6. timing (Air slot3 21:10-21:15 after s3huff slot-done; cmp.py only)

- Smoke (1x1 A/B): rc=0, 2/2 gate PASS, exit=0 rows=24 both sides.
- n=70 (RUNS=10 REPS=7): 20/20 gate PASS, 0 refusals, exit=0 x20,
  load 1.22-1.26, pin taskpolicy-t0l0 both sides. 6 SEP faster /
  0 slower / 18 OVERLAP (sec0). No suspect-run flags.
- Local cmp.py repro over pulled TSVs: EXACT (modulo 2 header lines).
- Files: ab-smoke.log, ab-n70.log, cmp-n70.txt, gated-n70/, smoke/.

## 7. consumed / mailbox

- Consumed: HINT-P14-STRUCT S1 (+35-45% derived, convergent w/ B1
  +41-48% bedded; design differs, noted sec4) + S2 GREEN-bar (used
  to PARK S2) + ANSWER-p13-spanfuse-1/ANSWER-p14-f2sites-1 (store-side
  CLOSED, V3a/V3b dead — kept lane off store-side).
- Filed: QUESTION-p14-struct-1 (F1 no-op predicate -> p15).
- Answer polls (open/mid/slot/final): 2 consumed at open (above); own
  Q still open at close (routes to p15).
- Claim filed/removed. No push. Air checkout clean before+after (base
  via git-archive md5 f97cbb36; new d3d1e987; Air repo @ed9443a8
  untouched); /tmp/p14struct removed at close.

## 8. provenance

- Base 12c845b0; branch lanes/p14-struct; code commit 507b2e18
  (+78/-30) + evidence commit (this dir).
- Air: /tmp/p14struct/{port,port-new,port-bed,port-bed2,port-bed3,
  oracle_probe,prof_harness,prof_bed,prof_bed2,cap_*}.
- This dir: LANE + batt.sh/jobs-*/cmp-batt.py + oraclegate.py +
  oracle-*.pinned + smoke.sh + cap_harness.c/capdiff.py + bed_patch*.py
  + run_prof.sh + prof/ + batt logs + gated-*/cmp-* (timing).
