# LANE-P18-PARENT (parent landing report, Wed Sep 30 2026)

## Wave verdict: PROGRESS (partial), landed — primary MISSED

P18 lands S-SPANHOIST only (finder span-hoist port):
text-L9 gap +7.0% -> +5.0% still SEPARATED (~29%
closed). lane-4: 26dd545a -> 02017fd2 (FF) + this
report. Verify branch lanes/p18-verify @ 501330c3:
PASS 5/5, SHIP stands.

## Ship/hold (parent decisions, autonomous; merge proposal adopted whole)

- SHIP S-SPANHOIST (finder 44f335c9 port, 7ce64305):
  slot1 n70 text-enc-L9 +1.3% SEPARATED faster
  (39.21->39.74), 23 OVERLAP, 0 slower. FULL 91=91
  hold 3=3 fresh 9=9 NEW=0; units 1076/0; smoke
  12/12. Ship tree byte-IDENTICAL to finder HEAD
  81f4a4c3 (md5 5585ce81): finder Air gates transfer.
- HOLD S-ESCLAZY (pack 37cdff35) with cause: neutral
  standalone (slot2 n70 0 SEP / 24 OVERLAP) + SEP-slower
  interaction in combined tree (slot3 text-enc-L5 -1.3%
  SEPARATED slower; additive -0.3 span + -1.0 esclazy
  cross). Structural value (2 mallocs + O(ntok) pass
  deleted) does not outweigh measured regression.
  0 SEP wins anywhere. Held, not killed: shape may
  return if the L5 interaction is ever explained.
- SHIP README fold (merged-tree CURRENT on Air, port n70 +
  Apple n70 + PGO n70). Apple-lead set stays 1 cell (text
  L9 +5.0% SEP). NO-CLAIM margins: txtL1 +69.4, txtL5
  +50.6, mxL9 +66.6 (all SEP). PGO 15SEP/9OVER, caveat
  txtL0 -1.3 SEP. Gap-closed ~29% (28.6).
- HOLD nothing else new. Closes banked: flood-delete
  CLOSED permanently (take-bar RED first-hand: rows=414
  LIVE=266 UNCLASS=12 K3=130 K5=6, div 360/18/36;
  ev-take SHLOGs committed); selective-span CLOSED
  (patternless); span-delete CLOSED (bytes); duel CLOSED.
- SHIP memo docs (HINT-P18-FLOODTAKE + HINT-P18-SPANREAD,
  docs-only, consumed). Q/A consumed per ANSWER-1/A4
  (take-bar replaces DIVERGE=0 query-bar; S1a-reopen
  closed under SVSKIP-law).
- CRITERION: primary MISSED — text-L9 gap NOT flipped, NOT
  overlap (+5.0% SEP, bands disjoint). FULL 0 NEW held.
  Second arm HIT (closes >=2: flood-delete + duel +
  selective-span + span-delete). NO-FLIP: criterion via
  second arm only.

## Verification table (verify lane 501330c3, adopted; parent checked)

| gate | result | numbers |
|---|---|---|
| TREE IDENT | PASS | ship enc.c md5 5585ce81 == finder HEAD 81f4a4c3 bytes; port/ diff finder->merge = README.md only; S-ESCLAZY markers 0 in port/src (havec/escc/costc/P18-PACK all 0); SPANHOIST x6; base->merge non-port = tmp/verify-p18-air + tmp/hints only. Parent re-ran md5/grep/diff first-hand: match |
| CORRECTNESS (Air) | PASS | fresh oracle 24/24 sha 1e627ce5 byte-IDENT pin. FULL 91=91 NEW=0 FIXED=0 (16/16 chunks, shards 0/0/17/13/24/11/17/9); hold 3=3; fresh 9=9; units 1076/0 x4 0 FAIL; smoke 12/12 OK fail=0; builds rc=0 0 warnings; own 10 new-side finding sets byte-identical to finder committed |
| TSV REPROS | PASS | cmp.py 8/8 whole-file EXACT (finder n70 + finder smoke + slot2 n70 + slot2 smoke + slot3 n70 + slot3 smoke + port-vs-apple + pgo). Finder pair sourced cross-branch (filing gap, infra notes); verdicts confirmed: finder 1SEP/23OVER txtL9 +1.3; slot2 0SEP/24OVER; slot3 txtL9 +1.1 SEP + txtL5 -1.3 SEP-slower |
| A/B SPOT (Air) | PASS | ship n70 20/20 PASS txtL9 +1.3 SEP (38.54->39.04, slot1 uplift to the point) 1SEP/23OVER 0 slower; txtL5 -0.0 OVERLAP (no -1.3 interaction => esclazy exclusion CONFIRMED). Gap fold txtL9 +6.3 SEP vs committed +5.0 (same verdict+direction; box drift, both port medians ~1.5% lower). PGO 12/12 byte-ident first-hand (make pgo rc=0, PGO-binary enc == normal enc) |
| README TRACE | PASS | 24/24 cells == cmp-port-vs-apple.txt medians to 0.01 (script-checked); gap +5.0 SEP; close (7.0-5.0)/7.0 = 28.6 ~29%; margins +69.4/+50.6/+66.6 SEP arith; priors match base README @26dd545a; PGO 14/14 == cmp-pgo.txt + 15SEP/9OVER + txtL0 -1.3 SEP caveat; tree 7ce64305 + md5 5585ce81; byte note consistent w/ smoke 12/12 + FULL 91 NEW=0 |

## Infra notes

- Sixth wave under v2 shape (single n=70, readme folded
  into merge): verify PASS 5/5 first try, no rework.
- Dead-agent recovery x2: merge successor reviewed +
  completed union first-hand (prior merge agent died on
  infra); finder agent dead but its slot1 TSVs were
  committed + repro EXACT. Pack agent dead; merge lane
  scrubbed /tmp/p18pack, evidence preserved on branch.
- Verify branch evidence kept on lanes/p18-verify (not
  lane-4). Air clean: /tmp/p18v + ship tgz removed
  (verify); /tmp/p18merge /tmp/p18pack /tmp/p18*.tgz
  removed (merge). Repo @ ed9443a8 clean both.
- FILING GAP (not numbers): merge-tip p18-finder/ lost
  slot1 TSVs (union took pre-slot1 state, -131 files);
  README-cited p18-finder/cmp-n70.txt resolves only on
  lanes/p18-finder @81f4a4c3. All numbers verify
  cross-branch. P19 memo: fill before land, or cite
  branch-pinned paths in README.
- P19 queued: txtL9 +5.0% SEP remains THE cell. Routes:
  B-DIRECTFULL headline (3.5-4.0%, REDBRANCH S1) +
  B-SPANLEG (S2) + toks0-lazy (~0.7, unowned) + split2
  (PARKed 2-3%).

## Next: push -> P19 (directfull/spanleg on txtL9 +5.0% SEP, gap still open)
