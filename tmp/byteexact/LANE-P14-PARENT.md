# LANE-P14-PARENT (parent landing report, Wed Sep 30 2026)

## Wave verdict: PROGRESS (large), landed

P14 lands S1 want/emit fusion (+64..90% enc L1/L5/L9) and
closes 15+ items with proof. lane-4: 12c845b0 -> a972a604 (FF).
Verify branch lanes/p14-verify @ 4f89ee0f: PASS all 4 gates.

## Ship/hold (parent decisions, autonomous; merge proposal adopted whole)

- SHIP S1 want/emit single-build fusion (from struct 507b2e18):
  enc L1/L5/L9 +69.5/+80.2/+90.4% text, +64.3/+76.9/+88.7%
  mixed SEP (merged A/B n70), 0 slower anywhere. 1 code file.
- SHIP README fold (no separate lane): port/README.md Performance
  = merged-tree CURRENT on Air (port n70 + Apple n70 + PGO n70).
  Apple-lead set 5->4 cells; mixed L5 flips to port-higher
  (+40.4% SEP) -> NO-CLAIM bucket per discipline.
- HOLD s3huff B2a+B2b+test (byte-identical, 24/24 OVERLAP NOISE
  both sides, no value); B2c/B4/H2 KILLED (0 ceiling/saving).
- KILL f2sites family (V3a/V3b/nested/flood/skipback/over-read):
  ceilings << floor, memo-concurred, tree=base.
- KILL/PARK struct remainder: STRUCT-2 (no predicate, p15 memo
  question filed), S2 (<=6% << bar), micros out-of-scope.
- SHIP memo docs (HINT-P14-STRUCT + 2 ANSWERs + LANE-P14-MEMO).

## Verification table (verify lane 4f89ee0f, adopted; parent checked)

| gate | result | numbers |
|---|---|---|
| UNION | PASS (note) | port/ code byte-identical struct 507b2e18 (diff -r: sole diff README n70 fold; c312cf90 diff 0 files, merge claim true pre-fold). Tip touches 1 port file = README doc, 0 code files |
| TIMING | PASS | 5/5 cmp.py EXACT vs committed (merge A/B, struct n70, s3huff n70, port-vs-apple base=Apple, PGO). Merged 6 SEP / 18 OVERLAP / 0 slower. Apple 24 SEP / 0 OVERLAP (4 Apple-led cells, mixed-L5 flip confirmed). s3huff 0/24 NOISE kill confirmed |
| CORRECTNESS (Air) | PASS | own oracle build, gate vecs=24 sha 1e627ce5 byte-IDENTICAL to pin. Builds 0-warn both. SPOT FULL s0+s4 24=24 NEW=0, holdout 3=3, fresh 9=9, TOTAL NEW=0 FIXED=0 (shard counts match committed). Units 1076/0 x4 rc=0, no prose-vs-log drift |
| SHIP/HOLD | PASS | f2sites/memo non-tmp diff 0; HOLD reverted real B2a/B2b + deleted test_p14_s3_msort.c; ship = S1-only 1 file |

## Infra notes

- Second wave under v2 shape (single n=70, readme folded into
  merge): verify PASS all 4 first try, no rework.
- v2 verify cost now 5 TSV repros + spot batteries + units x4;
  verify branch evidence kept on lanes/p14-verify (not lane-4).
- P15 candidates queued: STRUCT-2 memo question (p14-struct-1),
  f2 family closed (no revisit), W10/W13/W14/W20 micro remainder.

## Next: push -> P15 (STRUCT-2 memo answer + fresh profile bets)
