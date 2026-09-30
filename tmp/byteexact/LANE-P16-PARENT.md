# LANE-P16-PARENT (parent landing report, Wed Sep 30 2026)

## Wave verdict: PROGRESS (partial), landed — primary MISSED

P16 lands cqm+T2r union (close-A + pack T1+T2b + QNULL +
MEMO; FUSE held): 6 enc SEP faster, gap +22.8% -> +14.4%
still SEPARATED. lane-4: ad7feace -> f6c8a31c (FF) + this
report. Verify branch lanes/p16-verify @ 2a89052b:
PASS 5/5 + NOTE N1 (mixed-L0 -1.8% SEP, NO-CLAIM, not a
blocker). SHIP stands.

## Ship/hold (parent decisions, autonomous; merge proposal adopted whole)

- SHIP close-A u19-rescan-fuse (1 scan not 2; default
  neutral 24OVER, PGO leg 6SEP +9.8..+22.4): merged txtL9
  additive, no negative interaction.
- SHIP pack T1 huf measure/emit split + T2b lastL-direct
  (T2r tree 092fe5af): +0.3-0.5pp same-dir 6/6 over T1.
- SHIP QNULL qlink (txtL9+5.2/mxL9+5.7, 2SEP) + MEMO probe
  (5SEP incl txtL9+1.8). Merged A/B n70 6SEP: txt
  +14.3/+12.1/+9.5, mx +13.6/+12.0/+10.8, 0 slower claimed.
- SHIP README fold (merged-tree CURRENT on Air, port n70 +
  Apple n70 + PGO n70). Apple-lead set stays 1 cell (text
  L9 +14.4% SEP). NO-CLAIM margins widened: txtL1
  +49.6->+68.0, txtL5 +34.8->+48.4, mxL9 +42.1->+53.5 (all
  SEP). PGO caveats 5->1 (15SEP = 14 faster + txtL0 -1.3
  only). Gap-closed ~37% (36.8).
- HOLD FUSE store (txtL9 -7.5/mxL9 -11.7, rail 3SEP):
  HELD, never re-bed (store-micro ledger vindicated).
- HOLD finder-union-as-shipped (txtL9 -2.1, FUSE
  contamination) + pack T1-only (superseded by T2r).
- SHIP memo docs (HINT-P16-FLOOD + HINT-P16-TAIL +
  HINT-P16-TRIAGE + 2 parse ANSWERs, docs-only, consumed).
- CRITERION: primary MISSED — text-L9 gap NOT flipped, NOT
  overlap (+14.4% SEP, bands disjoint). FULL 0 NEW held.
  Secondaries HIT (margins + PGO 5->1 above).

## Verification table (verify lane 2a89052b, adopted; parent checked)

| gate | result | numbers |
|---|---|---|
| UNION IDENT | PASS | cqm multiset == closeA+packT1+finderKept EXACT both dirs (ADD 311, REM 72, 0-only 0/0); base+3 patches git-apply = cqm byte-IDENT (6b57df5d); +T2b = final byte-IDENT (e8d04533); FUSE 10 dropped hunks == drop commit exactly, 0 FUSE-zone hunks in final; memos 0 port bytes; cand enc == dde72177 enc |
| CORRECTNESS (Air) | PASS | fresh oracle 24/24 sha 1e627ce5 byte-IDENT pin. FULL 91=91 NEW=0 FIXED=0 shards = p14/p15 both sides; hold 3=3; fresh 9=9; units 1076/0 x4 0 FAIL; smoke 12/12 + 99 smalls fail=0; builds 0 warnings; PGO 12/12 byte-ident default first-hand |
| TSV REPROS | PASS | cmp.py 16/16 whole-file EXACT (n70, pgo, PVA + 12 rail A/B + rail PVA swapped-order). cmp-batt merge ev2 EXACT; own Air ev re-verified EXACT |
| A/B SPOT (Air) | PASS + N1 | smoke 2/2 + A/B 20/20 x2 runs, 0 refusals, pin taskpolicy, bz absent. 6/6 faster persist within ~1.5pt (txt +13.6/+11.8/+9.4, mx +12.2/+11.6/+10.5). N1: mixed enc L0 -1.8%/-1.9% SEP slower (merge -1.5% OVERLAP; quieter box separated it; NO-CLAIM, merge-data-consistent, honest shape 7SEP/1-slower, mechanism open). Gap {text-L9} +12.9% SEP same verdict. PGO 15SEP/9OVER, 1 caveat txtL0 -1.2% (5->1 confirmed) |
| README TRACE | PASS | script-checked 0 errors: 48/48 medians == cmp2 files; gap set/+14.4 arith (14.41); flips +68.0/+48.4/+53.5 SEP; gap-closed ~37% arith (36.8); all PGO nums + 15SEP/9OVER == cmp-pgo.txt; byte note == p15 ident.log + carry-forward re-verified first-hand; README cites dde72177 byte-identical to candidate |

## Infra notes

- Fourth wave under v2 shape (single n=70, readme folded
  into merge): verify PASS 5/5 first try, no rework.
- N1: literal "0 slower" is band-luck on mixed-L0; merged
  6 faster cells all persist. Tiny NO-CLAIM cell, already
  in merge's own data — note it, don't chase it in p17.
- Verify branch evidence kept on lanes/p16-verify (not
  lane-4). Rail had no committed findings.jsonl (log-only,
  same as p15-parse; superseded by merge + verify FULL).
- Prior merge agent died on infra after PHASE1-3 timing;
  rail decoded + rebuilt first-hand, no numbers lost.
- P17 candidates queued: HINT-P16-SPAN S1/S2
  (B-SPANREAD/B-H1CENSUS beds) + fresh profile bets on the
  merged tree. Gap still open: text-L9 +14.4% SEP.

## Next: push -> P17 (SPAN beds + fresh profile bets, gap still open)
