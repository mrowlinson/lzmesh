# LANE-MATRIX-GATE (Round 1 phase B: honest-chart Air run)

- Base: lanes/matrix-harness @ 9e3abf85 (verified, no drift). lane-4 has since
  advanced to b86a6403 (P30 ship); this run measures HARNESS-tip code only
  (enc md5 2771cff6, dec md5 84c00b6b = P29-shipped bytes). P30 delta folds
  into Round-2 baselines.
- Branch: lanes/matrix-gate (from 9e3abf85). No port/ functional edits.
  Script port/bench/air/air_matrix.sh run UNTOUCHED on MacBookAir via
  easy-ssh submit (pid 72106), job exit 0.
- Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0. load1 1.01-1.35 throughout.

## Gates (all PASS — GO)

- SLOT-OK; TREE-PIN-OK (enc+dec md5 match); CORPUS-PIN-OK (3/3 sizes+sha).
- BUILD-MATRIX-OK rc=0 warnings=0; BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (vecs=24 sha=1e627ce5...); local recheck
  oracle-now.bin == oracle-air.pinned (md5 cc1e7e4b, 4530 B) PASS.
- quiet-wait try-0 pass (load1=1.05); matrix rc=0; 10/10 runs rows=168/168
  both sides; pin uniform taskpolicy-t0l0; void-flags=0; EGATED=0.
- Bytes: IDENT=9 DIV=3 X-OK=12 XB=0 on ALL 10 runs (== smoke 9/3 + X-OK 12).
  DIVs byte-identical x10: mixed L1 34181/34181 DIV@1151, L5 32799/32796,
  L9 32708/32707 (P29-known, X-OK).
- Recompute (tmp/matrix-gate/recompute.py, written from TSV format, not cmp.py):
  row-audit PASS (168/run/side raw); all 24 medians/bands/verdicts/n match
  the script's cmp-matrix.txt EXACTLY (uplift sign flips: cmp quotes
  apple-over-port, table below quotes port-vs-apple).

## Gap ranking (port vs Apple, n=70/70 in-process medians, p10-p90 bands)

rank | cell | port med (band) | apple med (band) | port-vs-apple | n | verdict
1 | mixed L0 enc | 77.64 (76.62-77.93) | 862.07 (856.16-862.67) | -91.0% | 70/70 | SEP Apple
2 | text L0 enc | 121.09 (96.19-123.15) | 874.13 (859.38-1082.25) | -86.1% | 70/70 | SEP Apple
3 | text L9 dec | 255.89 (254.04-258.00) | 1543.21 (1506.02-1553.77) | -83.4% | 70/70 | SEP Apple
4 | text L5 dec | 254.19 (252.25-256.15) | 1515.15 (1470.59-1533.74) | -83.2% | 70/70 | SEP Apple
5 | text L1 dec | 249.75 (246.04-251.26) | 1404.49 (1353.03-1412.43) | -82.2% | 70/70 | SEP Apple
6 | mixed L9 enc | 62.96 (60.13-63.61) | 296.21 (279.52-301.20) | -78.7% | 70/70 | SEP Apple
7 | mixed L5 dec | 595.24 (552.85-618.81) | 2659.57 (2500.00-2659.57) | -77.6% | 70/70 | SEP Apple
8 | text L9 enc | 51.80 (49.20-52.06) | 226.65 (217.51-228.33) | -77.1% | 70/70 | SEP Apple
9 | mixed L1 dec | 577.37 (541.13-598.09) | 2450.98 (2314.81-2455.88) | -76.4% | 70/70 | SEP Apple
10 | mixed L9 dec | 568.18 (524.99-587.13) | 2403.85 (2272.73-2450.98) | -76.4% | 70/70 | SEP Apple
11 | mixed L1 enc | 114.10 (110.97-115.63) | 461.25 (451.26-464.86) | -75.3% | 70/70 | SEP Apple
12 | mixed L0 dec | 606.80 (581.40-609.76) | 2314.81 (2272.73-2314.81) | -73.8% | 70/70 | SEP Apple
13 | text L0 dec | 563.06 (512.19-565.61) | 2136.75 (1941.64-2475.25) | -73.6% | 70/70 | SEP Apple
14 | text L1 enc | 91.78 (90.44-92.63) | 324.68 (314.05-326.37) | -71.7% | 70/70 | SEP Apple
15 | mixed L5 enc | 101.71 (98.47-102.88) | 350.14 (342.47-355.11) | -71.0% | 70/70 | SEP Apple
16 | text L5 enc | 81.99 (79.90-82.32) | 245.58 (241.87-247.04) | -66.6% | 70/70 | SEP Apple
17 | zeros L1 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | -42.9% | 70/70 | SEP Apple
18 | zeros L5 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | -42.9% | 70/70 | SEP Apple
19 | zeros L0 enc | 1524.39 (1488.10-1524.39) | 2016.13 (1893.94-2016.13) | -24.4% | 70/70 | SEP Apple
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (31250.00-62500.00) | +100.0% | 63/70 | OVERLAP
21 | zeros L9 enc | 2976.19 (2976.19-3125.00) | 932.84 (892.86-946.97) | +219.0% | 70/70 | SEP port
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | +450.0% | 70/70 | SEP port
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-6250.00) | +450.0% | 70/70 | SEP port
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (3125.00-5681.82) | +450.0% | 70/70 | SEP port

Verdicts: 23 SEPARATED, 1 OVERLAP (zeros L0 dec, n=63/70 — 7 port ns==0
timer-floor skips; floor cell, never quoted).

## Reading

- Top-5 gaps (all SEPARATED, Apple faster): mixed L0 enc -91.0%, text L0 enc
  -86.1%, text L9 dec -83.4%, text L5 dec -83.2%, text L1 dec -82.2%.
- Real cells (text/mixed enc L5/L9): port 51-114 MiB/s vs Apple 226-461
  (-66% to -79%, SEPARATED). Decode gaps wider (-73% to -83%).
- Zeros cells are timer-floor artifacts (quantized 31250/62500 bands, ns==0
  skips); port-ahead zeros verdicts are NOT claims.
- Honest-chart delta vs smoke: same verdict shape (23/1), but Air bands are
  tight (quiet box) where smoke bands sprawled (load1 52-60).

## Cosmetic (non-gate) notes

- air_matrix.sh bytes-summary line uses `paste -sd+`, which BSD paste rejects
  (usage error in job log); IDENT total recomputed locally instead: 90
  (= 9/run x 10). The script's "want 120" annotation is stale (120 = X-OK
  total, 12/run x 10). No gate impact; script ran untouched per protocol.
- Evidence: tmp/matrix-gate/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log, raw/ audit
  trail, oracle-now.bin) + recompute.py + recompute-out.txt.

## Verdict: GO (no HALT condition; all gates green, bytes match smoke)
