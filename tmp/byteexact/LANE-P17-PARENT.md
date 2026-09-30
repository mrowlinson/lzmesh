# LANE-P17-PARENT (parent landing report, Wed Sep 30 2026)

## Wave verdict: PROGRESS (partial), landed — primary MISSED

P17 lands full union (finder win256 + pack S-ESC/S-SPLITSKIP/
S-SBSTASH): merged 3 enc SEP faster, gap +14.4% -> +7.0%
still SEPARATED (~51% closed). lane-4: 38c21888 -> c235dd69
(FF) + this report. Verify branch lanes/p17-verify @ 650072d9:
PASS 5/5, SHIP stands.

## Ship/hold (parent decisions, autonomous; merge proposal adopted whole)

- SHIP finder win256 window-skip (08aa9616, 3 sites, TRIAGE
  F-WIN256 proof): lean (+1.6% OVERLAP txtL9), 0 regressions
  24 cells, mixedL5 +3.1% SEP. Merged additive, no negative
  interaction.
- SHIP pack S-ESC (esc/cost reuse) + S-SPLITSKIP (f1=2
  re-split on twin-quiet+cut-free) + S-SBSTASH (ctx sb
  stash): pack-only slot2 txt +2.1/+1.9/+5.6 3SEP 0-slower;
  merged slot3 txtL9 +6.5 / mxL5 +3.8 / mxL9 +6.1 3SEP
  0-slower 21 OVER.
- SHIP README fold (merged-tree CURRENT on Air, port n70 +
  Apple n70 + PGO n70). Apple-lead set stays 1 cell (text
  L9 +7.0% SEP). NO-CLAIM margins widened: txtL1
  +68.0->+72.2, txtL5 +48.4->+51.3, mxL9 +53.5->+62.5 (all
  SEP). PGO 15SEP/9OVER, 1 caveat txtL0 -1.8 (was -1.3).
  Gap-closed ~51% (51.4).
- HOLD nothing new. Prior kills stand, re-verified by
  inheritance: S-SVSKIP (-17.6% toxic, mispredict-storm),
  S-ACCFUSE, E3/tc, full flood-delete (shadow div=360,
  DIVERGE=0 gate fails). 8 PARK w/ fresh Air numbers.
- SHIP memo docs (HINT-P17-L9TAX + HINT-P17-LAZYIDX +
  LANE-P17-MEMO/MEMO2, docs-only, consumed). Q/A 2/2
  consumed (duel CLOSED per ANSWER-1; flood-delete CLOSED
  w/ div=360 proof per ANSWER-2).
- CRITERION: primary MISSED — text-L9 gap NOT flipped, NOT
  overlap (+7.0% SEP, bands disjoint). FULL 0 NEW held.
  Second arm HIT (closes >=2: duel + flood-delete; Q/A 2/2
  consumed). NO-FLIP: criterion via second arm only.

## Verification table (verify lane 650072d9, adopted; parent checked)

| gate | result | numbers |
|---|---|---|
| UNION IDENT | PASS | cand enc = base + 5 finder + 21 pack hunks (26), disjoint base-ranges, apply-both reconstruction byte-exact; md5 bd69720e; close/memo/memo2 tmp-only (39/3/1 files, 0 port/); bench/src untouched; README diff confined to perf lines 51-122 |
| CORRECTNESS (Air) | PASS | fresh oracle 24/24 sha 1e627ce5 byte-IDENT pin (cc1e7e4b, 4530B). FULL 91=91 NEW=0 FIXED=0 (16/16 chunks); hold 3=3; fresh 9=9; units 1076/0 x4 0 FAIL; smoke 12 OK fail=0; builds 3 trees rc=0 0 warnings; own 20 finding sets line-identical to committed ev/ev-hf |
| TSV REPROS | PASS | cmp.py 7/7 whole-file EXACT (pack n70 + pack smoke + merged n70 + merged smoke + port-vs-apple + pgo + cmp-batt ev+ev-hf overlay); oracle new==pinned; volumes 8/8 dirs 10 TSVs x 168 rows; headers gated pin t0l0; logs empty |
| A/B SPOT (Air) | PASS | pack n70 20/20 PASS txtL9 +5.7 SEP (claim +5.6 CONFIRMED); merged n70 20/20 PASS txtL9 +7.3 / mxL5 +4.5 / mxL9 +5.9 SEP (claims +6.5/+3.8/+6.1 CONFIRMED, same cells+dir, <=0.8pt); 0 slower both. Gap fold txtL9 38.59 vs 41.23 = +6.9% SEP (claim +7.0 CONFIRMED). Band-edge flips only (txtL1/L5 SEP->OV same uplift, mxL1 OV->SEP, PGO 14/10 info-only): noise, not regressions |
| README TRACE | PASS | 24/24 cells == cmp-port-vs-apple.txt medians to 0.01 (script-checked); gap (41.28-38.57)/38.57 = +7.0 SEP; close (14.4-7.0)/14.4 = 51.4 ~51%; margins +72.2/+51.3/+62.5 SEP arith; priors match base README @38c21888; PGO 15/15 == cmp-pgo.txt incl txtL0 -1.8 SEP + 15SEP/9OVER line; tree 3d6360e3 + md5 bd69720e; PGO 12/12 byte-ident verified FIRST-HAND on Air (no committed byte-log); byte note consistent w/ identical 91 FULL findings |

## Infra notes

- Fifth wave under v2 shape (single n=70, readme folded
  into merge): verify PASS 5/5 first try, no rework.
- Finder lane dead-agent recovery (finder2 adopted 08aa9616,
  stale claim removed, verified 2.5h dead): no numbers lost.
- Verify branch evidence kept on lanes/p17-verify (not
  lane-4). Air clean: /tmp/p17v + ship tgz removed, repo @
  ed9443a8 clean (verify); /tmp/p17merge removed (merge).
- P18 queued: txtL9 +7.0% SEP remains THE cell. Flood
  volume (14.7% ceiling) needs take-level shadow or
  duel-aware work, not re-bedding. Pack-side ceilings now
  ~tapped (ESC+SPLITSKIP+SBSTASH shipped).

## Next: push -> P18 (shadow/duel-aware on txtL9 +7.0% SEP, gap still open)
