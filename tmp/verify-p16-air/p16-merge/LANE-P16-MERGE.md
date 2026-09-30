# LANE-P16-MERGE (p16-merge; base ad7feace; FINAL cqm+T2r; DONE)

STYLE: caveman. wall: black-box + own-source only. Prior merge
agent died on infra AFTER timing PHASE1-3 on Air; all rail
evidence survived in /tmp/p16merge (pulled to rail/, 13/13
verdicts reproduced EXACT locally). This agent: decoded rail,
built FINAL tree (cqm + pack T2r), full first-hand gates + A/B
+ fold on Air.

## 0. verdicts (numbers first)

- SHIP cqm+T2r (dde72177 = close-A + pack T1+T2b + QNULL + MEMO):
  n=70 vs base 6SEP/18OVER 0 slower (20/20 gates PASS, 0
  refusals, load1 1.66-1.72): txt enc L1+14.3 L5+12.1 L9+9.5,
  mx enc L1+13.6 L5+12.0 L9+10.8. Gates first-hand Air
  (oracle 24/24 IDENT 1e627ce5): FULL 91=91 NEW=0, hold 3=3,
  fresh 9=9, units 1076/0 x4, smoke 12/12 + smalls fail=0,
  builds 0 warnings (default; PGO 1 benign profile-note).
- HOLD FUSE (txtL9 -7.5 mxL9 -11.7, rail cmp-ff 3SEP): HELD,
  never re-bed (store-micro ledger vindicated).
- HOLD finder-union-as-shipped (txtL9 -2.1 union, rail cmp-n70):
  FUSE contamination; superseded by cqm+T2r.
- HOLD pack T1-only (0f1c4760): superseded by T2r inside FINAL
  (T2b +0.3-0.5pp same-dir 6/6, pack SLOT2).
- HOLD nothing else: close-A (PGO 6SEP SHIP, default neutral),
  QNULL (txtL9+5.2/mxL9+5.7), MEMO (5SEP incl txtL9+1.8),
  T1+T2b all SHIP inside Final.
- WAVE CRITERION: MISSED primary. Text-L9 gap +22.8% -> +14.4%
  SEPARATED (port 36.16 vs Apple 41.37, bands disjoint):
  NOT flipped, NOT overlap. FULL 0 NEW held. Secondaries HIT:
  NO-CLAIM margins widened (txtL1 +49.6->+68.0, txtL5
  +34.8->+48.4, mxL9 +42.1->+53.5, all SEP) + PGO caveats
  5->1 (fold 15SEP = 14 faster + txtL0 -1.3 only; was 5 slower).
- Interaction: Final txtL9 +9.5 vs leg-sum Q5.2+M1.8+T1+T2b~2.3
  ~= +9.3: additive, no negative interaction. mxL9 +10.8
  super-additive (Q5.7+M~0+T1+T2b 4.8 = 10.5, +0.3).

## 1. rail decode (prior agent, Air-timed, pulled + EXACT)

- cmp-n70 base-vs-union 6SEP (txtL9 -2.1); cmp-cp base-vs-cp
  7SEP; cmp-p1 base-vs-T1 6SEP (txtL9+2.0 CLEAN).
- cmp-ca T1-vs-cp (close-A default leg): 24OVER neutral.
- cmp-capgo PGO leg: 6SEP +9.8..+22.4 SHIP (close-A).
- cmp-fd cp-vs-union (finder leg): 5SEP (txtL9 -4.1).
- cmp-ff F-only: txtL9 -7.5 mxL9 -11.7 (3SEP) HELD.
- cmp-qq Q-only: 2SEP txtL9+5.2 mxL9+5.7 SHIP.
- cmp-cm M-only-on-cp: 3SEP (L1/L5; L9 OVERLAP).
- cmp-memo M-leg (fq-vs-new): 5SEP incl txtL9+1.8 SHIP.
- cmp-pgo basePGO-vs-newPGO: 6SEP +21..+40 enc.
- cmp-port-vs-apple (union tree, order apple,port): 24SEP.
- Local repro: 13/13 EXACT (12 A/B + PVA swapped-order).

## 2. final tree construction (local, lanes/p16-merge)

- 29bc74d1: union minus FUSE. Byte-ident Air port-cqm
  (md5 6b57df5d): diff = pure FUSE removal (+14 stock
  restorations / -69 FUSE; every removed line FUSE-marked,
  every added line stock load_n/h1/h2).
- dde72177: + T2b delta (diff 0f1c4760..092fe5af, applies
  clean, 3 hunks: T2a-KILLED comment + lastL-direct x2).
  T2b regions byte-ident pack 092fe5af (diff T2r-vs-Final
  hunks ONLY at close-A 3 sites + QNULL + MEMO regions).
  md5 e8d04533. Syntax-clean -Wextra. No bench locally.

## 3. gates (Air, first-hand, oracle 24/24 sha 1e627ce5)

- FULL: base 0/0/17/13/24/11/17/9 = 91 = p14/p15 EXACT;
  new IDENT per-shard; cmp-batt row-level NEW=0 FIXED=0.
- Holdout 3=3, fresh(2000-2003) 9=9, TOTAL 0/0.
- Units 1076/0 x4 (base/cqm2 x dflt/scalar, rc=0).
- Smoke 12/12 IDENT + RT-OK + 99 smalls fail=0.
- PGO 12/12 byte-ident default (e00/e01/e05/e09 x 3 corpora).
- Local repro: cmp-batt TOTAL EXACT, oracle-air.phase4 IDENT
  pinned, cmp.py n70/PVA/PGO EXACT (16/16 with rail).

## 4. timing (Air slot, cmp.py only, serial-held)

- Smoke: exit 0, gate PASS, load1 1.78. Fail-fast green.
- n=70 (RUNS=10 REPS=7 AB-interleaved, pin taskpolicy-t0l0):
  exit 0, 20/20 PASS 0 refusals, load1 1.66-1.72, n=70/70
  (zeros-dec-L0 68/68). Verdict 6SEP/18OVER 0 slower (sec0).
- Fold back-to-back: port 10/10, apple 10/10, pgoab 20/20
  gates PASS, 0 refusals. Port-vs-Apple 24SEP (txtL9 gap
  +14.4 SEP); PGO 15SEP/9OVER (14 faster + txtL0 -1.3).
- Slot-done: PARTIAL-p16-merge DONE (this dir). Siblings all
  done before (finder SLOT1, pack SLOT2, close/memo no-slot).

## 5. fold (port/README.md ## Performance, tree dde72177)

- 24 cells refreshed to gated2 medians (port + Apple
  back-to-back n=70) + PGO --ab n=70. Honesty kept:
  asymmetry note, NO-CLAIM where port-higher-by-construction,
  traceability to cmp2-*.txt + gated2 TSVs. Touched: README
  + evidence ONLY (no bench-tooling change needed).

## 6. consumed / mailbox

- Consumed: LANE-P16-FINDER (union kill, F/Q/M attribution) +
  LANE-P16-PACK (T1+T2r ship, handoff: cqm PACK part =
  092fe5af) + LANE-P16-CLOSE (close-A gates, PGO mechanism) +
  HINT-P16-SPAN (wave math, FUSE store-micro close) +
  HINT-P16-MEMO2 (M2 merge order, M5 spread) + rail PARTIAL
  PHASE1-3 numbers (via HINT/lanes; no PARTIAL file survived
  locally — reconstructed from Air evidence first-hand).
- Filed: 0 Q (nothing blocked). Memo HINT-P16-SPAN S1/S2
  (B-SPANREAD/B-H1CENSUS) = p17 beds, not this lane.

## 7. provenance / Air protocol

- Base ad7feace via prior-rail /tmp/p16merge/port (md5
  117bd69a = local ad7feace); Final via git-archive dde72177
  (608MB tgz) -> port-cqm2 (port-subdir root, md5 e8d04533).
- Air checkout ed9443a8 verified clean BEFORE + AFTER,
  never switched. bz idle at slots (0.0%).
- Air residue: /tmp/p16merge + /tmp/p16m-*.tgz + /tmp/p16m-cqm2.tgz
  ALL REMOVED at close (verify clean).
- Branch lanes/p16-merge, local-only, never pushed. Evidence:
  this dir (LANE + PARTIAL + cmp2/batt2/slot2/fold2/smoke2/
  unit2/build2 logs + ab2/gated2/ev2 + rail/ + scripts).
