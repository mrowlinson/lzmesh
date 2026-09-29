# LANE-P13-PACK1 (Tue Sep 29 2026) — STYLE caveman

## Verdicts (numbers first)

- CENSUS (Air, post-W8 base 0199f229, bed==ship bytes 6/6 IDENT):
  pack1_solve calls=0 on 9/9 bench enc cells + zeros (220/220
  q-floor entries s3-skip, 0 PM fallbacks; u33/lit + header-meta
  paths cold too). H1/H2/H3-base KILLED (0 calls, 0 ceiling).
  Survivors: rank_assign 16-44 calls/enc, 3.3K-264K insertion
  shifts; S2 probe bounds 17K-65K checks/enc, 0 trips; S1 growth
  0 fires (cleanup-only).
- SHIP rank-only (3fd0046c): rank_assign insertion -> bottom-up
  msort (total order, unique permutation) + test_p13_rank_msort.c
  (4006-case differential, +1 PASS). 2 hunks, 1 file + 1 test.
- BYTE-IDENTITY rank-only (Air, oracle-gated): FULL 57904
  base=91/new=91 ENC_DIFF NEW=0 FIXED=0 (row-level). Holdout 3008
  3=3 NEW=0. Fresh 2000-2003 3008 9=9 NEW=0. Unit 1076/0 default
  (base 1075/0) + 1076/0 scalar rc=0. Gate PASSED.
- TIMING rank-only (Air slot 1, gated A/B, 0 refusals): n=35 1 SEP
  /23 OVERLAP, 0 slower; n=70 3 SEP/21 OVERLAP, 0 slower.
  CONFIRMED FASTER: mixed-enc L0 +8.1%, L1 +1.4%, L5 +1.1%
  (n70 SEP; L5 SEP both n). All dec + zeros + text OVERLAP.
- HELD full batch (fe50ef56): byte-identical (FULL 91=91 NEW=0,
  hold 3=3, fresh 9=9, unit 2x1076) but L9 -1.0% SEP SLOWER both
  corpora both n (slower-anywhere = no-ship). Neither subset
  reproduces it (rank 0 slower, micro all-OVERLAP) -> rank+micro
  layout interaction; micro reverted.
- HELD micro (S2 hoist x2 + S1 realloc x2): 24/24 OVERLAP n35,
  24/24 n70 -> NOISE. Branch savings below box resolution; S1
  dead path on bench (0 fires).

## Census (T3 bed, post-W8 base, Air)

| cell | solves | tryq/g1 | rank calls/n/shifts | s2it/trip | s1grow |
|---|---|---|---|---|---|
| tx-e00 | 0 | 24/0 | 24/600/3320 | 0/0 | 0 |
| tx-e01 | 0 | 0/44 | 40/1820/44690 | 26844/0 | 0 |
| tx-e05 | 0 | 0/32 | 32/1884/52232 | 17145/0 | 0 |
| tx-e09 | 0 | 0/32 | 32/1898/53688 | 17772/0 | 0 |
| mx-e00 | 0 | 16/0 | 16/4096/264000 | 0/0 | 0 |
| mx-e01 | 0 | 0/24 | 24/3010/146722 | 64635/0 | 0 |
| mx-e05 | 0 | 0/24 | 24/3120/151020 | 53823/0 | 0 |
| mx-e09 | 0 | 0/24 | 24/3074/148080 | 54168/0 | 0 |
| zeros | 0 | 0/0 | 0/0/0 | 0/0 | 0 |

- lim10=lim5=0, pack1_lengths entries=0 everywhere. n==2
  short-circuit moot. H2 merge correct-by-construction (total
  order) but 0 calls -> unmeasurable -> KILLED for timing (not
  disproven; exotic inputs may still solve).
- Rank worst: mx-e00 16500 shifts/call (n=256, near-reversed) ->
  msort ~2K ops: the +8.1% L0 win. Text n small (25-59 avg) ->
  OVERLAP as predicted.

## Code (2 commits on lanes/p13-pack1)

- fe50ef56 (HELD): rank msort + S2 hoist x2 + S1 realloc x2 +
  test_p13_rank_msort.c. Slower-anywhere on L9 both n.
- 3fd0046c (SHIP): revert micro (p13-micro.diff reverse), rank
  only. Tree src/ IDENTICAL to A/B'd v-rank (diff -r clean);
  bench binary byte-IDENTICAL to A/B binary (cmp clean).
- Equivalence: (1) rank key (freq desc, sym desc) total order
  (distinct syms) -> unique permutation; msort mirrors pm_msort
  bottom-up pattern. (2) S2 (held): cpos/li monotone, last byte
  maxes bounds; run==0 no-check kept. (3) S1 (held): nc>nb kept,
  fail keeps b. (2)(3) battery-proven IDENT (ev-held/ 91=91
  NEW=0) but unshipped on timing.

## Timing (Air slot 1, taskpolicy-t0l0, load1 1.1-1.6, 0 refusals)

- Full batch n35: mixed-L1 +1.7% L5 +1.1% SEP faster; text-L9
  -1.0% mixed-L9 -1.1% SEP slower. n70: mixed-L0 +8.3% L1 +1.6%
  L5 +1.1% SEP faster; both L9 -1.0% SEP slower. NO-SHIP.
- Rank-only n35: mixed-L5 +1.1% SEP, rest OVERLAP, 0 slower.
  n70: mixed-L0 +8.1% L1 +1.4% L5 +1.1% SEP (L1/L0 claim on
  n70 per protocol step 1), 0 slower anywhere. SHIP.
- Micro n35: 24 OVERLAP. n70: 24 OVERLAP. NOISE. HOLD.
- cmp.py verdicts only. Local re-run 6/6 pairs byte-EXACT.

## Air protocol

- Oracle gate: REAL oracle (port/tests/battery/oracle_probe.c)
  24/24 pinned IDENT sha 1e627ce5 (== P11/P12 gates: x-wave
  corroboration; == sibling p13span pinned IDENT).
- Base 0199f229 + fe50ef56 + 3fd0046c via git-archive tarballs;
  Air checkout ed9443a8 verified clean BEFORE and AFTER, never
  switched. /tmp/p13-pack1 + /tmp/p13-*.tar.gz + /tmp/*.py
  (mine) removed at end; b.bin/n.bin inside scratch also gone.
- Sibling p13span batteries overlapped wave 1 (load 19-22,
  shards ~31min vs ~7min quiet); correctness unaffected
  (load-insensitive). Timing slot ran AFTER sibling finished
  (0 battery procs, load1 ~1.1-1.6, bzfilelist 0.4% idle,
  airportd calm). Slot 1 claimed FIRST, released after 6 A/Bs.
- Scalar unit note: make clean + LZMESH_SCALAR=1 port_cli first
  (known P11 artifact: 9 cli tests skip without port_cli).

## Consumed / mailbox

- Consumed: HINT-P12-PACK1 (all shapes bedded; H1/H2/H3-base
  killed by census, rank shipped, micro held on NOISE),
  HINT-P11-STORES (D5 context), LANE-P12-W8 (census/inject +
  oraclegate + batt + cmp-batt patterns, W8 100%-skip baseline
  CONFIRMED at 220/220), ANSWER-p12-stores-1 (background: D5a
  kill verdict, u35 align-sensitivity note — consistent with
  the L9 interaction seen here).
- Mailbox: polled at open/+30m/+60m/slot/pre-commit; 208
  answers, all RE-track except p12-stores-1 (background). 0 p13
  QUESTIONs (nothing abandoned; H-kills + micro-hold
  data-driven). Sibling CLAIM-p13-spanfuse noted, slots
  deconflicted (mine FIRST, released before their slot).
- Claim tmp/queries/CLAIM-p13-pack1.md filed, removed at end.
  No push.

## Provenance

- Base 0199f229 (lanes/lane-4); ship = lanes/p13-pack1 @
  3fd0046c (rank-only); held = fe50ef56 (full batch).
- This dir: ab-n35/ ab-n70/ (held batch) + ab-rank-n35/70/
  (ship) + ab-micro-n35/70/ (held) TSVs + GATE.log, cmp-*.txt
  (+ local 6/6 EXACT repro), ev/ (rank ship: summary+findings
  per shard; vectors excluded, repro via --seed-offset),
  ev-held/ (full batch new-side), batt-compare-rank.txt,
  unit-{base,rank}-{1,scalar}.log (+ unit-new-* held batch),
  oracle-{local,air}.pinned (cmp-identical), oraclegate.py,
  batt-air.sh, batt-rank.sh, cmp-batt.py, census_p13_inject.py,
  census/P13-*.txt, p13-rank.diff, p13-micro.diff.
