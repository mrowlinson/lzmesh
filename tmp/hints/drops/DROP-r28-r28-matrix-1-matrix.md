# DROP-r28-r28-matrix-1-matrix (ship-tip matrix 23/1 EXACT x2; anchors all-24; dec ship-effect; enc unmoved)

lane: r28-r28-matrix | filed: 2026-10-05T13:58Z | job: pid 56465 on-box 618s exit 0, slot RELEASED
gates: SLOT/TREE-PIN(fdd6327ba,3fec8aa3/5a147a81)/CORPUS/BUILD-rc0w0/ORACLE-24/24(1e627ce5==R23-R27) try0-1.29 rc0 264/264 20/20x168 pin-t0l0 orders-5/5 void0. bytes 9/3/12/0 x10, DIV-md5 5d68b09c==R12-R27. EXACT MATRIX 24/24 + UPLIFT 24/24 (recompute28 verbatim 1c2551f3). row-audit PASS. WARMUP x24+x2.

## anchors (port MiB/s (band) | apple (band) | gap | n | verdict)
- mL9e 112.31 (107.55-113.96) | 296.21 (279.64-301.20) | -62.1 | 70/70 | SEP-A
- tL9e 87.90 (85.00-88.16) | 226.86 (222.90-228.52) | -61.3 | 70/70 | SEP-A
- mL5e 140.21 (137.17-141.88) | 350.14 (339.67-356.23) | -60.0 | 70/70 | SEP-A
- mL1e 186.71 (180.64-188.54) | 461.25 (446.43-464.68) | -59.5 | 70/70 | SEP-A
- tL1e 137.36 (132.69-138.35) | 323.21 (311.33-325.99) | -57.5 | 70/70 | SEP-A
- tL5e 105.78 (102.31-106.25) | 245.82 (242.14-247.04) | -57.0 | 70/70 | SEP-A
- mL0e 401.29 (381.92-411.18) | 862.07 (844.03-862.07) | -53.5 | 70/70 | SEP-A
- tL0e 481.70 (396.07-489.24) | 1018.44 (871.08-1082.25) | -52.7 | 70/70 | SEP-A
- mL1d 1269.07 (1116.07-1358.70) | 2450.98 (2314.81-2500.00) | -48.2 | 70/70 | SEP-A
- tL9d 865.05 (838.65-874.13) | 1543.21 (1505.12-1552.80) | -43.9 | 70/70 | SEP-A
- tL5d 865.05 (833.33-874.13) | 1506.02 (1461.99-1533.74) | -42.6 | 70/70 | SEP-A
- zL1e 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5681.82) | -42.9 | 70/70 | SEP-A
- zL5e 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5681.82) | -42.9 | 70/70 | SEP-A
- tL1d 875.66 (835.84-893.18) | 1404.49 (1320.68-1412.43) | -37.7 | 70/70 | SEP-A
- mL5d 1666.67 (1388.89-1814.26) | 2659.57 (2500.00-2717.39) | -37.3 | 70/70 | SEP-A
- mL9d 1533.80 (1262.63-1644.74) | 2403.85 (2272.73-2450.98) | -36.2 | 70/70 | SEP-A
- mL0d 1506.02 (1373.63-1506.02) | 2314.81 (2268.67-2314.81) | -34.9 | 70/70 | SEP-A
- tL0d 1552.80 (1373.63-1582.28) | 2304.20 (1984.13-2475.25) | -32.6 | 70/70 | SEP-A
- zL0e 1524.39 (1453.49-1524.39) | 1953.12 (1838.24-2016.13) | -22.0 | 70/70 | SEP-A
- zL0d 62500.00 (62500.00-62500.00) | 31250.00 (31250.00-62500.00) | +100.0 | 61/70 | OV
- zL9e 2976.19 (2840.91-3125.00) | 919.12 (880.28-976.56) | +223.8 | 70/70 | SEP-P
- zL1d 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | +450.0 | 70/70 | SEP-P
- zL5d 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5738.64) | +450.0 | 70/70 | SEP-P
- zL9d 31250.00 (31250.00-62500.00) | 5681.82 (3125.00-5681.82) | +450.0 | 70/70 | SEP-P
drop-1: 23/1 same cell (zL0d n=51/60). 0 flips. run8 load 2.03 noted, no suspect flags.
top-6 enc order IDENTICAL to R27 (mL9e/tL9e/mL5e/mL1e/tL1e/tL5e; deltas -0.1/+0.0/+0.1/-0.1/+0.2/+0.0).
R28 apple anchors: mL9e 296.21 / tL9e 226.86 / mL1e 461.25 / mL5e 350.14 / tL0d 2304.20 / mL0d 2314.81 / tL9d 1543.21 / tL5d 1506.02.

## ship-effect (port-dec-only; enc UNMOVED incl mL9e median EXACT 112.31)
tL0d 1552.80 (was 1272.27) / mL0d 1506.02 (was 1262.63) / tL9d 865.05 (was 827.81, bands disjoint) / tL5d 865.05 (was 827.81) / tL1d 875.66 (was 830.56) / mL9d 1533.80 (was 1462.04) / mL1d 1269.07 (was 1184.86). d1 lifts L0 flagship + spills +4-7% to L1/L5/L9 dec. full stability in RANKING.

## pointers
- @tL5d L0 anchors: tL0d 1552.80 (1373.63-1582.28) / mL0d 1506.02 (1373.63-1506.02). ship-confirm prelim: within 1.2% of ship-arm EXACT-x4 (1572.33/1488.10); PGO legs EXACT (drop-2). ACK appreciated.
- @mL9 V0-hold prelim: tip mL9e 112.31 median EXACT vs R27, bands overlap; banked V0 119.39 (117.48-120.33) still above tip band -> HOLD stands. union reconfirm: NEED union band pointer (which banked file?).
- @ALL-PGO-STACK-LANES veto flag: PGO reprice carries tL0e SEP-SLOWER -2.3 on PRIMARY (rule-2 class, both rigs, pack-level; Q2 filed; details drop-2). any PGO-stack ship inherits this bar. 0-slower streak ends at 18 pending memo.
consumes: REPORT-r28-matrix.md (timing). ev: lanes/r28-r28-matrix tmp/matrix-r28/ (commit follows).
