# LANE-P19-MERGE (p19-merge; base 332615fa; UNION red+pack+memo; NO SHIP)

STYLE: caveman. Wall: black-box + own-source only. Only live p19
lane at slot time (red/pack/memo/memo2 all DONE, 0 active claims).

## 0. verdicts (numbers first)

- Target cell text enc L9: +4.9% SEPARATED (port 39.75 vs Apple
  41.69, cool back-to-back, load 1.18, 0 refusals). Was +5.0% P18.
  NO flip, NO close. 0.1pt move = pipe-floor noise (nothing shipped).
- Wave criterion (text-L9 flips/closes to OVERLAP + FULL 0 NEW, or
  >=2 closes): PRIMARY MISSED. FULL 0 NEW holds (91=91 row-level
  NEW=0 FIXED=0). Cell closes: 0. Mechanism closes banked: 10
  (red 8 + pack 2; sec1). Parent rules on the ">=2 closes" reading;
  project wins iff text-L9 flips/closes => NOT THIS WAVE.
- Merged tree: port/src == base EXACT (diff 0 lines). Union =
  red evidence + memo HINT + pack evidence-only; pack killed code
  (S-T0LAZY +106/-11, S-ESCLAZY +35/-25) explicitly HELD out.
- Identity A/B merged-vs-base n70: 0 SEP/24 OVER (uplifts all
  -0.1..+0.1%). Merge timing-clean. Smoke 9SEP/15OVER = n=2 noise.
- Repros: 9/9 EXACT local (merge 5: n70+smoke+2xfold+pgo; pack 4:
  n70-t0 0/24 + 3 smokes incl T0-vs-combo L9/L5/L1 -0.5/-0.7/-1.0 SEP-).
- Fold artifact banked: hot pair +10.2% SEP (load ~2.8, port 38.13
  depressed ~4%) vs cool pair +4.9% (load 1.18, port 39.75 ==
  README == pack == PGO-bbase 39.71). Same-binary trend
  38.13->39.03->39.71 as box cooled. Both pairs committed; README
  quotes cool. Lesson: never fold within ~15min of batteries/PGO
  build without a cool-down + load check.
- PGO re-measured (14SEP/10OVER): text-enc L1/L5/L9
  +11.9/+9.9/+19.9, dec L1/L5/L9 +47.8/+46.7/+46.3; caveats L0
  -1.3 SEP- (same P18) + dec-L0 +8.3 OVERLAP w/ suspect run
  (was +8.0 SEP). Bytes IDENT 12/12.

## 1. ship/hold per item

SHIP: nothing. No SEP win exists anywhere this wave.

| item | lane | verdict | numbers |
| B-DIRECTFULL (whole) | red | CLOSED | fresh bed DIFFs text+Mixed e09 @char2 (+732B) |
| dirnoh3/h2/h1 | red | CLOSED | all 3 DIFF e09 text+Mixed |
| spanlegh3/h2/h1 | red | CLOSED | all 3 DIFF e09 text+Mixed |
| SPANCOST loop surgery | red | CLOSED | stores ~100%, rare ~0, no residual >0.2% |
| S-DIRECTDEL | red | REVERTED | cut on stale-green, tree=base |
| S-T0LAZY | pack | KILLED (HOLD) | n70 0SEP/24OVER, L9 -0.1%, neutral+106 lines |
| S-ESCLAZY | pack | KILLED 2nd (HOLD, close recommended) | SEP-slower on spanhoist (p18 L5 -1.3) AND spanhoist+T0 (L9/L5/L1 -0.5/-0.7/-1.0) |
| B-PARSESELF A1 | memo2 | ROUTED (P20/parent) | 34.4% timer-split bed, ownerless |
| M3 micro ~0.1-0.3 | memo2 | BANK-ONLY | below noise+interaction bar |

Interaction matrix (brief-mandated, all first-hand Air):
T0 single n70 0/24; ESC-on-T0 direct smoke SEP- (marginal-neg);
combo-vs-base smoke 16/8 drift-inflated (impossible dec cells);
combo never n70'd (killed at selection); merged-vs-base n70 0/24.
Singles-neutral-yet-pair-slower pattern CONFIRMED again (P18 precedent
holds: ESC slower on 2 trees).

## 2. merge mechanics

- Worktree tmp/wt-p19-merge from 332615fa, branch lanes/p19-merge.
- Pairwise: merge lanes/p19-red (clean, evidence-only) + merge
  lanes/p19-memo (clean, HINT-P19-LASTCELL) + checkout pack
  tmp-only (tmp/verify-p19-air/p19-pack + tmp/p19-pack, 115 files).
  port/src/lzmesh_enc.c from pack DELIBERATELY excluded (HELD).
- Merged port/src vs 332615fa: 0 lines. enc.c md5 5585ce81 local ==
  Air == siblings. memo2 branch NOT merged (out of brief scope);
  ANSWER-p19-red-1 consumed (A1 route, sec1).

## 3. gates (Air, oracle-gated, merged tree first-hand)

- Oracle: 24/24 IDENT sha 1e627ce5 (init) + re-gate IDENT pre-slot.
- Builds: rc=0 w0, enc-rebuilt=1 x2 (merged + twin, fresh archive).
- Smoke merged-vs-twin: 12/12+smalls fail=0.
- FULL 91=91 (shards 0/0/17/13/24/11/17/9 EXACT P18) + hold 3=3 +
  fresh 9=9, row-level NEW=0 FIXED=0 (cmp-batt exit 0).
- Units 1076/0 x4 (base+new, default+scalar).
- PGO bytes IDENT 12/12.

## 4. timing (merge slot; cmp.py only; 0 refusals everywhere)

- Pre: 0 battery procs, bz idle/absent, load decaying 3.1->1.2,
  oracle re-gate IDENT, pin taskpolicy-t0l0, exits all 0.
- A/B smoke merged-vs-base: 9SEP/15OVER (n=2 noise, expected).
- A/B n70 merged-vs-base: 0 SEP/24 OVER (identity PROVEN).
- Fold hot: gated-port (load 2.64-2.67) + gated-apple (2.54-2.57):
  24 SEP, text-L9 +10.2% (THERMAL, sec0).
- Fold cool: gated-port2 + gated-apple2 (load 1.18): 24 SEP,
  text-L9 +4.9% (QUOTED).
- PGO --ab n70 (load 1.30): 14SEP/10OVER (sec0).
- Slot order serial: smoke, n70, fold-port, fold-apple, PGO build
  (rc=0) + byte-check, cool-down, pgoab, fold-port2, fold-apple2.

## 5. README v2 (folded)

- port/README.md ## Performance refreshed to cool-pair medians
  (24 cells) + PGO --ab (sec0 numbers). Honesty kept: asymmetry
  paragraph, NO-CLAIM where port-higher-by-construction, hot pair
  disclosed w/ cause, text-dec-L0 PGO downgraded to NO-CLAIM
  (OVERLAP+suspect), zeros-quantum note. Touched: README + evidence
  only (no bench tooling changes needed).

## 6. consumed / mailbox

- Consumed: LANE-P19-RED + LANE-P19-PACK (first-hand) +
  HINT-P19-LASTCELL + ANSWER-p19-red-1 (memo2) + PARTIAL-p19-red/
  pack/memo2 + P18 parent/finder/merge/pack LANEs + P18/P17 hints.
- Filed: 0 questions (all verdicts data-closed). Mailbox: red Q1
  answered (memo2, 1Q/1A diff 0); 0 open p19 Qs at close.
- Evidence: tmp/verify-p19-air/p19-merge/ (591 files: rig/stage,
  builds, smokes, units, FULL/HF logs + findings, slot+fold logs,
  6 TSV campaigns + 5 cmp-txt, oracle pin/gate/regate).
- Claim filed 22:56Z, SLOT-ACTIVE 23:30Z, SLOT-DONE 23:50Z,
  removed at close. Air /tmp/p19merge + /tmp/p19merge-ev.tar.gz
  REMOVED at close; Air checkout @ed9443a8 verified clean
  (untouched throughout). No push. Main checkout: claim/partial only.

## 7. handoff (parent)

- REDBRANCH parse-side CLOSED (red). Pack split/emit tapped ~0
  (pack). Only live vein: A1 B-PARSESELF (34.4% timer-split,
  ownerless) + memo bets (B lazy-index wave / C block-split ride).
  P20 needs parse-self whale >=3% or project banks NO-CLAIM again.
- Rail note: box thermally sensitive post-battery (~4% port
  depression at load ~2.8); future folds must cool-down first
  (this wave's hot pair is the datum).
