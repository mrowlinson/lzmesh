# PARTIAL-p16-merge (MERGE rail ACTIVE; final cqm+T2r; base ad7feace)

STYLE: caveman. 2026-09-30 ~10:00Z. Prior rail (PHASE1-3) DONE by
dead agent, evidence on Air /tmp/p16merge (pulled to rail/).
This agent continues: PHASE4 = FINAL tree gates + A/B + fold.

## rail state (prior, Air-timed, pulled rail/*.txt first-hand)
- base vs union: 6SEP (txtL9 -2.1, FUSE damage).
- base vs cp (close-A+packT1): 7SEP. base vs p1 (packT1): 6SEP.
- close-A leg: default 24OVER (neutral); PGO 6SEP +9.8..+22.4 SHIP.
- cp vs ff (F-only): txtL9 -7.5 mxL9 -11.7 HELD (FUSE killed).
- cp vs qq (Q-only): 2SEP txtL9+5.2 mxL9+5.7 SHIP.
- cp vs cm (M-only): 3SEP (L1/L5, L9 OVERLAP). fq vs new (M leg):
  5SEP incl txtL9+1.8 SHIP.
- base-PGO vs new-PGO: 6SEP +21..+40% enc.
- cqm (Air port-cqm 6b57df5d = union minus FUSE): smoke 12/12
  PASS; gates + A/B PENDING (this phase).

## final tree (local lanes/p16-merge)
- 29bc74d1 drop FUSE: byte-ident Air port-cqm (md5 6b57df5d).
- dde72177 pack T2r (T2b lastL-direct): applies clean, T2b regions
  byte-ident pack 092fe5af, md5 e8d04533. FINAL = close-A +
  pack(T1+T2r) + QNULL + MEMO. FUSE HELD. Syntax-clean -Wextra.

## slot claim
- MERGE-PHASE4 ACTIVE. Siblings done (finder SLOT1-DONE, pack
  SLOT2-DONE, close/memo no-timing). Air quiet at claim (load
  ~1.35, bz 0.0%). Serial discipline: no other slot active.
- Pending: oracle-gate + build + smoke + FULL/hold/fresh/unit +
  A/B n=70 cqm2-vs-base + fold (port/apple/PGO) on Air.
