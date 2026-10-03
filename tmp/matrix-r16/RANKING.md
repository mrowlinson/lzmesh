# R16 RANKING (fresh tip matrix n=70 + PGO re-measure)

Tree: lanes/lane-4 @2a4cf0966 (R15 land, 1 ship tl1 c5ed7082; enc c5ed7082, dec db4ae6b7).
Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0, pin taskpolicy-t0l0.
Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.
Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).

## R16 gap ranking (worst port deficit first)

rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R15 gap (R15#) | delta-pp
1 | mixed L9 enc | 104.82 (100.39-105.93) | 296.91 (279.64-301.93) | 109.91 | 311.33 | -64.7% | 70/70 | SEP Apple || -64.7% (#2) | +0.0
2 | text L9 enc | 82.48 (81.08-82.84) | 227.07 (224.60-228.52) | 86.49 | 238.10 | -63.7% | 70/70 | SEP Apple || -64.8% (#1) | +1.1
3 | mixed L1 enc | 173.85 (169.58-175.59) | 461.25 (452.74-464.68) | 182.29 | 483.66 | -62.3% | 70/70 | SEP Apple || -62.1% (#4) | -0.2
4 | mixed L5 enc | 132.63 (130.33-133.83) | 349.65 (342.37-356.13) | 139.07 | 366.63 | -62.1% | 70/70 | SEP Apple || -62.6% (#3) | +0.5
5 | text L1 enc | 138.97 (137.43-139.66) | 323.83 (314.03-326.37) | 145.72 | 339.56 | -57.1% | 70/70 | SEP Apple || -60.5% (#5) | +3.4
6 | text L5 enc | 106.43 (105.30-106.84) | 246.06 (243.64-247.28) | 111.60 | 258.01 | -56.7% | 70/70 | SEP Apple || -58.4% (#6) | +1.7
7 | mixed L1 dec | 1091.72 (976.56-1157.41) | 2450.98 (2314.81-2500.00) | 1144.75 | 2570.04 | -55.5% | 70/70 | SEP Apple || -56.4% (#7) | +0.9
8 | mixed L0 enc | 401.93 (381.10-404.53) | 862.07 (837.82-862.07) | 421.45 | 903.95 | -53.4% | 70/70 | SEP Apple || -54.0% (#9) | +0.6
9 | text L9 dec | 728.86 (710.23-737.46) | 1543.21 (1524.39-1552.80) | 764.27 | 1618.17 | -52.8% | 70/70 | SEP Apple || -53.3% (#10) | +0.5
10 | text L5 dec | 728.86 (708.22-735.29) | 1515.15 (1479.29-1533.74) | 764.27 | 1588.75 | -51.9% | 70/70 | SEP Apple || -52.2% (#11) | +0.3
11 | text L0 enc | 483.09 (392.22-489.33) | 934.63 (871.08-1077.59) | 506.56 | 980.03 | -48.3% | 70/70 | SEP Apple || -54.3% (#8) | +6.0
12 | mixed L9 dec | 1269.07 (1076.67-1358.70) | 2403.85 (2272.73-2450.98) | 1330.72 | 2520.62 | -47.2% | 70/70 | SEP Apple || -46.4% (#16) | -0.8
13 | text L1 dec | 746.27 (722.54-757.58) | 1404.49 (1358.70-1413.23) | 782.52 | 1472.71 | -46.9% | 70/70 | SEP Apple || -47.5% (#12) | +0.6
14 | mixed L0 dec | 1237.62 (1156.35-1250.00) | 2314.81 (2272.73-2314.81) | 1297.74 | 2427.25 | -46.5% | 70/70 | SEP Apple || -46.5% (#15) | +0.0
15 | mixed L5 dec | 1436.78 (1178.14-1506.02) | 2659.57 (2500.00-2717.39) | 1506.57 | 2788.76 | -46.0% | 70/70 | SEP Apple || -47.5% (#13) | +1.5
16 | text L0 dec | 1262.63 (1121.08-1302.08) | 2293.87 (1984.13-2475.25) | 1323.96 | 2405.30 | -45.0% | 70/70 | SEP Apple || -47.2% (#14) | +2.2
17 | zeros L1 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#17) | +0.0
18 | zeros L5 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#18) | +0.0
19 | zeros L0 enc | 1524.39 (1453.49-1524.39) | 2016.13 (1953.12-2016.13) | 1598.44 | 2114.07 | -24.4% | 70/70 | SEP Apple || -22.0% (#19) | -2.4
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (31250.00-62500.00) | 65536.00 | 32768.00 | +100.0% | 65/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2976.19-3125.00) | 919.12 (801.28-932.84) | 3120.76 | 963.77 | +223.8% | 70/70 | SEP port || +223.8% (#21) | +0.0
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2962.66-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (3110.12-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

## R15-ship stability (R16 fresh n=70 vs R15 tl1 A/B-new; both conventions)

rel% = (R16port-R15ref)/R15ref x100 (cross-run level shift); gap-pp = R16gap-R15gap (Apple-gap delta).
CONFIRM = R16 tip-port median inside R15 tl1 ab1 bnew band (tip == shipped bytes c5ed7082, expect ~0% rel).
UNMOVED = R16 tip-port band overlaps R15 std-port band (untouched paths).

- text L1 enc: R16 138.97 (137.43-139.66) vs tl1 bnew 139.12 (137.35-139.59): rel -0.1%, median inside. CONFIRM.
- text L5 enc: R16 106.43 (105.30-106.84) vs tl1 bnew 106.34 (105.86-106.92): rel +0.1%, median inside. CONFIRM.
- text L9 enc: R16 82.48 (81.08-82.84) vs tl1 bnew 82.48 (81.78-82.63): rel +0.0%, median inside. CONFIRM.

HOLD-check (R16 tip port vs R15 tip port; R15 mL9 HOLD unmerged, expect overlap):

UNCHANGED = R16 tip-port band overlaps R15 tip-port band (UNMOVED rule: HOLD cells are
untouched paths; median-inside reported alongside for scale).
(tL1e/tL5e ride in CONFIRM above: R15 tl1 cells now shipped.)

- mixed L9 enc: R16 104.82 (100.39-105.93) vs R15 tip 104.21 (98.06-105.40): rel +0.6%, bands overlap, median inside. UNCHANGED.

UNMOVED-check (R16 tip port vs R15 std port; ship+HOLD cells above excluded):

- mixed L0 dec: R16 1237.62 (1156.35-1250.00) vs R15 1237.62 (1135.34-1250.00): rel +0.0%. UNMOVED.
- mixed L0 enc: R16 401.93 (381.10-404.53) vs R15 396.83 (370.92-412.68): rel +1.3%. UNMOVED.
- mixed L1 dec: R16 1091.72 (976.56-1157.41) vs R15 1068.38 (961.54-1147.85): rel +2.2%. UNMOVED.
- mixed L1 enc: R16 173.85 (169.58-175.59) vs R15 174.34 (158.37-176.55): rel -0.3%. UNMOVED.
- mixed L5 dec: R16 1436.78 (1178.14-1506.02) vs R15 1396.69 (1168.22-1506.02): rel +2.9%. UNMOVED.
- mixed L5 enc: R16 132.63 (130.33-133.83) vs R15 130.48 (124.85-132.29): rel +1.6%. UNMOVED.
- mixed L9 dec: R16 1269.07 (1076.67-1358.70) vs R15 1288.66 (1050.42-1345.55): rel -1.5%. UNMOVED.
- text L0 dec: R16 1262.63 (1121.08-1302.08) vs R15 1256.28 (1105.04-1302.08): rel +0.5%. UNMOVED.
- text L0 enc: R16 483.09 (392.22-489.33) vs R15 473.94 (392.78-488.38): rel +1.9%. UNMOVED.
- text L1 dec: R16 746.27 (722.54-757.58) vs R15 737.46 (714.29-755.29): rel +1.2%. UNMOVED.
- text L5 dec: R16 728.86 (708.22-735.29) vs R15 724.64 (702.25-735.29): rel +0.6%. UNMOVED.
- text L9 dec: R16 728.86 (710.23-737.46) vs R15 720.46 (688.33-737.46): rel +1.2%. UNMOVED.
- zeros L0 dec: R16 62500.00 (62500.00-62500.00) vs R15 62500.00 (62500.00-62500.00): rel +0.0%. UNMOVED.
- zeros L0 enc: R16 1524.39 (1453.49-1524.39) vs R15 1524.39 (1420.45-1524.39): rel +0.0%. UNMOVED.
- zeros L1 dec: R16 31250.00 (31250.00-62500.00) vs R15 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L1 enc: R16 2976.19 (2976.19-3125.00) vs R15 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L5 dec: R16 31250.00 (31250.00-62500.00) vs R15 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L5 enc: R16 2976.19 (2976.19-3125.00) vs R15 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L9 dec: R16 31250.00 (31250.00-62500.00) vs R15 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L9 enc: R16 2976.19 (2976.19-3125.00) vs R15 2976.19 (2840.91-3125.00): rel +0.0%. UNMOVED.

## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || R15 uplift | R15 v
text L0 enc | 485.91 (477.01-488.28) | 480.77 (475.29-483.56) | -1.1% | 70/70 | OVERLAP || -1.1 | OV
text L0 dec | 1295.34 (1261.99-1302.08) | 1288.66 (1255.65-1295.34) | -0.5% | 70/70 | OVERLAP || -0.5 | OV
text L1 enc | 139.20 (137.29-139.59) | 149.25 (146.96-149.79) | +7.2% | 70/70 | SEPARATED(opt faster) || +12.0 | SEP
text L1 dec | 746.27 (722.54-757.58) | 764.53 (730.78-776.40) | +2.4% | 70/70 | OVERLAP || +3.4 | OV
text L5 enc | 106.41 (105.61-106.84) | 109.29 (108.88-109.65) | +2.7% | 70/70 | SEPARATED(opt faster) || +4.5 | SEP
text L5 dec | 728.86 (712.05-735.29) | 769.23 (735.29-786.16) | +5.5% | 70/70 | OVERLAP || +6.5 | OV
text L9 enc | 82.44 (81.91-82.73) | 84.93 (84.22-85.24) | +3.0% | 70/70 | SEPARATED(opt faster) || +5.8 | SEP
text L9 dec | 728.86 (712.25-739.64) | 775.20 (739.64-786.41) | +6.4% | 70/70 | OVERLAP || +4.9 | OV
mixed L0 enc | 408.50 (384.62-412.54) | 391.85 (377.64-399.88) | -4.1% | 70/70 | OVERLAP || -5.0 | OV
mixed L0 dec | 1237.62 (1213.59-1250.00) | 1237.62 (1189.35-1237.62) | +0.0% | 70/70 | OVERLAP || -1.0 | OV
mixed L1 enc | 174.46 (170.04-176.06) | 189.97 (181.11-191.42) | +8.9% | 70/70 | SEPARATED(opt faster) || +6.4 | SEP
mixed L1 dec | 1111.13 (976.56-1157.41) | 1126.13 (976.56-1201.92) | +1.3% | 70/70 | OVERLAP || +1.8 | OV
mixed L5 enc | 132.56 (130.48-133.69) | 141.56 (137.51-142.53) | +6.8% | 70/70 | SEPARATED(opt faster) || +6.3 | SEP
mixed L5 dec | 1436.78 (1225.49-1524.39) | 1488.10 (1262.63-1582.28) | +3.6% | 70/70 | OVERLAP || +4.2 | OV
mixed L9 enc | 105.17 (102.63-106.03) | 110.67 (107.19-112.41) | +5.2% | 70/70 | SEPARATED(opt faster) || +5.3 | SEP
mixed L9 dec | 1288.66 (1126.13-1358.70) | 1315.79 (1136.36-1404.49) | +2.1% | 70/70 | OVERLAP || +2.7 | OV
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1524.39-1524.39) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 63/68 | OVERLAP || +0.0 | OV
zeros L1 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L5 enc | 3125.00 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | -4.8% | 70/70 | OVERLAP || +0.0 | OV
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 enc | 2976.19 (2976.19-3125.00) | 3125.00 (2976.19-3125.00) | +5.0% | 70/70 | OVERLAP || -4.8 | OV
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV

PGO verdicts: 6 SEPARATED, 18 OVERLAP (R15: 6/18). tL9d sliver persists OV (+6.4%, touch 739.64 exact 3rd round); L0 PGO ~0 4th round; PGO-stack closer now +7.2 (ship ate headroom).
