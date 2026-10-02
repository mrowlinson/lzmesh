# LANE-R5-REGATE (Round 5: fresh tip ranking; R6 territories; S19 subsumed)

- Base: lanes/lane-4 @af5324c8 (R4 shipped). rev-parse match, drift 0.
- Branch: lanes/r5-regate (local-only). No port/ behavior delta:
  port/src + include + tests untouched; port/ diff = air_matrix.sh
  pin lines ONLY (5+/5-, EXPECT_SHA af5324c8 + enc/dec md5).
- Tree pins R4: EXPECT_SHA af5324c805fd72e2c03f238e856f882fe4410aeb,
  enc md5 f4cc2699542c45548918d829d67b01c3 (blob 5596c112),
  dec md5 5fa2dea518009c8d8fd075109ccf2aaf (blob e3b9718d).
  blobs == lane-4 committed; hashlib independent agree.
- Job: port/bench/air/air_matrix.sh via easy-ssh gate submit
  (pid 85803), exit 0. Box MacBookAir.lan/27.0.1 ncpu=8
  clang 21.0.0. load1 1.09-1.42 (R1 1.01-1.35, R2 1.10-1.40,
  comparable quiet). Backblaze idle (bzfilelist 0.3%, no
  bztransmit). Slot claimed main tmp/CLAIM-air-slot.md first,
  held through pull, released after remote rm.
- Wall: 617s in-script (05:02:50Z->05:13:07Z, cooldowns 600s).

## Gates (all PASS)

- SLOT-OK; TREE-PIN-OK (R4 enc+dec); CORPUS-PIN-OK 3/3.
- BUILD-MATRIX-OK rc=0 warnings=0 (local rebuild same rc=0/0;
  no local timing quoted). BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (sha 1e627ce5... == R1/R2 sha); local
  recheck oracle-now.bin == oracle-air.pinned (md5 cc1e7e4b,
  4530 B) PASS.
- quiet-wait try-0 pass (load1=1.37); matrix rc=0 EGATED=0;
  10/10 runs rows=168/168 both sides; pin uniform
  taskpolicy-t0l0; side order flips by run parity; void=0.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 on ALL 10 runs, DIVs
  byte-identical x10 to R1/R2 (mixed L1 34181/34181 DIV@1151,
  L5 32799/32796, L9 32708/32707).
- Recompute (tmp/matrix-r5regate/recompute5.py = R1 recompute.py
  verbatim, TSV-format-derived, validated EXACT-24/24 vs R1
  filed cmp before this run): row-audit PASS; all 24
  medians/bands/verdicts/n match cmp-matrix.txt EXACTLY
  (checker /tmp/r5_cmp_check5.py: EXACT-24/24).

## Gap ranking R5 (port vs Apple, n=70/70 in-process medians, p10-p90)

rank | cell | port med (band) | apple med (band) | port-vs-apple | n | verdict || R2 gap (R2#) | delta-pp
1 | mixed L9 enc | 66.92 (64.29-67.57) | 296.21 (279.58-299.76) | -77.4% | 70/70 | SEP Apple || -77.5% (#4) | +0.1
2 | text L9 enc | 55.53 (54.67-55.68) | 227.48 (223.59-228.52) | -75.6% | 70/70 | SEP Apple || -75.7% (#8) | +0.1
3 | mixed L1 enc | 115.31 (113.32-117.27) | 459.56 (451.26-464.68) | -74.9% | 70/70 | SEP Apple || -75.3% (#9) | +0.4
4 | text L9 dec | 430.29 (425.17-434.10) | 1543.21 (1524.39-1562.50) | -72.1% | 70/70 | SEP Apple || -83.3% (#1) | +11.2
5 | text L5 dec | 426.99 (417.22-430.29) | 1515.15 (1488.10-1533.74) | -71.8% | 70/70 | SEP Apple || -83.0% (#2) | +11.2
6 | text L1 enc | 92.10 (91.16-92.87) | 325.10 (322.54-326.37) | -71.7% | 70/70 | SEP Apple || -71.9% (#10) | +0.2
7 | text L1 dec | 418.06 (409.84-420.24) | 1404.49 (1395.87-1412.43) | -70.2% | 70/70 | SEP Apple || -82.0% (#3) | +11.8
8 | mixed L0 enc | 258.26 (246.01-260.96) | 862.07 (850.34-862.67) | -70.0% | 70/70 | SEP Apple || -70.1% (#12) | +0.1
9 | mixed L5 enc | 106.93 (105.04-107.85) | 349.16 (342.47-355.21) | -69.4% | 70/70 | SEP Apple || -70.5% (#11) | +1.1
10 | mixed L1 dec | 833.33 (753.01-862.07) | 2450.98 (2314.81-2500.00) | -66.0% | 70/70 | SEP Apple || -75.9% (#6) | +9.9
11 | text L5 enc | 85.51 (84.54-85.85) | 246.06 (243.40-247.28) | -65.2% | 70/70 | SEP Apple || -66.2% (#13) | +1.0
12 | mixed L5 dec | 925.93 (850.34-984.25) | 2659.57 (2500.00-2717.39) | -65.2% | 70/70 | SEP Apple || -77.3% (#5) | +12.1
13 | mixed L9 dec | 886.52 (790.64-919.12) | 2403.85 (2272.73-2450.98) | -63.1% | 70/70 | SEP Apple || -75.8% (#7) | +12.7
14 | text L0 enc | 342.30 (265.11-381.74) | 806.45 (770.30-1082.25) | -57.6% | 70/70 | SEP Apple || -61.1% (#14) | +3.5
15 | mixed L0 dec | 1237.62 (1168.22-1250.00) | 2314.81 (2272.73-2314.81) | -46.5% | 70/70 | SEP Apple || -47.1% (#15) | +0.6
16 | zeros L5 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | -42.9% | 70/70 | SEP Apple || -42.9% (#17) | +0.0
17 | zeros L1 enc | 3125.00 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | -40.0% | 70/70 | SEP Apple || -42.9% (#16) | +2.9
18 | text L0 dec | 1207.39 (985.39-1302.08) | 1984.13 (1792.94-2475.25) | -39.1% | 70/70 | SEP Apple || -42.0% (#18) | +2.9
19 | zeros L0 enc | 1524.39 (1488.10-1524.39) | 2016.13 (1838.24-2016.13) | -24.4% | 70/70 | SEP Apple || -22.0% (#19) | -2.4
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (31250.00-62500.00) | +100.0% | 62/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2962.66-3125.00) | 905.80 (822.37-919.12) | +228.6% | 70/70 | SEP port || +228.6% (#21) | +0.0
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (3110.12-5681.82) | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

Verdicts: 23 SEPARATED, 1 OVERLAP — identical cell-by-cell to
R1/R2. Zero SEP flips. zeros L0 dec n=62/70 (8x ns==0 skips;
floor cell, never quoted). zeros cells remain timer-floor
artifacts (never quoted, never targets).

## Delta vs R2 (folds R3 + R4 ships)

- DECODE JUMPS (R3 union-dec x R4 decres compound, all SEP):
  text L1/L5/L9 dec +11.8/+11.2/+11.2pp (port 252.53->418.06,
  257.47->426.99, 259.61->430.29 = 1.66x; R3 +43% x R4 +16%
  = 1.66x, closes); mixed L1/L5/L9 dec +9.9/+12.1/+12.7pp
  (port 589.62->833.33, 602.41->925.93, 582.75->886.52 =
  1.41x/1.54x/1.52x; mixed L5: R3 +37.2% x R4 +11.9% = 1.54x,
  closes).
- ENC NUDGES (R4 enc5): text L5 enc +1.0pp (83.28->85.51 =
  +2.7%, matches R4 gate +2.8 SEP); mixed L5 enc +1.1pp
  (103.26->106.93 = +3.6%, R4 gate +2.7 OV; level matches
  R4 opt 107.02 within 0.1%).
- FLAT: L9/L1 enc +0.1/+0.4pp (no R4 bets there); L0 cells
  +0.1/+0.6pp (R2 store wins hold); text L0 enc +3.5pp
  (wide-band noisy cell, both bands sprawl).
- NOISE: zeros L0 enc -2.4pp (apple band edge jitter, floor).
- NO REGRESSIONS beyond floor noise anywhere.

## mixed-L5-dec: CONFIRMED (R4 +11.9 run2-outlier resolves real)

- R4 gate: base 830.57 -> opt(union=tip) 929.38, +11.9% OV
  suspect-opt:run2 (opt run2 slow outlier widened band).
- Fresh R5: port 925.93 (850.34-984.25) vs R4 opt 929.38
  = -0.4%. Per-run medians 912-947 all 10 runs, run2
  912.41 in-family, NO outlier. Level reproduces clean.
- Cross-cells same story (R5 vs R4 opt): mixed L1 dec
  833.33 = 833.33 exact; mixed L9 dec 886.52 vs 883.40
  +0.4%; text L1/L5/L9 dec 418.06/426.99/430.29 vs
  416.67/428.08/431.03 all within 0.3%; text L5 enc 85.51
  vs 85.53; mixed L5 enc 106.93 vs 107.02. 8/8 within
  0.4%. R4 union level stable in fresh silicon.
- OV was artifact; signal real. Gap still -65.2% SEP Apple
  (rank #12). S19 rerun SUBSUMED by this ranking (no
  separate re-gate needed).

## Reading (R6 territories)

- Top-3 now ALL enc: mixed L9 enc -77.4%, text L9 enc
  -75.6%, mixed L1 enc -74.9%. Decode fell out of top-3
  (text dec now #4/#5/#7 at -70/-72%).
- Real enc (text/mixed L9/L5/L1): port 55-115 vs Apple
  227-460 (-65% to -77%, SEPARATED). R6 flagship =
  mixed-L9-enc (untouched #1, -77.4%, 0 R4/R5 bets).
- Decode residual after R3+R4: text -70/-72%, mixed
  -63/-66%. Next decode scope = mixed L1/L9 bands still
  wide (753-862 / 791-919); tails/call-cost taken per R3.

## Evidence

- tmp/matrix-r5regate/ev/ (job log, build logs,
  cmp-matrix.txt, matrix/{port,apple,bytes} run TSVs,
  MATRIX.log, GATE.log, raw/ audit trail, oracle-now.bin;
  767 files; remote oracle_probe binary excluded) +
  recompute5.py + recompute-out.txt (EXACT-24/24).
- Remote matrix-ev/ surgical-rm after pull (file-list diff
  = oracle_probe only). R2 reference: LANE-MATRIX-REGATE.md
  table (parsed, not transcribed). R4 gate: tmp/r4land/
  air/gate/cmp.txt (landed).
- Cosmetic (non-gate, carried): BSD `paste -sd+` usage
  error in job log (same as R1/R2); IDENT total recomputed
  locally: 90 (= 9/run x 10).

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute, oracle-gate green)
