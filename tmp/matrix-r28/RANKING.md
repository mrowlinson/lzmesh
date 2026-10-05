# R28 RANKING (fresh SHIP-tip matrix n=70 + PGO reprice; d1 ship-effect; tL0e veto)

Tree: r27-land2 @fdd6327ba (SHIP tip: tL5d-d1 L0-ship; enc 3fec8aa3/dec 5a147a81).
Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0, pin taskpolicy-t0l0.
Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.
Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).
PGO EXACT 24/24 + PGO-UPLIFT 24/24 (shim). Drop-1 secondaries std (droprep1.py + verbatim cmp.py).

## R28 gap ranking (ship-tip port deficit first; R27 = pre-ship tip)

rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R27 gap (R27#) | delta-pp
1 | mixed L9 enc | 112.31 (107.55-113.96) | 296.21 (279.64-301.20) | 117.77 | 310.60 | -62.1% | 70/70 | SEP Apple || -62.2% (#1) | +0.1
2 | text L9 enc | 87.90 (85.00-88.16) | 226.86 (222.90-228.52) | 92.17 | 237.88 | -61.3% | 70/70 | SEP Apple || -61.3% (#2) | +0.0
3 | mixed L5 enc | 140.21 (137.17-141.88) | 350.14 (339.67-356.23) | 147.02 | 367.15 | -60.0% | 70/70 | SEP Apple || -60.1% (#3) | +0.1
4 | mixed L1 enc | 186.71 (180.64-188.54) | 461.25 (446.43-464.68) | 195.78 | 483.66 | -59.5% | 70/70 | SEP Apple || -59.4% (#4) | -0.1
5 | text L1 enc | 137.36 (132.69-138.35) | 323.21 (311.33-325.99) | 144.03 | 338.91 | -57.5% | 70/70 | SEP Apple || -57.7% (#5) | +0.2
6 | text L5 enc | 105.78 (102.31-106.25) | 245.82 (242.14-247.04) | 110.92 | 257.76 | -57.0% | 70/70 | SEP Apple || -57.0% (#6) | +0.0
7 | mixed L0 enc | 401.29 (381.92-411.18) | 862.07 (844.03-862.07) | 420.78 | 903.95 | -53.5% | 70/70 | SEP Apple || -53.7% (#7) | +0.2
8 | text L0 enc | 481.70 (396.07-489.24) | 1018.44 (871.08-1082.25) | 505.10 | 1067.91 | -52.7% | 70/70 | SEP Apple || -50.0% (#9) | -2.7
9 | mixed L1 dec | 1269.07 (1116.07-1358.70) | 2450.98 (2314.81-2500.00) | 1330.72 | 2570.04 | -48.2% | 70/70 | SEP Apple || -51.7% (#8) | +3.5
10 | text L9 dec | 865.05 (838.65-874.13) | 1543.21 (1505.12-1552.80) | 907.07 | 1618.17 | -43.9% | 70/70 | SEP Apple || -46.4% (#10) | +2.5
11 | zeros L1 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5681.82) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -40.0% (#16) | -2.9
12 | zeros L5 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5681.82) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#13) | +0.0
13 | text L5 dec | 865.05 (833.33-874.13) | 1506.02 (1461.99-1533.74) | 907.07 | 1579.18 | -42.6% | 70/70 | SEP Apple || -45.4% (#12) | +2.8
14 | text L1 dec | 875.66 (835.84-893.18) | 1404.49 (1320.68-1412.43) | 918.20 | 1472.71 | -37.7% | 70/70 | SEP Apple || -41.2% (#14) | +3.5
15 | mixed L5 dec | 1666.67 (1388.89-1814.26) | 2659.57 (2500.00-2717.39) | 1747.63 | 2788.76 | -37.3% | 70/70 | SEP Apple || -39.7% (#17) | +2.4
16 | mixed L9 dec | 1533.80 (1262.63-1644.74) | 2403.85 (2272.73-2450.98) | 1608.31 | 2520.62 | -36.2% | 70/70 | SEP Apple || -39.2% (#18) | +3.0
17 | mixed L0 dec | 1506.02 (1373.63-1506.02) | 2314.81 (2268.67-2314.81) | 1579.18 | 2427.25 | -34.9% | 70/70 | SEP Apple || -45.5% (#11) | +10.6
18 | text L0 dec | 1552.80 (1373.63-1582.28) | 2304.20 (1984.13-2475.25) | 1628.23 | 2416.13 | -32.6% | 70/70 | SEP Apple || -40.5% (#15) | +7.9
19 | zeros L0 enc | 1524.39 (1453.49-1524.39) | 1953.12 (1838.24-2016.13) | 1598.44 | 2047.99 | -22.0% | 70/70 | SEP Apple || -23.2% (#19) | +1.2
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (31250.00-62500.00) | 65536.00 | 32768.00 | +100.0% | 61/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2840.91-3125.00) | 919.12 (880.28-976.56) | 3120.76 | 963.77 | +223.8% | 70/70 | SEP port || +223.8% (#21) | +0.0
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5738.64) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (3125.00-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

Top-6 enc rank order IDENTICAL to R27 (mL9e/tL9e/mL5e/mL1e/tL1e/tL5e; deltas +0.1/+0.0/+0.1/-0.1/+0.2/+0.0).

## SHIP-CONFIRM (tL5d-d1) + R23-ship re-base + HOLD reconfirm (V0/union)

rel% = (R28port-shipref)/shipref x100; gap-share pp = (R28port-shipref)/R28apple x100.
SHIP-CONFIRM = R28 tip/PGO legs inside ship-arm opt bands (gate-r27tL5d.log n=35).
- text L0 dec (SHIP flagship, R27 +20.1 vehicle-d1-PGO): tip 1552.80 (1373.63-1582.28) vs ship-opt 1572.33 (1515.15-1582.28): median INSIDE, rel -1.2%, gap-share -0.8pp (apple 2304.20). PGO base 1582.28 (= band-hi, boundary) + PGO opt 1572.33 (= median EXACT). CONFIRMED.
- mixed L0 dec (co-flagship, R27 +17.9): tip 1506.02 (1373.63-1506.02) vs ship-opt 1488.10 (1470.59-1506.02): median AT band-hi (boundary), rel +1.2%, gap-share +0.8pp (apple 2314.81). PGO base 1506.02 (boundary) + PGO opt 1488.10 (median EXACT). CONFIRMED.
- text L9 dec (R23 D1P4 ship, code in tip since R23): tip 865.05 (838.65-874.13) vs R27 827.81 (801.28-836.12): bands DISJOINT (+4.5%, +2.4pp) — d1 shared-path effect. code present (tree pins); value RE-BASED to 865.05 (new null). same class: tL5d RE-BASED 865.05 (bands touch at 833.33; +4.5%, +2.5pp).
- mixed L9 enc (V0-warmed HOLD flagship): R28 112.31 (107.55-113.96) vs R27 112.31 (107.09-113.96): median EXACT, rel +0.0%, gap-share +0.0pp, inside+overlap. RECONFIRM. banked V0-warmed 119.39 (117.48-120.33, +4.7 SEP n=35) above tip band: HOLD stands.
- union HOLD: no banked TIMING (bytes-gated only; prescreen deferred to R28 per DROP-r27-flex1-union2). bytes-basis intact (enc 3fec8aa3 unchanged + DIV-md5 5d68b09c stable + 24/24 tip-vs-union IDENT banked). N/A-timing, mL9 rebuts if read differs.
- L5-neutrality: RE-BASED on ship tip (tL5d 865.05 / mL5d 1666.67 new nulls; enc legs tL5e -0.0% / mL5e -0.3% UNMOVED). 9-round pre-ship neutrality held; ship moves L5d by construction (shared dec path).

## R27-tip stability (R28 ship-tip port vs R27 pre-ship tip port)

Src delta EXISTS (dec ship): movement EXPECTED on dec cells. 8/8 mixed/text dec cells moved UP (+4.0% to +22.0%), 0 down — systematic ship effect, not noise (enc noise band ±0.8%).

- mixed L0 enc: R28 401.29 (381.92-411.18) vs R27 399.36 (382.26-403.23): rel +0.5%. UNMOVED.
- mixed L0 dec: R28 1506.02 (1373.63-1506.02) vs R27 1262.63 (1190.48-1275.51): rel +19.3%, gap-share +10.5pp. SHIP-MOVED (flagship; bands disjoint).
- mixed L1 enc: R28 186.71 (180.64-188.54) vs R27 187.41 (181.40-189.68): rel -0.4%. UNMOVED.
- mixed L1 dec: R28 1269.07 (1116.07-1358.70) vs R27 1184.86 (1059.32-1275.51): rel +7.1%, gap-share +3.4pp. SHIP-MOVED (directional; inside+overlap on wide bands).
- mixed L5 enc: R28 140.21 (137.17-141.88) vs R27 140.61 (138.57-141.88): rel -0.3%. UNMOVED.
- mixed L5 dec: R28 1666.67 (1388.89-1814.26) vs R27 1602.56 (1370.67-1760.56): rel +4.0%, gap-share +2.4pp. SHIP-MOVED (directional; inside+overlap).
- mixed L9 enc: R28 112.31 (107.55-113.96) vs R27 112.31 (107.09-113.96): rel +0.0%. UNMOVED.
- mixed L9 dec: R28 1533.80 (1262.63-1644.74) vs R27 1462.04 (1224.30-1562.50): rel +4.9%, gap-share +3.0pp. SHIP-MOVED (directional; inside+overlap).
- text L0 enc: R28 481.70 (396.07-489.24) vs R27 485.44 (392.96-488.28): rel -0.8%. UNMOVED.
- text L0 dec: R28 1552.80 (1373.63-1582.28) vs R27 1272.27 (1093.23-1316.49): rel +22.0%, gap-share +12.2pp. SHIP-MOVED (flagship; bands disjoint).
- text L1 enc: R28 137.36 (132.69-138.35) vs R27 137.36 (136.00-138.20): rel +0.0%. UNMOVED.
- text L1 dec: R28 875.66 (835.84-893.18) vs R27 830.56 (796.18-839.21): rel +5.4%, gap-share +3.2pp. SHIP-MOVED (median outside, bands overlap).
- text L5 enc: R28 105.78 (102.31-106.25) vs R27 105.80 (104.64-106.29): rel -0.0%. UNMOVED.
- text L5 dec: R28 865.05 (833.33-874.13) vs R27 827.81 (801.28-833.33): rel +4.5%, gap-share +2.5pp. SHIP-MOVED (median outside; bands touch at 833.33).
- text L9 enc: R28 87.90 (85.00-88.16) vs R27 87.81 (86.53-88.28): rel +0.1%. UNMOVED.
- text L9 dec: R28 865.05 (838.65-874.13) vs R27 827.81 (801.28-836.12): rel +4.5%, gap-share +2.4pp. SHIP-MOVED (bands disjoint).
- zeros L0 enc: R28 1524.39 (1453.49-1524.39) vs R27 1524.39 (1488.10-1524.39): rel +0.0%. UNMOVED.
- zeros L0 dec: R28 62500.00 (62500.00-62500.00) vs R27 62500.00 (62500.00-62500.00): rel +0.0%. UNMOVED.
- zeros L1 enc: R28 2976.19 (2976.19-3125.00) vs R27 3125.00 (2976.19-3125.00): rel -4.8% MEDIAN-QUANTIZATION-MIRROR (band identical, inside+overlap; R27 noted +5.0% up). UNMOVED.
- zeros L1 dec: R28 31250.00 (31250.00-62500.00) vs R27 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L5 enc: R28 2976.19 (2976.19-3125.00) vs R27 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L5 dec: R28 31250.00 (31250.00-62500.00) vs R27 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L9 enc: R28 2976.19 (2840.91-3125.00) vs R27 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L9 dec: R28 31250.00 (31250.00-62500.00) vs R27 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.

NOISE (disclosed, port UNMOVED): tL0e gap -2.7pp APPLE-SIDE (apple 971.25->1018.44 +4.9%, port -0.8% inside+overlap); zL1e gap -2.9pp = quantization mirror above (port band identical); zL0e +1.2pp (apple 1984.63->1953.12); run8 load 2.03 noted, 0 suspect flags.
Verdict pattern: 23 SEP / 1 OV, same OV cell (zeros L0 dec n=61/70; R27 n=64/70), same 19-Apple-faster / 4-port-faster split. Zero flips.

## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || R27 uplift | R27 v
mixed L0 enc | 403.23 (383.44-407.17) | 389.41 (375.38-393.08) | -3.4% | 70/70 | OVERLAP || -2.8% | OVERLAP
mixed L0 dec | 1506.02 (1470.59-1506.02) | 1488.10 (1468.88-1506.02) | -1.2% | 70/70 | OVERLAP || -1.0% | OVERLAP
mixed L1 enc | 187.41 (183.28-188.54) | 197.01 (190.23-198.41) | +5.1% | 70/70 | SEPARATED(opt faster) || +4.5% | OVERLAP
mixed L1 dec | 1288.66 (1116.07-1358.70) | 1275.51 (1116.07-1329.79) | -1.0% | 70/70 | OVERLAP || +6.0% | OVERLAP
mixed L5 enc | 140.92 (139.20-141.88) | 148.46 (144.49-149.54) | +5.3% | 70/70 | SEPARATED(opt faster) || +5.4% | SEPARATED
mixed L5 dec | 1666.67 (1453.49-1811.59) | 1785.71 (1488.10-1923.08) | +7.1% | 70/70 | OVERLAP || +10.0% | OVERLAP
mixed L9 enc | 113.07 (107.01-114.57) | 118.04 (114.16-119.50) | +4.4% | 70/70 | OVERLAP || +3.8% | OVERLAP
mixed L9 dec | 1552.85 (1358.70-1644.74) | 1623.38 (1404.49-1736.11) | +4.5% | 70/70 | OVERLAP || +7.7% | OVERLAP
text L0 enc | 488.28 (482.53-489.43) | 477.10 (468.96-479.85) | -2.3% | 70/70 | SEPARATED(opt slower) || -1.4% | OVERLAP
text L0 dec | 1582.28 (1532.81-1582.28) | 1572.33 (1523.47-1582.28) | -0.6% | 70/70 | OVERLAP || -0.5% | OVERLAP
text L1 enc | 137.85 (135.80-138.20) | 151.93 (149.24-152.53) | +10.2% | 70/70 | SEPARATED(opt faster) || +10.2% | SEPARATED
text L1 dec | 880.28 (838.93-892.86) | 896.06 (847.17-912.41) | +1.8% | 70/70 | OVERLAP || +4.5% | OVERLAP
text L5 enc | 105.89 (105.12-106.25) | 110.84 (110.22-111.37) | +4.7% | 70/70 | SEPARATED(opt faster) || +4.8% | SEPARATED
text L5 dec | 868.06 (836.12-874.13) | 919.12 (865.05-932.84) | +5.9% | 70/70 | OVERLAP || +9.2% | SEPARATED
text L9 enc | 88.03 (87.29-88.34) | 91.36 (90.54-91.71) | +3.8% | 70/70 | SEPARATED(opt faster) || +3.8% | SEPARATED
text L9 dec | 859.11 (838.93-877.19) | 912.41 (871.08-932.84) | +6.2% | 70/70 | OVERLAP || +7.7% | SEPARATED
zeros L0 enc | 1524.39 (1488.10-1524.39) | 1524.39 (1520.76-1524.39) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 68/65 | OVERLAP || +0.0% | OVERLAP
zeros L1 enc | 2976.19 (2962.66-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L5 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP

## PGO under extended-warmup rule (drop-1 secondary, n=60, droprep1.py + verbatim cmp.py)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || std-rig uplift | std v
mixed L0 enc | 403.23 (396.70-407.30) | 390.02 (385.68-393.21) | -3.3% | 60/60 | SEPARATED(opt slower) || -3.4 | OVERLAP
mixed L0 dec | 1506.02 (1488.10-1506.02) | 1488.10 (1488.10-1506.02) | -1.2% | 60/60 | OVERLAP || -1.2 | OVERLAP
mixed L1 enc | 187.69 (185.43-188.54) | 197.47 (194.10-198.41) | +5.2% | 60/60 | SEPARATED(opt faster) || +5.1 | SEPARATED(opt faster)
mixed L1 dec | 1288.66 (1168.22-1358.70) | 1282.08 (1178.14-1331.22) | -0.5% | 60/60 | OVERLAP || -1.0 | OVERLAP
mixed L5 enc | 141.08 (139.98-141.88) | 148.63 (146.18-149.70) | +5.4% | 60/60 | SEPARATED(opt faster) || +5.3 | SEPARATED(opt faster)
mixed L5 dec | 1689.19 (1524.39-1811.59) | 1824.91 (1582.28-1923.08) | +8.0% | 60/60 | OVERLAP || +7.1 | OVERLAP
mixed L9 enc | 113.43 (109.73-114.57) | 118.48 (116.70-119.50) | +4.5% | 60/60 | SEPARATED(opt faster) || +4.4 | OVERLAP
mixed L9 dec | 1572.39 (1404.49-1644.74) | 1666.67 (1470.59-1738.56) | +6.0% | 60/60 | OVERLAP || +4.5 | OVERLAP
text L0 enc | 488.28 (485.44-491.16) | 477.56 (471.43-479.85) | -2.2% | 60/60 | SEPARATED(opt slower) || -2.3 | SEPARATED(opt slower)
text L0 dec | 1582.28 (1532.81-1582.28) | 1572.33 (1523.47-1582.28) | -0.6% | 60/60 | OVERLAP || -0.6 | OVERLAP
text L1 enc | 137.89 (137.36-138.21) | 152.07 (151.23-152.53) | +10.3% | 60/60 | SEPARATED(opt faster) || +10.2 | SEPARATED(opt faster)
text L1 dec | 883.39 (865.05-892.86) | 899.28 (869.30-912.74) | +1.8% | 60/60 | OVERLAP || +1.8 | OVERLAP
text L5 enc | 105.95 (105.53-106.25) | 110.89 (110.42-111.46) | +4.7% | 60/60 | SEPARATED(opt faster) || +4.8 | SEPARATED(opt faster)
text L5 dec | 871.08 (853.24-874.13) | 922.51 (883.39-932.84) | +5.9% | 60/60 | SEPARATED(opt faster) || +5.9 | OVERLAP
text L9 enc | 88.12 (87.78-88.34) | 91.41 (90.77-91.74) | +3.7% | 60/60 | SEPARATED(opt faster) || +3.8 | SEPARATED(opt faster)
text L9 dec | 866.55 (841.75-877.19) | 922.51 (874.13-932.84) | +6.5% | 60/60 | OVERLAP || +6.2 | OVERLAP
zeros L0 enc | 1524.39 (1488.10-1524.39) | 1524.39 (1520.76-1524.39) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 58/55 | OVERLAP || +0.0 | OVERLAP
zeros L1 enc | 2976.19 (2962.66-3125.00) | 3125.00 (2976.19-3125.00) | +5.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L5 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP

PGO verdicts: 6 SEPARATED, 18 OVERLAP (R27: 6/18, composition flipped).
- tL0e SEP-SLOWER -2.3 (was OV -1.4): PRIMARY-VETO per RULING-L0-DROP1-ENCODE rule 2 (memo PRELIM-confirmed; FORMAL pending). both rigs (drop-1 SEP -2.2), pack-level 9/10 (run9 opt 446.43 drag; SEP stands ex-run9), gap 2.68, trend R24 -1.0 -> R26 -1.3 -> R27 -1.4 -> R28 -2.3. matrix 0-slower streak ENDS at 18. every R28 PGO-stack variant tL0e-veto-bound.
- mL0e: std OV -3.4, drop-1-only SEP-SLOWER -3.3: rule-1 flagged LIMITATION (memo PRELIM-confirmed; deepening watch R29). pack-level, no single driver; lean deepened -2.7->-3.4.
- mL5e SEP +5.3 STANDS (was +5.4): tripwire (i) tripped (drop-1 SEP +5.4 agrees) -> reviewed: pack 10/10 (opt 148.28-148.81, base clean), T3 CLEAN (run5 148.28 pack, run7 148.81 pack; counters stay 2/3 + 1/3), gap 2.61 (was 1.46). memo PRELIM-concurred; mL9-t4watch1 independently concurs.
- tL5d SEP +9.2 -> OV +5.9 + tL9d SEP +7.7 -> OV +6.2: SHIP-EXPLAINED (code legs 827.81->868.06 == banked-d1 EXACT incl band / +3.8% disjoint). mL1e OV +4.5 -> SEP +5.1: REPRICE (R27 drop-1 already SEP +4.2 = signal). disclosure-only (memo PRELIM-concurred).
- tL1e +10.2 / tL5e +4.7 / tL9e +3.8 SEP (stable). L0d PGO ~0 16th round (tL0d -0.6 / mL0d -1.2 OV). mixed-dec PGO uplifts shrank (ship code rose): mL1d +6.0->-1.0 / mL5d +10.0->+7.1 / mL9d +7.7->+4.5 / tL1d +4.5->+1.8 (all OV both waves).
- PGO drop-1: 9/15 (std 6 + tL5d SEP +5.9 + mL9e SEP +4.5 + mL0e SEP-slower -3.3). Matrix drop-1: 23/1, 0 flips (zL0d n=51/60).

## Drop-1 secondaries + plateau

- Matrix drop-1 uniformity: 0 flips (23/1 both ways, same zL0d floor n=51/60).
- Plateau re-derived per tip (standing): mL9e opt rep-ramp 113.84 117.65 118.60 116.60 119.16 119.27 119.33, top-2 avg 119.30 (~119.3; R27 119.02, R26 119.31, R25 119.53). base tops ~114.34. mechanism intact on ship tip.

## pp conventions (R28 apple anchors)

mL9e 296.21 / tL9e 226.86 / mL1e 461.25 / mL5e 350.14 / tL9d 1543.21 / tL5d 1506.02 / tL0d 2304.20 / mL0d 2314.81.
SHIP-CONFIRM tL0d: rel -1.2% + gap-share -0.8pp. SHIP-CONFIRM mL0d: rel +1.2% + gap-share +0.8pp.
HOLD V0: rel +0.0% + gap-share +0.0pp (median EXACT).
