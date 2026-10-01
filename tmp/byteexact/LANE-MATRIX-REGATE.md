# LANE-MATRIX-REGATE (Round 2: re-rank after R2 triple ship)

- Base: lanes/lane-4 @ 2fcad43b (verified, no drift). Tree pins now R2
  (EXPECT_SHA d8726b6d, enc md5 1cdcc2a9, dec md5 dcfcb883).
- Branch: lanes/matrix-regate2 (from 2fcad43b). No port/ edits.
  Script port/bench/air/air_matrix.sh run UNTOUCHED on MacBookAir via
  easy-ssh submit (pid 15085), job exit 0.
- Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0. load1 1.10-1.40
  throughout (R1: 1.01-1.35, comparable quiet box).

## Gates (all PASS — GO)

- SLOT-OK; TREE-PIN-OK (R2 enc+dec md5 match); CORPUS-PIN-OK (3/3).
- BUILD-MATRIX-OK rc=0 warnings=0; BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (vecs=24 sha=1e627ce5... == R1 sha); local
  recheck oracle-now.bin == oracle-air.pinned (md5 cc1e7e4b, 4530 B) PASS.
- quiet-wait try-0 pass (load1=1.24); matrix rc=0; 10/10 runs rows=168/168
  both sides; pin uniform taskpolicy-t0l0; void-flags=0; EGATED=0.
- Bytes: IDENT=9 DIV=3 X-OK=12 XB=0 on ALL 10 runs, DIVs byte-identical
  x10 to R1 (mixed L1 34181/34181 DIV@1151, L5 32799/32796, L9 32708/32707).
- Recompute (tmp/matrix-regate2/recompute2.py, written from TSV format,
  validated EXACT-24/24 against R1 cmp first): row-audit PASS; all 24
  medians/bands/verdicts/n match the script's cmp-matrix.txt EXACTLY.

## Gap ranking R2 (port vs Apple, n=70/70 in-process medians, p10-p90)

rank | cell | port med (band) | apple med (band) | port-vs-apple | n | verdict || R1 gap (R1#) | delta-pp
1 | text L9 dec | 259.61 (256.94-260.96) | 1552.80 (1524.39-1552.80) | -83.3% | 70/70 | SEP Apple || -83.4% (#3) | +0.1
2 | text L5 dec | 257.47 (255.62-259.07) | 1515.15 (1470.59-1533.74) | -83.0% | 70/70 | SEP Apple || -83.2% (#4) | +0.2
3 | text L1 dec | 252.53 (249.45-253.83) | 1404.49 (1388.89-1412.43) | -82.0% | 70/70 | SEP Apple || -82.2% (#5) | +0.2
4 | mixed L9 enc | 66.67 (63.63-67.24) | 296.91 (278.40-301.20) | -77.5% | 70/70 | SEP Apple || -78.7% (#6) | +1.2
5 | mixed L5 dec | 602.41 (558.04-628.14) | 2659.57 (2500.00-2717.39) | -77.3% | 70/70 | SEP Apple || -77.6% (#7) | +0.3
6 | mixed L1 dec | 589.62 (555.56-609.76) | 2450.98 (2314.81-2500.00) | -75.9% | 70/70 | SEP Apple || -76.4% (#9) | +0.5
7 | mixed L9 dec | 582.75 (538.79-600.96) | 2403.85 (2272.73-2450.98) | -75.8% | 70/70 | SEP Apple || -76.4% (#10) | +0.6
8 | text L9 enc | 55.28 (54.50-55.45) | 227.07 (224.40-228.52) | -75.7% | 70/70 | SEP Apple || -77.1% (#8) | +1.5
9 | mixed L1 enc | 114.05 (112.01-115.86) | 461.25 (441.70-466.42) | -75.3% | 70/70 | SEP Apple || -75.3% (#11) | -0.0
10 | text L1 enc | 91.54 (90.16-92.39) | 325.52 (322.58-326.37) | -71.9% | 70/70 | SEP Apple || -71.7% (#14) | -0.1
11 | mixed L5 enc | 103.26 (101.17-104.34) | 350.63 (342.37-356.13) | -70.5% | 70/70 | SEP Apple || -71.0% (#15) | +0.4
12 | mixed L0 enc | 257.47 (245.58-259.34) | 862.07 (856.16-862.07) | -70.1% | 70/70 | SEP Apple || -91.0% (#1) | +20.9
13 | text L5 enc | 83.28 (82.40-83.50) | 246.06 (243.43-247.28) | -66.2% | 70/70 | SEP Apple || -66.6% (#16) | +0.5
14 | text L0 enc | 354.01 (290.27-381.68) | 910.75 (842.00-1077.59) | -61.1% | 70/70 | SEP Apple || -86.1% (#2) | +25.0
15 | mixed L0 dec | 1225.49 (1146.79-1237.62) | 2314.81 (2272.73-2314.81) | -47.1% | 70/70 | SEP Apple || -73.8% (#12) | +26.7
16 | zeros L1 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | -42.9% | 70/70 | SEP Apple || -42.9% (#17) | -0.0
17 | zeros L5 enc | 2976.19 (2840.91-3125.00) | 5208.33 (4807.69-5208.33) | -42.9% | 70/70 | SEP Apple || -42.9% (#18) | -0.0
18 | text L0 dec | 1238.38 (1047.37-1295.34) | 2136.75 (1908.41-2475.25) | -42.0% | 70/70 | SEP Apple || -73.6% (#13) | +31.6
19 | zeros L0 enc | 1524.39 (1488.10-1524.39) | 1953.12 (1893.94-2016.13) | -22.0% | 70/70 | SEP Apple || -24.4% (#19) | +2.4
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (31250.00-62500.00) | +100.0% | 64/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2976.19-3125.00) | 905.80 (866.87-920.49) | +228.6% | 70/70 | SEP port || +219.0% (#21) | +9.5
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2840.91-5681.82) | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (3110.12-5738.64) | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

Verdicts: 23 SEPARATED, 1 OVERLAP — identical cell-by-cell to R1.
Zero SEP flips. zeros cells remain timer-floor artifacts (never quoted).

## Delta vs R1 (cell-by-cell)

- CLOSED (store-L0TRY ship, all 4 L0 cells):
  text L0 dec +31.6pp (-73.6 -> -42.0, port 563.06 -> 1238.38 = 2.20x);
  mixed L0 dec +26.7pp (-73.8 -> -47.1, port 606.80 -> 1225.49 = 2.02x);
  text L0 enc +25.0pp (-86.1 -> -61.1, port 121.09 -> 354.01 = 2.92x);
  mixed L0 enc +20.9pp (-91.0 -> -70.1, port 77.64 -> 257.47 = 3.32x).
- NUDGED (enc9a4 ship): text L9 enc +1.5pp (51.80 -> 55.28, +6.7%);
  mixed L9 enc +1.2pp (62.96 -> 66.67, +5.9%); L5 enc +0.4/+0.5pp.
- FLAT (decv2 ship, in-matrix decode): text L1/L5/L9 dec +0.1/+0.2/+0.2pp
  (port +1.1/+1.3/+1.5%); mixed dec +0.3/+0.5/+0.6pp (port +1.2/+2.1/+2.6%).
  No decode cell moved more than 0.6pp — decv2's win does not show at
  these corpus sizes/levels (consistent with its gate being unit-scoped).
- NOISE: text L1 enc -0.1pp, mixed L1 enc -0.0pp (flat within band jitter).
- NO REGRESSIONS beyond noise anywhere. No new SEP flips either way.

## Reading

- Top-5 gaps now (all SEP Apple): text L9 dec -83.3%, text L5 dec -83.0%,
  text L1 dec -82.0%, mixed L9 enc -77.5%, mixed L5 dec -77.3%.
- R1's top-2 (L0 enc cells) dropped to #12/#14; decode is now the entire
  top-3 and the next frontier (R3).
- Real cells (text/mixed enc L5/L9): port 55-114 vs Apple 227-461
  (-66% to -78%, SEPARATED). Decode gaps still -76% to -83%.

## Evidence

- tmp/matrix-regate2/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log, raw/ audit
  trail, oracle-now.bin) + recompute2.py + recompute-out.txt.
- R1 reference: main tmp/matrix-gate/ev/cmp-matrix.txt (parsed, not
  transcribed) + tmp/byteexact/LANE-MATRIX-GATE.md.

## Verdict: GO (no HALT condition; R2 ships confirmed in-matrix for
## store+enc9a4, decode flat, zero regressions)
