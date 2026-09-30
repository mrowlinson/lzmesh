# HINT-P18-FLOODTAKE (p18-memo: duel-aware flood characterization + SVSKIP-law)

BUILDS ON: HINT-P18-SPANREAD S0 (need -6.57%) + ANSWER-p17-finder-2
(flood=drain-echo, 14.7% ceiling, ROUTE-gated) + LANE-P17-FINDER2 S6
handoff ("take-level shadow or duel-aware characterization, NOT
re-bedding bytes-IDENT") + HINT-P17-LAZYIDX S1 (S1a selective-flood).
Refs enc.c @26dd545a (flood :12289-12351, cascade :11188-11319).
Wall: own source + own beds. No Air, no port/.

## S0. FLOOD STATE (numbers first, P17 verdicts stand, cite don't re-bed)

- B-FLOODFULL: bytes IDENT everywhere (FULL 91=91 0NEW, hold 3=3,
  fresh 9=9). SETTLED. Never re-bed.
- B-FLOODSHADOW: div=360 FULL + 18 hold + 36 fresh. All L9, both
  sites incl cur (s7: divcur=16 divn1=6, div1=div5=0). Full-delete
  KILLED (DIVERGE=0 gate fails per ANSWER-2 terms). Stand.
- Div SHAPE: same-len diff-dist (live=(1,3,18) sh=(1,3,1675)).
  Bench-text div=0 (our cell is shadow-clean); bench-mixed divn1=1
  duel-killed (bytes IDENT). FULL divs take-inert BY LUCK (bytes
  IDENT despite 360 decision-divs) — luck is not a gate.
- S1a selective-flood was closed to ROUTE full-delete (ANSWER-2
  verdict); full-delete is now dead => S1a conditionally REOPENS
  (S2 gate). NOT automatic: needs duel-aware characterization first.

## S1. B-FLOODTAKE (NEW bed, not a re-bed: decisions -> takes+duels)

Dual-table shadow (reuse shadow_patch.py rig; flood omitted in
shadow; bed==base IDENT gate: shadow must not perturb live path).
Per-DIVERGENCE record (not per query; 360-scale log is cheap):
site (cur :12916 / n1 :13021), live vs shadow (len,dist), DUEL
CONTEXT at that query (challenger lane r0/h, force/math arm,
win/lose UNDER LIVE occupant, cascade tier h1/h2/h3, T4 depth,
take emitted vs lazy-deferred + downstream duel outcomes).
CLASSIFY each div: DUEL-KILLED (challenger loses under BOTH
occupants: predict bulk, h-losses 26371 >> 360 prior) /
TAKE-INERT (same emitted take: len+dist+lit + downstream duels
identical) / TAKE-LIVE (take or duel outcome differs).
Run FULL + hold + fresh (counters + small div log, no timing).
Local OK + Air confirm. OWNER: finder (their rig, their width).
DELIVERABLE: 360-div table + class counts + cheapest predicate
covering 100% of non-TAKE-LIVE (e.g. n1-challenger-loses-anyway,
cost0-margin bound 4*(clen-n2len)+8<cost0 per ANSWER-1 math).

## S2. VERDICT GUIDE (routes S1a-reopen or closes flood forever)

- 100% DUEL-KILLED/TAKE-INERT with CHEAP provable predicate =>
  REOPEN S1a as predicate-gated selective-flood: delete flood
  stores satisfying predicate; byte-proof = predicate soundness
  bedded as B-FLOODPRED (per-pos predicate-vs-shadow-oracle
  agreement 100% over FULL + hold + fresh). Ceiling ~11-13
  (LAZYIDX S1) ~= 2x need. Ships alone.
- TAKE-LIVE >0 (any count, any cell) => CLOSE flood-elision
  PERMANENTLY (cite count + first 8 divs); wave = SPANREAD + stack.
- Mixed-shape (some cells clean incl bench-text div=0) => NO
  cell-conditional ship (encoder can't see corpus; per-class
  byte-proof owed and unaffordable this wave). File, don't chase.
- Predicate expensive or ~50/50 => NO SHIP (SVSKIP-law S3 kills it
  at design review; don't burn a slot finding out).

## S3. SVSKIP-LAW (binds EVERY P18 shape, both lanes)

S-SVSKIP: bytes IDENT everywhere (proof held) but n70 TOXIC:
textL9 36.50->30.08 MB/s = -17.6% SEPARATED-slower, mixedL9 -3.9%
(reverted b698b10d). Mechanism: per-pos data-dependent skip
branches (h2 leg ~50/50) mispredict-storm the flood loop, swamping
store-uop savings. LAW: no P18 shape puts a data-dependent branch
with taken-rate in (1%,99%) inside an index loop. Skips must be
>=99%-predictable (profiled, cite rate), block-hoisted (<=1 branch
per 64+ pos), or branchless-by-construction. Per-pos same-value
skip: BANNED (cite this). Applies to: S-T4INLINE (99.6% empty =>
predictable OK), selective-span/flood predicates (block-level or
taken-rate bedded), any future skip. Design-review gate, pre-slot.

## S4. NON-GOALS (cite, don't re-open)

Full-delete (div=360 KILLED); duel (ANSWER-1 CLOSED, legs minimal,
339 evals ~= 0.001ms); SVSKIP per-pos (b698b10d TOXIC); fuse
(-7.5/-11.7 HELD); k2 (triple-lock); memset/hb-cap (hb
takes-load-bearing, cap change = bytes change => dead); PGO
(build-only, doesn't move the default-tree cell; pack owns txtL0
-1.8 caveat). Extend-don't-duplicate: win256 + S-ESC/SPLITSKIP/
SBSTASH shipped (refs in SPANREAD consumed).

## CONSUMED

ANSWER-p17-finder-1/2 + LANE-P17-FINDER2 (S0/S6) + PARTIAL-p17-finder2
+ HINT-P17-LAZYIDX S1/S2 + HINT-P16-FLOOD S1a + enc.c first-hand
(flood :12289-12351, cascade :11188-11319, queries :12916/:13021).
Mailbox: ZERO open p18 Qs at poll 17:08Z. 0 Q filed (bets filed,
nothing blocked on Apple-behavior).
