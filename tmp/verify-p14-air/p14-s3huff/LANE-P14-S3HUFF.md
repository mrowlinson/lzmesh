# LANE-P14-S3HUFF (Tue Sep 29 2026) — STYLE caveman

## Verdicts (numbers first)

- CENSUS (Air, base 12c845b0, bed==ship 10/10 IDENT): s3 248/248 ok,
  0 fails all kinds, PM fallback 0, qq 4 (tx-e01 only). Shifts:
  mx-e00 186K, mx-e01/05/09 110-117K, tx-e00 3.9K, tx rest 19-22K.
  Ties heavy (3452 mx-e00). maxnnode 510 (bound holds). n2=0 bench.
- B5 SAMPLE (bed over battery inputs, seeds 0-9 full tier x4 sel,
  7520 runs rc=0): s3 5406/5406 ok, s3fail 0/0, qq2=67 (3%),
  n2=845 (15.6% small-input mass, 0 on timed cells). H2 stays DEAD.
- KILLS: B4 (bench n2=0, 0 measurable ceiling), B2c (0 saving on
  max-n1 cells, <1% rest), H2 (0 fallback over 5516 q-floor calls).
- SHIP-CANDIDATE (HELD): B2a base-sort msort + B2b chl/chr delete +
  test_p14_s3_msort (4007/4007 mism=0). 3 hunks, 1 file + 1 test.
- BYTE-IDENTITY (Air, oracle-gated): FULL 57904 base=91/new=91 NEW=0
  FIXED=0. Holdout 3008 3=3 NEW=0. Fresh 2000-2003 3008 9=9 NEW=0.
  Units rc=0 x4: 1076->1077 ^PASS (+1 new test), 0 FAIL. Gate PASSED.
- TIMING (Air slot 1, gated A/B, 0 refusals): n=70 0 SEP / 24 OVERLAP,
  0 slower, medians +/-1.5% max. NOISE per protocol step 2. NO CLAIM.
- HOLD: batch byte-identical + unit-green but timing-neutral (p13-micro
  precedent: NOISE -> HOLD). s3-huff family CLOSED for this wave.

## Census (bench cells, P14 bed)

| cell | s3calls tryq/g1 | nsum/maxn1 | cmp/sh | ties | mrg/walk | maxnnode | s3fail | qq |
|---|---|---|---|---|---|---|---|---|
| tx-e00 | 24/0 | 600/25 | 4408/3880 | 24 | 576/3096 | 279 | 0 | 0 |
| tx-e01 | 0/44 | 1916/116 | 23364/21670 | 816 | 1872/12682 | 370 | 0 | 4 |
| tx-e05 | 0/32 | 1884/116 | 21098/19282 | 856 | 1852/12900 | 370 | 0 | 0 |
| tx-e09 | 0/32 | 1898/117 | 20878/19048 | 884 | 1866/13002 | 371 | 0 | 0 |
| mx-e00 | 16/0 | 4096/256 | 190168/186116 | 3452 | 4080/38668 | 510 | 0 | 0 |
| mx-e01 | 0/24 | 3010/256 | 113486/110610 | 2414 | 2986/23774 | 510 | 0 | 0 |
| mx-e05 | 0/24 | 3120/256 | 120458/117412 | 2536 | 3096/24240 | 510 | 0 | 0 |
| mx-e09 | 0/24 | 3074/256 | 116434/113442 | 2482 | 3050/23846 | 510 | 0 | 0 |
| zeros | 0/0 | 0/0 | 0/0 | 0 | 0/0 | 0 | 0 | 0 |

- rankn EXACT-matches P13 table (4096/3010/3120/3074/600/1820/1884/1898):
  x-lane corroboration. Padsim sites 0 calls on bench (cold).
- B2a ceiling read: shifts == inversion count; mx-e00 11.6K/call.
  msort ~2K ops/call. ~10x fewer sort ops, sort ~88% of s3 traffic.
  Timing says the box disagrees (NOISE) -> HOLD with data.

## Code (lanes/p14-s3huff, 3 commits)

- 281b7a99: B2a msort + B2b delete + test (53+/14-).
- b7c5d9b1: evidence scripts. b129461e: stale-comment fix (1 line).
- Equivalence: (1) insertion stable => unique (freq,input-pos)
  permutation; merge takes left on ties => same permutation (mirrors
  shipped rank_msort). Covers base + ord paths (shared loop).
  (2) chl/chr grep-verified write-only (5 refs: decl+init+stores,
  0 reads; depths walk par[]). (3) FULL/HOLD/FRESH/UNITS confirm.
- Battered tree 281b7a99; final b129461e rebuilds BYTE-IDENTICAL
  binaries (cmp clean x2) => verdict transfers.

## Timing (Air slot 1, taskpolicy-t0l0 both sides, load1 1.49-1.57)

- Smoke RUNS=1 REPS=2: rc=0, gate PASS x2, 48 rows/side. PASS.
- n=70 RUNS=10 REPS=7: rc=0, 20/20 exit=0, 0 refusals, pin match.
- cmp.py: 0 SEPARATED, 24 OVERLAP. No suspect-run flags.
  Closest cells: text-L9 +1.5%, mixed-L9 +1.4% median, bands overlap.
  Mixed-L5 median -0.6% OVERLAP (not a slower claim either).
- Why NOISE (inferred): u16 shifts are store-bound cheap (~100us of
  ~1.6ms enc); msort call + copy-back + 1KB stack offset; B2b stores
  likely already compiler-eliminated. Box resolution decides: NOISE.

## Air protocol

- Oracle gate: 24/24 pinned IDENT sha 1e627ce5 (== P11/P12/P13 gates).
- Base 12c845b0 + new 281b7a99 + final b129461e via git-archive;
  checkout ed9443a8 verified clean BEFORE and AFTER, never switched.
- Slot: PENDING 20:52 (struct 8-way batteries seen), ACTIVE 21:03
  (0 procs, load1 1.75->1.5, bzfilelist 0.0% idle), DONE after n=70.
  Sibling f2sites released slot2 (PARTIAL); struct holds till DONE.
- /tmp/p14-s3huff* (mine) + /tmp/p14-s3huff-{base,new,final,ev,timing}.tgz
  removed at end; b.bin/n.bin never outside scratch.

## Consumed / mailbox

- Consumed: HINT-P13-PACK2 (all shapes bedded: B2a/B2b held on NOISE,
  B2c/B4 killed, B5 H2-dead confirmed, B3 already shipped P13),
  HINT-P12-PACK1 (H1/H2/H3-base kills respected, rank context),
  LANE-P13-PACK1 (census/oraclegate/batt/cmp patterns, W8 100%-skip
  re-CONFIRMED at 248/248 + 5406/5406 zero-fallback).
- Mailbox: polled at open/census/battery/slot/pre-commit; 0 p14 answers
  for this lane (1 sibling Q/A: f2sites-1, not mine). 0 QUESTIONs filed
  (nothing abandoned; kills + HOLD all data-driven).
- Claim tmp/CLAIM-p14-s3huff.md filed, removed at end. No push.

## Provenance

- Base 12c845b0; held = lanes/p14-s3huff @ b129461e (B2a+B2b+test).
- This dir: ab-smoke/ (RUNS=1) + ab-n70/ (10 runs/side TSVs + GATE.log)
  + cmp-n70.txt + console log, ev/ (20 shards summary+findings, vectors
  excluded, repro via --seed-offset), batt-compare.txt, batt-summary.txt,
  unit-{base,new}-{1,scalar}.log, oracle-{local,air}.pinned, oraclegate.py,
  batt-air.sh, cmp-batt.py, census_p14_inject.py, b5_sample.py,
  census/P14-*.txt + ship/bed bytes, p14-s3huff.diff.
