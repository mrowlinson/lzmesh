# LANE-P15-MERGE (Wed Sep 30 2026) — STYLE caveman

## Verdicts (numbers first)

- MERGE = 4 conflict-free git merges onto 2bcd907d (pack,
  parse, close, memo) + 0 HOLD commits (nothing falsified,
  nothing NOISE-without-value). Non-tmp delta vs base: 1 file
  (lzmesh_enc.c +155/-40 = pack +41/-40 + parse +114).
  Merged port/ == base + pack-hunks + parse-hunks byte-EXACT
  (114 + 81 diff bodies both directions EQUAL).
- SHIP pack+parse union (P0 + P1/P2a/P2b/P5): merged-tree
  first-hand (Air, oracle-gated): FULL 57904 base=91/new=91
  NEW=0 FIXED=0 (shards 0/0/17/13/24/11/17/9 = p14 exactly).
  Holdout 3008 3=3 NEW=0. Fresh 2000-2003 3008 9=9 NEW=0.
  Units 1076/0 x4 (base+new, default+scalar). Smoke 12/12 +
  99 small 0 diff.
- COMBINED A/B merged vs base n=70 (Air slot 00:34-00:35,
  0 refusals, load1 1.55-1.60): 6 SEP (all faster) / 18
  OVERLAP / 0 slower. text-enc L1 +55.8/L5 +68.3/L9 +76.4,
  mixed-enc L1 +50.4/L5 +65.1/L9 +78.2. Interaction vs
  parse-alone (+43.2/+47.4/+63.4, +40.9/+58.0/+74.9):
  +12.6/+20.9/+13.0 and +9.5/+7.1/+3.3 pts — pack stacks
  super-additively on all 6 enc cells (disjoint phases;
  hypothesis: P0 drops it-loop malloc+cache pressure, pack's
  memory-bound wins amplify). Parse's 3 text-dec SEPs
  (+1.8-2.4, observed-not-claimed) relax to OVERLAP here
  (+0.0/-0.3/-0.1) — pack's emit changes absorb the layout
  artifact. Observed, unclaimed both sides.
- HOLD: nothing. Close 6 KILL + 3 PARK + 2 ROUTE transfer
  as-is (0 port/ bytes, verdicts stand, no re-bed owed).
  Memo proof + HINTs + ANSWER MERGED docs-only.
- README (folded, no separate lane): port/README.md ##
  Performance = merged-tree CURRENT on Air (port single n=70
  + Apple back-to-back n=70 + PGO --ab n=70). 24/24 SEP.
  Apple-lead set 4->1 cell: text L9 +22.8% (whale +117.3%
  -> +22.8%). Text L1/L5 (+49.6/+34.8% SEP) + mixed L9
  (+42.1% SEP) FLIP to port-higher -> NO-CLAIM bucket per
  discipline. PGO text: enc L9 +8.2%, dec +47.7/+46.7/+46.9%;
  caveats grow 2->5 cells SEP slower: text enc L0/L1/L5
  -1.6/-4.0/-7.6%, mixed enc L1/L5 -6.4/-10.9% (all disclosed;
  PGO profile reshaped by P0).
- TSV CMP REPROS 5/5 byte-EXACT whole-file (incl headers):
  merge A/B, port-vs-apple, pgo, pack n70, parse n70 (local
  cmp.py, diff-clean). cmp-batt repros TOTAL 0/0 (merge ev
  + pack ev; parse ev uncommitted, findings-level repro N/A
  — its base shards match p14 exactly per its lane log).
- WAVE VERDICT vs criterion (>=1 SEP win + FULL 0 NEW, or
  >=2 closes): PASS leg 1 (6 SEP + NEW=0). Leg 2 also true
  (2 ships + 6 kills + 3 parks + 2 routes = 13 closes).

## Merges (pairwise, conflict-free)

- a0104239 merge pack <- 56e29d13 merge parse <-
  54fb753c merge close <- f25ba082 merge memo, all --no-ff.
  0 conflicts (pack ~L8900/15200/16700/17100 vs P0 ~L17200+,
  disjoint; close evidence-only, memo docs-only).
- Combo re-verify: pack-only + parse-only gated by sibling
  lanes (their FULL/hold/fresh/unit first-hand; pack cmp-batt
  re-verified here arithmetically: 91=91 0/0, base shards =
  p14 exactly). pack+parse tree = FULL/hold/fresh/unit/A/B
  first-hand HERE. +close/+memo = same bytes (0 port/ diff).
- No HOLD commit: union keeps SEPARATED wins on all 6 enc
  cells with 0 slower; no falsified/NOISE/unresolvable item.

## Ship / hold per item

| item | src | verdict | proof |
|---|---|---|---|
| P0 fixpoint no-op skip | parse 8d4a10c1 | SHIP | NEW=0 all batts, 6 enc SEP in merge |
| P1 lastL fusion + P2a/b + P5 word-RMW | pack 98de068f+69e7d9cb | SHIP | NEW=0, +3-21pts stacked in merge, gap cell SEP |
| E1/W7/W10/TC/W9/flood-span | close f7ace62d | KILLED | 0 ceilings, transfer as-is |
| E3/qlink/S2-chain+row/cap/ALIGN | close beds | PARKED | <bar or proof-bar, sketches filed |
| F1/P0-route + S2 sketches | close routes | ROUTED | P0 shipped here; sketches next wave |
| P0 proof + TRIAGE/FIXPT + ANSWER | memo ed3f9344 | MERGED | docs-only, consumed+convergent |

## Timing (Air slot, merged tree, cmp.py verdicts only)

- PARTIAL PENDING->ARMED->ACTIVE 00:34->DONE 00:35. 0 gate
  refusals all 5 campaigns (smoke 2/2 + A/B 20/20 + port
  10/10 + apple 10/10 + pgoab 20/20). bzfilelist absent at
  open/slot/close, 0 batt/build procs, pin taskpolicy-t0l0
  everywhere, no sibling scratch.
- A/B n70: 6 SEP faster (sec0), 0 slower, 18 OVERLAP. No
  suspect-run flags. Super-additive stacking measured.
- Port-vs-Apple n70: 24/24 SEP. 3 flips disclosed;
  NO-CLAIM bucket grows by 3 (honesty discipline kept).
  One zeros-dec n=70/66 (timer-floor artifact, p14 class).
- PGO --ab n70: 14 SEP (9 faster + 5 slower) / 10 OVERLAP.
  All 5 slower disclosed as caveats. One mixed-enc L0
  suspect-base:run5 (OVERLAP, unquoted).

## Air protocol

- Oracle gate: fresh clang build, oraclegate 24/24 pinned
  IDENT sha 1e627ce5 (== P11-P15 pins) + x-venue byte-IDENT
  (cmp clean). Batteries valid.
- Base 2bcd907d (tgz md5 c76d616a) + merge f25ba082 (tgz
  md5 011c527c) via git-archive tarballs into /tmp/p15merge/
  {port,port-new}. Builds 0 warnings. Air checkout
  ed9443a8 verified clean BEFORE and AFTER, never switched.
- Races avoided by sequence: batteries -> hold/fresh ->
  cmp-batt -> smoke -> units (clean-rebuild scalar AFTER
  batteries, port_cli+bench rebuilt default after) ->
  pre-slot ident/schema/PGO-build -> load decay -> timing
  slot. Nothing benched locally. Local runs were cmp.py/
  cmp-batt.py arithmetic on pulled TSVs/ev only (zero timing
  quoted) + oracle-local pin + correctness pre-gate
  (12/12 IDENT + 12/12 roundtrip, no timing).
- Bugs caught: (1) own ident.sh oracle-dec used selector 0
  (12/12 ODEC-FAIL); fixed to level selector + len+1024
  per battery.py, re-ran -> 12/12 OK. (2) own ssh chain
  broke on grep-zero-count under set -e; retran oracle
  build separately. Neither touched the tree.
- /tmp/p15merge + tarballs + /tmp/p15m-ev.tgz removed at
  end. No Air residue.

## Provenance

- Base 2bcd907d; merge = lanes/p15-merge @ f25ba082 +
  this ev + README refresh (this commit).
- This dir: ab-smoke/ + ab-n70/ (GATE + bbase/bnew TSVs) +
  cmp-n70.txt, gated-port/ + gated-apple/ + gated-pgoab/ +
  cmp-port-vs-apple.txt + cmp-pgo.txt, ev/ (20 shards
  summary+findings + stdout logs; vectors excluded, repro
  via --seed-offset), smoke.log, unit-*.log x4,
  build-*.log x2, ident.log, pgo-build.log, schema smoke,
  oracle-air/local.pinned + oracle-air.new, oraclegate.py/
  .log, cmp-batt.py, batt.sh, jobs-*.txt, smoke.sh,
  unit-merge.sh, slot.sh, fold.sh, ident.sh,
  PROVENANCE.txt, p15-merge.diff.
