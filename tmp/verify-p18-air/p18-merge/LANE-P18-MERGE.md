# LANE-P18-MERGE (p18-merge; base 26dd545a; SHIP S-SPANHOIST, HOLD S-ESCLAZY)

STYLE: caveman. Successor agent (prior merge agent died on infra;
finder agent dead too — its slot1 TSVs committed, repro EXACT).
Union reviewed + completed first-hand, all-Air, oracle-gated.

## 0. verdicts (numbers first)

- SHIP S-SPANHOIST (finder 44f335c9 port): slot1 n70 text-enc-L9
  +1.3% SEPARATED faster (39.21->39.74), 23 OVERLAP, 0 slower;
  FULL 91=91 hold 3=3 fresh 9=9 NEW=0 FIXED=0; units 1076/0 x2;
  smoke 12/12 stock+lega1; oracle 24/24 IDENT 1e627ce5.
  Ship tree byte-IDENTICAL to finder HEAD 81f4a4c3 (md5
  5585ce81) => finder Air gates transfer without re-run.
- HOLD S-ESCLAZY (pack 37cdff35): standalone slot2 n70 0 SEP /
  24 OVERLAP (text-enc medians -0.0/-1.0/-1.0/-0.5%, all
  OVERLAP); combined slot3 text-enc-L5 -1.3% SEPARATED SLOWER
  (interaction: -0.3 span + -1.0 esclazy, additive cross).
  Neutral-alone + SEP-slower interaction + 0 SEP wins =
  HOLD. Structural value (2 mallocs + O(ntok) pass deleted)
  does not outweigh measured regression.
- Interaction (slot3 combined): text-L9 +1.1% SEP (vs +1.3
  span-alone, -0.5 esclazy-alone); text-L5 -1.3% SEP slower.
  2 SEP / 22 OVERLAP. Esclazy adds ~0 to L9, costs L5.
- Wave criterion: MISSED (primary). text-L9 gap +7.0 -> +5.0%
  SEPARATED (~29% closure, banked). FULL 0 NEW held.
  Closes banked: flood-delete CLOSED (take-bar RED first-hand:
  rows=414 LIVE=266 UNCLASS=12 K3=130 K5=6 div 360/18/36,
  ev-take SHLOGs committed), selective-span CLOSED
  (patternless), span-delete CLOSED (bytes), duel CLOSED.
- README folded to shipped tree (fold campaigns exit 0, 0
  gate refusals): port single-bin n70 + Apple oracle-bench
  back-to-back + PGO --ab n70 (15 SEP/9 OVER; text-enc
  L1/L5/L9 +11.9/+9.9/+20.3, caveat L0 -1.3% SEP).

## 1. merge mechanics

- Union 2ae5a87e: finder port diff (44f335c9) applied --3way
  onto pack S-ESCLAZY tree (0d71236b): CLEAN, conflict-free
  (i5-span vs h3-split regions disjoint).
- Combined gates first-hand (Air, oracle 24/24 IDENT both
  rigs): builds 4/4 rc=0 0-warn; smokes fail=0 both rigs;
  FULL NEW=0 FIXED=0 (shards 0/0/17/13/24/11/17/9 both
  sides); hold 3=3 fresh 9=9 NEW=0 FIXED=0; units 1076/0 x4.
- Ship revert 7ce64305: esclazy hunk reverse-applied clean;
  `cmp` vs 81f4a4c3:port/src/lzmesh_enc.c IDENTICAL.
- Slots serial, rail idle, bz quiet: slot2 (pack standalone)
  then slot3 (combined) then fold (port/apple/pgoab
  back-to-back). All gates PASS (load1 1.28-1.78), exit 0.

## 2. evidence map (this branch)

- tmp/verify-p18-air/p18-merge/: rig (batt/slot/smoke/unit/
  fold.sh, jobs, oraclegate, cmp-batt) + ev/ + ev-hf/ +
  ab-smoke/ + ab-n70/ + cmp-n70/smoke-merge.txt + gated-port/
  + gated-apple/ + gated-pgoab/ + cmp-port-vs-apple.txt +
  cmp-pgo.txt + build-*.log + pgo-build.log + smoke.log +
  unit-*.log + oracle-air.* + ev-take/ + take-classify.txt.
- tmp/verify-p18-air/p18-pack/slot2/: pack standalone slot
  (ab-smoke/ab-n70 + cmp + build + smoke logs).
- Repros: 8/8 EXACT local (finder n70+smoke, slot2 n70+smoke,
  slot3 n70+smoke, port-vs-apple, pgo).
- Sibling evidence reused, not redone: finder beds + slot1
  TSVs (lanes/p18-finder), pack beds + gates
  (lanes/p18-pack), memo SPANREAD/FLOODTAKE/REDBRANCH
  (lanes/p18-memo, research-only).
- P19 routes (not this wave): B-DIRECTFULL headline
  (3.5-4.0%, REDBRANCH S1) + B-SPANLEG (S2) + toks0-lazy
  (~0.7, unowned) + split2 (PARKed 2-3%).

## 3. provenance

- Base 26dd545a; branch lanes/p18-merge; ship 7ce64305.
- Air scratch removed at close: /tmp/p18merge /tmp/p18pack
  /tmp/p18*.tgz (pack rig scrubbed for dead pack agent;
  evidence preserved on this branch).
- No push. Local-only commits.
