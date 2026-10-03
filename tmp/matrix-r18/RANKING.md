# R18 RANKING (fresh tip matrix n=70 + PGO re-measure)

Tree: lanes/lane-4 @0001e940f (R17 land, 1 ship D20 tL9e c9f8cefd; enc c9f8cefd, dec db4ae6b7).
Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0, pin taskpolicy-t0l0.
Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.
Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).

## R18 gap ranking (worst port deficit first)

rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R17 gap (R17#) | delta-pp
1 | mixed L9 enc | 106.66 (95.85-108.61) | 291.38 (277.10-299.76) | 111.84 | 305.53 | -63.4% | 70/70 | SEP Apple || -64.6% (#1) | +1.2
2 | mixed L1 enc | 173.13 (166.64-176.55) | 458.72 (443.26-464.68) | 181.54 | 481.00 | -62.3% | 70/70 | SEP Apple || -62.3% (#4) | +0.0
3 | mixed L5 enc | 132.14 (128.57-134.26) | 347.22 (334.14-355.11) | 138.56 | 364.09 | -61.9% | 70/70 | SEP Apple || -62.3% (#3) | +0.4
4 | text L9 enc | 87.08 (83.67-87.66) | 226.14 (218.28-228.52) | 91.31 | 237.12 | -61.5% | 70/70 | SEP Apple || -63.6% (#2) | +2.1
5 | text L1 enc | 139.04 (129.13-139.98) | 324.68 (313.99-326.37) | 145.79 | 340.45 | -57.2% | 70/70 | SEP Apple || -57.2% (#5) | +0.0
6 | text L5 enc | 106.25 (101.97-106.89) | 245.34 (236.94-247.28) | 111.41 | 257.26 | -56.7% | 70/70 | SEP Apple || -56.7% (#6) | +0.0
7 | mixed L1 dec | 1077.59 (975.81-1137.41) | 2450.98 (2310.61-2500.00) | 1129.94 | 2570.04 | -56.0% | 70/70 | SEP Apple || -55.3% (#7) | -0.7
8 | text L0 enc | 470.37 (393.70-487.33) | 1035.20 (853.58-1082.25) | 493.22 | 1085.49 | -54.6% | 70/70 | SEP Apple || -49.6% (#11) | -5.0
9 | mixed L0 enc | 398.09 (381.10-407.30) | 862.07 (833.33-862.07) | 417.43 | 903.95 | -53.8% | 70/70 | SEP Apple || -53.6% (#8) | -0.2
10 | text L9 dec | 720.46 (699.89-737.46) | 1533.74 (1488.10-1552.80) | 755.46 | 1608.24 | -53.0% | 70/70 | SEP Apple || -52.7% (#9) | -0.3
11 | text L5 dec | 725.69 (699.89-735.29) | 1515.15 (1461.99-1533.74) | 760.94 | 1588.75 | -52.1% | 70/70 | SEP Apple || -51.7% (#10) | -0.4
12 | text L1 dec | 738.55 (698.13-755.29) | 1404.49 (1335.48-1412.43) | 774.43 | 1472.71 | -47.4% | 70/70 | SEP Apple || -46.9% (#12) | -0.5
13 | mixed L5 dec | 1388.89 (1188.25-1488.10) | 2631.87 (2500.00-2659.57) | 1456.36 | 2759.72 | -47.2% | 70/70 | SEP Apple || -46.0% (#15) | -1.2
14 | text L0 dec | 1256.28 (1121.08-1302.08) | 2369.72 (1982.56-2475.25) | 1317.31 | 2484.83 | -47.0% | 70/70 | SEP Apple || -41.9% (#17) | -5.1
15 | mixed L0 dec | 1237.62 (1167.14-1250.00) | 2314.81 (2232.14-2314.81) | 1297.74 | 2427.25 | -46.5% | 70/70 | SEP Apple || -46.5% (#14) | +0.0
16 | mixed L9 dec | 1262.76 (1059.32-1344.09) | 2358.49 (2192.98-2450.98) | 1324.10 | 2473.06 | -46.5% | 70/70 | SEP Apple || -46.7% (#13) | +0.2
17 | zeros L1 enc | 2976.19 (2840.91-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#16) | +0.0
18 | zeros L5 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -40.0% (#18) | -2.9
19 | zeros L0 enc | 1488.10 (1420.45-1524.39) | 1953.12 (1838.24-2016.13) | 1560.39 | 2047.99 | -23.8% | 70/70 | SEP Apple || -24.4% (#19) | +0.6
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (20833.33-62500.00) | 65536.00 | 32768.00 | +100.0% | 63/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2840.91-3125.00) | 905.80 (822.37-946.97) | 3120.76 | 949.80 | +228.6% | 70/70 | SEP port || +219.0% (#21) | +9.6
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2840.91-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2962.66-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

## R17-ship stability (R18 fresh n=70 vs R17 D20 A/B-new + R17 tip; both conventions)

rel% = (R18port-R17ref)/R17ref x100 (cross-run level shift); gap-pp = R18gap-R17gap (Apple-gap delta).
CONFIRM = R18 tip-port median inside R17 D20 ab1 bnew band (tip == shipped bytes c9f8cefd, expect ~0% rel).
gap-share pp = (R18port-R17tipport)/R18apple x100 (ship gain as share of Apple level; 2nd convention).
UNCHANGED = R18 tip-port band overlaps R17 tip-port band (UNMOVED rule: HOLD cells are
untouched paths; median-inside reported alongside for scale).
UNMOVED = R18 tip-port band overlaps R17 tip-port band (all other cells).

SHIP-CONFIRM (R18 tip port vs R17 D20 ab1 bnew; D20 tL9e shipped, expect median inside):

- text L9 enc: R18 87.08 (83.67-87.66) vs D20 bnew 87.47 (86.67-87.69): rel -0.4%, gap-share +2.1pp, median inside. CONFIRM.

HOLD-check (R18 tip port vs R17 tip port; R17 mL9 HOLD unmerged, expect overlap):

- mixed L9 enc: R18 106.66 (95.85-108.61) vs R17 tip 105.09 (100.32-106.03): rel +1.5%, bands overlap, median OUTSIDE. UNCHANGED.

UNMOVED-check (R18 tip port vs R17 tip port; ship+HOLD cells above excluded):

- mixed L0 dec: R18 1237.62 (1167.14-1250.00) vs R17 1237.62 (1136.36-1250.00): rel +0.0%. UNMOVED.
- mixed L0 enc: R18 398.09 (381.10-407.30) vs R17 400.00 (379.82-407.17): rel -0.5%. UNMOVED.
- mixed L1 dec: R18 1077.59 (975.81-1137.41) vs R17 1096.49 (976.56-1157.41): rel -1.7%. UNMOVED.
- mixed L1 enc: R18 173.13 (166.64-176.55) vs R17 174.09 (169.15-175.59): rel -0.6%. UNMOVED.
- mixed L5 dec: R18 1388.89 (1188.25-1488.10) vs R17 1436.78 (1200.78-1506.02): rel -3.3%. UNMOVED.
- mixed L5 enc: R18 132.14 (128.57-134.26) vs R17 132.35 (130.33-133.70): rel -0.2%. UNMOVED.
- mixed L9 dec: R18 1262.76 (1059.32-1344.09) vs R17 1282.08 (1095.54-1358.70): rel -1.5%. UNMOVED.
- text L0 dec: R18 1256.28 (1121.08-1302.08) vs R17 1278.78 (1121.08-1302.08): rel -1.8%. UNMOVED.
- text L0 enc: R18 470.37 (393.70-487.33) vs R17 482.63 (392.40-488.28): rel -2.5%. UNMOVED.
- text L1 dec: R18 738.55 (698.13-755.29) vs R17 746.27 (720.46-757.58): rel -1.0%. UNMOVED.
- text L1 enc: R18 139.04 (129.13-139.98) vs R17 139.04 (137.28-139.74): rel +0.0%. UNMOVED.
- text L5 dec: R18 725.69 (699.89-735.29) vs R17 728.86 (710.23-735.29): rel -0.4%. UNMOVED.
- text L5 enc: R18 106.25 (101.97-106.89) vs R17 106.43 (105.22-106.84): rel -0.2%. UNMOVED.
- text L9 dec: R18 720.46 (699.89-737.46) vs R17 729.93 (712.05-739.64): rel -1.3%. UNMOVED.
- zeros L0 dec: R18 62500.00 (62500.00-62500.00) vs R17 62500.00 (62500.00-62500.00): rel +0.0%. UNMOVED.
- zeros L0 enc: R18 1488.10 (1420.45-1524.39) vs R17 1524.39 (1488.10-1524.39): rel -2.4%. UNMOVED.
- zeros L1 dec: R18 31250.00 (31250.00-62500.00) vs R17 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L1 enc: R18 2976.19 (2840.91-3125.00) vs R17 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L5 dec: R18 31250.00 (31250.00-62500.00) vs R17 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L5 enc: R18 2976.19 (2976.19-3125.00) vs R17 3125.00 (2976.19-3125.00): rel -4.8%. UNMOVED.
- zeros L9 dec: R18 31250.00 (31250.00-62500.00) vs R17 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L9 enc: R18 2976.19 (2840.91-3125.00) vs R17 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.

## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || R17 uplift | R17 v
text L0 enc | 485.44 (469.84-487.42) | 480.77 (474.38-483.56) | -1.0% | 70/70 | OVERLAP || -1.2 | OV
text L0 dec | 1295.34 (1249.38-1302.08) | 1288.66 (1250.00-1295.34) | -0.5% | 70/70 | OVERLAP || -0.5 | OV
text L1 enc | 139.43 (137.36-139.98) | 149.34 (146.88-149.88) | +7.1% | 70/70 | SEPARATED(opt faster) || +7.5 | SEP
text L1 dec | 746.27 (720.25-757.58) | 765.70 (724.64-781.49) | +2.6% | 70/70 | OVERLAP || +2.4 | OV
text L5 enc | 106.70 (105.79-106.97) | 109.24 (108.55-109.70) | +2.4% | 70/70 | SEPARATED(opt faster) || +2.6 | SEP
text L5 dec | 729.93 (710.23-735.29) | 772.80 (730.99-778.82) | +5.9% | 70/70 | OVERLAP || +6.2 | OV
text L9 enc | 87.54 (86.84-87.78) | 90.16 (89.16-90.98) | +3.0% | 70/70 | SEPARATED(opt faster) || +2.8 | SEP
text L9 dec | 728.86 (712.25-739.64) | 769.23 (737.25-781.25) | +5.5% | 70/70 | OVERLAP || +4.9 | OV
mixed L0 enc | 408.50 (384.62-412.54) | 393.08 (376.51-410.11) | -3.8% | 70/70 | OVERLAP || -4.7 | OV
mixed L0 dec | 1250.00 (1213.59-1250.00) | 1225.49 (1201.92-1237.62) | -2.0% | 70/70 | OVERLAP || -2.0 | OV
mixed L1 enc | 175.32 (171.42-177.08) | 190.84 (184.58-191.72) | +8.9% | 70/70 | SEPARATED(opt faster) || +8.6 | SEP
mixed L1 dec | 1106.19 (983.48-1157.41) | 1116.07 (983.48-1190.48) | +0.9% | 70/70 | OVERLAP || +1.3 | OV
mixed L5 enc | 133.69 (131.72-134.12) | 141.40 (137.80-142.53) | +5.8% | 70/70 | SEPARATED(opt faster) || +6.5 | SEP
mixed L5 dec | 1412.47 (1225.49-1488.10) | 1470.59 (1250.00-1582.28) | +4.1% | 70/70 | OVERLAP || +3.6 | OV
mixed L9 enc | 107.85 (105.31-108.61) | 113.07 (109.26-114.79) | +4.8% | 70/70 | SEPARATED(opt faster) || +4.9 | SEP
mixed L9 dec | 1288.66 (1126.13-1358.70) | 1366.16 (1146.79-1604.65) | +6.0% | 70/70 | OVERLAP || +1.1 | OV
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1524.39-1524.39) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 68/67 | OVERLAP || +0.0 | OV
zeros L1 enc | 3050.60 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | -2.4% | 70/70 | OVERLAP || +0.0 | OV
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L5 enc | 3050.60 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | -2.4% | 70/70 | OVERLAP || -4.8 | OV
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 enc | 3125.00 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | -4.8% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV

PGO verdicts: 6 SEPARATED, 18 OVERLAP (R17: 6/18). tL9d sliver persists OV (+5.5%, no exact touch); L0 PGO ~0 6th round; 9th straight 0-slower round.
