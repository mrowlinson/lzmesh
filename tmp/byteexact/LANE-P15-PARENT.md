# LANE-P15-PARENT (parent landing report, Wed Sep 30 2026)

## Wave verdict: PROGRESS (large), landed

P15 lands pack+parse union (P0 fixpoint no-op skip + P1
lastL fusion + P2 memset/memmove + P5 u35_put word-RMW):
6 enc SEP faster, 0 slower, apple-lead set 4->1 cell.
lane-4: 2bcd907d -> d00e4395 (FF). Verify branch
lanes/p15-verify @ 351e5415: PASS 5/5.

## Ship/hold (parent decisions, autonomous; merge proposal adopted whole)

- SHIP P0 fixpoint no-op skip (parse 8d4a10c1): merged A/B
  n70 6 enc SEP, +43.2/+47.4/+63.4 text +40.9/+58.0/+74.9
  mixed parse-alone, stacking super-additive in merge.
- SHIP P1 lastL-walk fusion + P2a/b + P5 word-RMW + lastL-init
  fix (pack 98de068f+69e7d9cb): +3..21pts stacked on all 6
  enc cells (merged +55.8/+68.3/+76.4 text,
  +50.4/+65.1/+78.2 mixed), 0 slower anywhere. 1 code file
  (lzmesh_enc.c +155/-40 union).
- SHIP README fold (no separate lane): port/README.md
  Performance = merged-tree CURRENT on Air (port n70 + Apple
  n70 + PGO n70). Apple-lead set 4->1 cell (text L9 +22.8%,
  whale +117.3% -> +22.8%). Text L1/L5 (+49.6/+34.8% SEP) +
  mixed L9 (+42.1% SEP) FLIP to port-higher -> NO-CLAIM
  bucket per discipline. PGO text enc L9 +8.2%, dec
  +47.7/+46.7/+46.9%; 5 caveats disclosed (PGO profile
  reshaped by P0).
- HOLD: nothing (no falsified / NOISE-without-value item).
- KILL E1/W7/W10/TC/W9/flood-span (0 ceilings, close
  f7ace62d, transfer as-is). PARK E3/qlink/S2-chain+row/cap/
  ALIGN (<bar or proof-bar, sketches filed). ROUTE F1/P0 +
  S2 sketches (P0 shipped here; sketches next wave).
- SHIP memo docs (P0 proof + HINT-P15-FIXPT + HINT-P15-TRIAGE
  + ANSWER-p14-struct-1, docs-only, consumed+convergent).

## Verification table (verify lane 351e5415, adopted; parent checked)

| gate | result | numbers |
|---|---|---|
| UNION IDENT | PASS | pack 81 + parse 114 = merge 195 sorted-set EQUAL both dirs; base+pack+parse git-apply = merge enc.c byte-IDENT (md5 117bd69a x3); hunks disjoint (pack<=17120, parse>=17198); close/memo 0 port bytes; cand enc == merge enc |
| CORRECTNESS (Air) | PASS | fresh oracle 24/24 sha 1e627ce5 + x-venue IDENT. FULL 91=91 NEW=0 FIXED=0 shards 0/0/17/13/24/11/17/9 = p14 both sides; hold 3=3; fresh 9=9; units 1076/0 x4 0 SKIP; smoke 12 + smalls fail=0. 1076 = ^PASS lines (parse 44 stale suite count, 1067 procedural SKIP — reconciled, same green) |
| TSV REPROS | PASS | cmp.py 5/5 whole-file EXACT (merge A/B, port-vs-apple, pgo, pack n70, parse n70). cmp-batt 0/0 NON-VACUOUS on merge + pack ev (real 91/3/9 sets). Parse findings.jsonl uncommitted (log-only) = only missing evidence, shard-corroborated + superseded by merge + verify FULL |
| A/B SPOT (Air) | PASS | smoke 2/2 + A/B 20/20, 0 refusals. Same 6 SEP all-faster, 0 slower, 18 OVERLAP, uplifts within ~1pt. Gap text-L9 +22.80% SEP; 3 flips SEP port-higher within noise |
| README TRACE | PASS | script-checked 0 errors: 48/48 medians == cmp-port-vs-apple.txt; gap set/pct; flips; all PGO nums + 5 caveats == cmp-pgo.txt SEP; byte note == ident.log; README cites f25ba082 byte-identical to candidate |

## Infra notes

- Third wave under v2 shape (single n=70, readme folded into
  merge): verify PASS 5/5 first try, no rework.
- Super-additive stacking measured: pack adds +3..21pts atop
  parse-alone on all 6 enc cells (disjoint phases; P0 drops
  it-loop malloc+cache pressure, pack memory wins amplify).
- Parse's 3 text-dec SEPs (+1.8-2.4, observed-not-claimed)
  relax to OVERLAP in merge — layout artifact absorbed.
  Observed, unclaimed both sides.
- Verify branch evidence kept on lanes/p15-verify (not
  lane-4). Parse lane left findings.jsonl uncommitted
  (log-only); corroborated + superseded, no action owed.
- P16 candidates queued: close PARK sketches (E3/qlink/
  S2-chain+row/cap/ALIGN) + ROUTE sketches + fresh profile
  bets on the merged tree.

## Next: push -> P16 (PARK sketches + fresh profile bets)
