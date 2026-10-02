# R12 RANKING (fresh tip matrix n=70 + PGO re-measure + Apple exact-cap)

Tree: lanes/lane-4 @49c308acf (R11 SHIP: lastblock outlined EQ leg, enc 41ec58b7, dec db4ae6b7).
Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0, pin taskpolicy-t0l0.
Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.
Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).

## R12 gap ranking (worst port deficit first)

rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R11 gap (R11#) | delta-pp
1 | mixed L0 enc | 260.42 (247.43-264.27) | 862.07 (833.33-862.07) | 273.07 | 903.95 | -69.8% | 70/70 | SEP Apple || -69.7% (#1) | -0.1
2 | mixed L9 enc | 96.75 (91.50-98.35) | 290.70 (272.15-301.93) | 101.45 | 304.82 | -66.7% | 70/70 | SEP Apple || -66.9% (#2) | +0.2
3 | mixed L1 enc | 156.64 (150.60-159.48) | 460.41 (435.54-464.68) | 164.25 | 482.77 | -66.0% | 70/70 | SEP Apple || -65.4% (#4) | -0.6
4 | mixed L5 enc | 118.15 (114.57-119.96) | 347.22 (336.84-355.11) | 123.89 | 364.09 | -66.0% | 70/70 | SEP Apple || -65.7% (#3) | -0.3
5 | text L9 enc | 78.19 (74.65-78.72) | 226.45 (217.22-228.31) | 81.99 | 237.45 | -65.5% | 70/70 | SEP Apple || -65.3% (#5) | -0.2
6 | text L0 enc | 376.81 (312.07-386.40) | 1039.51 (873.82-1082.25) | 395.11 | 1090.01 | -63.8% | 70/70 | SEP Apple || -61.2% (#7) | -2.6
7 | text L1 enc | 121.92 (117.65-122.98) | 325.10 (308.60-326.80) | 127.84 | 340.89 | -62.5% | 70/70 | SEP Apple || -62.1% (#6) | -0.4
8 | text L5 enc | 97.30 (93.32-98.04) | 245.58 (236.72-247.30) | 102.03 | 257.51 | -60.4% | 70/70 | SEP Apple || -60.3% (#8) | -0.1
9 | mixed L1 dec | 1041.67 (976.56-1128.19) | 2427.41 (2272.73-2500.00) | 1092.27 | 2545.32 | -57.1% | 70/70 | SEP Apple || -57.5% (#9) | +0.4
10 | text L9 dec | 720.46 (703.44-737.46) | 1543.21 (1497.01-1553.77) | 755.46 | 1618.17 | -53.3% | 70/70 | SEP Apple || -54.5% (#10) | +1.2
11 | text L5 dec | 724.64 (706.02-735.29) | 1515.15 (1461.99-1533.74) | 759.84 | 1588.75 | -52.2% | 70/70 | SEP Apple || -53.2% (#11) | +1.0
12 | mixed L5 dec | 1373.63 (1126.13-1488.10) | 2659.57 (2500.00-2717.39) | 1440.36 | 2788.76 | -48.4% | 70/70 | SEP Apple || -49.5% (#12) | +1.1
13 | mixed L9 dec | 1231.56 (1059.32-1329.79) | 2358.49 (2232.14-2403.85) | 1291.38 | 2473.06 | -47.8% | 70/70 | SEP Apple || -48.5% (#14) | +0.7
14 | text L1 dec | 735.29 (712.05-755.29) | 1404.49 (1357.96-1420.45) | 771.01 | 1472.71 | -47.6% | 70/70 | SEP Apple || -49.0% (#13) | +1.4
15 | text L0 dec | 1272.47 (1121.08-1302.08) | 2380.95 (2000.00-2475.25) | 1334.28 | 2496.61 | -46.6% | 70/70 | SEP Apple || -42.7% (#18) | -3.9
16 | mixed L0 dec | 1237.62 (1145.75-1250.00) | 2314.81 (2232.14-2314.81) | 1297.74 | 2427.25 | -46.5% | 70/70 | SEP Apple || -46.5% (#15) | +0.0
17 | zeros L1 enc | 2976.19 (2840.91-3125.00) | 5208.33 (4807.69-5681.82) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#16) | +0.0
18 | zeros L5 enc | 2976.19 (2840.91-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#17) | +0.0
19 | zeros L0 enc | 1488.10 (1453.49-1524.39) | 1953.12 (1838.24-2016.13) | 1560.39 | 2047.99 | -23.8% | 70/70 | SEP Apple || -22.0% (#19) | -1.8
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (30208.33-62500.00) | 65536.00 | 32768.00 | +100.0% | 64/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2976.19-3125.00) | 946.97 (880.73-961.54) | 3120.76 | 992.97 | +214.3% | 70/70 | SEP port || +233.3% (#21) | -19.0
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2840.91-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5738.64) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

## R11-ship re-confirm (R12 fresh n=70 vs R11; both conventions)

rel% = (R12port-R11ref)/R11ref x100 (cross-run level shift); gap-pp = R12gap-R11gap (Apple-gap delta).
Exact-shape CONFIRM = R12 exact-port median inside R11 A/B-opt band (tip == shipped bytes, expect ~0% rel).
Std-shape UNMOVED = R12 std-port band overlaps R11 std-port band (EQ leg dead in std shape).

- text L1 dec EXACT: R12 746.27 (722.54-757.58) vs A/B opt 748.50 (721.29-758.96): rel -0.3%, median inside. CONFIRM.
- text L5 dec EXACT: R12 729.93 (710.03-737.46) vs A/B opt 728.86 (712.25-737.46): rel +0.1%, median inside. CONFIRM.
- text L9 dec EXACT: R12 724.64 (712.05-739.64) vs A/B opt 724.64 (704.26-739.64): rel +0.0%, median inside. CONFIRM.
- mixed L1 dec EXACT: R12 1054.87 (990.51-1157.41) vs A/B opt 1077.59 (992.06-1157.41): rel -2.1%, median inside. CONFIRM.
- mixed L5 dec EXACT: R12 1373.63 (1126.13-1489.89) vs A/B opt 1373.63 (1213.59-1498.85): rel +0.0%, median inside. CONFIRM.
- mixed L9 dec EXACT: R12 1237.62 (1050.42-1329.79) vs A/B opt 1262.63 (1100.37-1344.09): rel -2.0%, median inside. CONFIRM.

Std-shape UNMOVED-check (R12 std port vs R11 std port; l1cont2-HOLD enc cells flagged H):

- mixed L0 dec: R12 1237.62 (1145.75-1250.00) vs R11 1237.62 (1145.75-1250.00): rel +0.0%. UNMOVED.
- mixed L0 enc: R12 260.42 (247.43-264.27) vs R11 261.51 (248.51-264.27): rel -0.4%. UNMOVED.
- mixed L1 dec: R12 1041.67 (976.56-1128.19) vs R11 1041.67 (983.48-1127.15): rel +0.0%. UNMOVED.
- mixed L1 enc: R12 156.64 (150.60-159.48) vs R11 159.44 (154.30-161.50): rel -1.8%. UNMOVED.
- mixed L5 dec: R12 1373.63 (1126.13-1488.10) vs R11 1344.09 (1157.41-1455.20): rel +2.2%. UNMOVED.
- mixed L5 enc: R12 118.15 (114.57-119.96) vs R11 120.08 (118.02-121.15): rel -1.6%. UNMOVED.
- mixed L9 dec: R12 1231.56 (1059.32-1329.79) vs R11 1237.62 (1058.43-1288.66): rel -0.5%. UNMOVED.
- mixed L9 enc: R12 96.75 (91.50-98.35) vs R11 97.66 (93.49-98.75): rel -0.9%. UNMOVED.
- text L0 dec: R12 1272.47 (1121.08-1302.08) vs R11 1295.34 (1121.08-1302.08): rel -1.8%. UNMOVED.
- text L0 enc: R12 376.81 (312.07-386.40) vs R11 381.10 (311.64-387.00): rel -1.1%. UNMOVED.
- text L1 dec: R12 735.29 (712.05-755.29) vs R11 716.33 (698.32-728.86): rel +2.6%. UNMOVED.
- text L1 enc H: R12 121.92 (117.65-122.98) vs R11 123.00 (121.24-123.40): rel -0.9%. UNMOVED.
- text L5 dec: R12 724.64 (706.02-735.29) vs R11 704.23 (686.81-712.45): rel +2.9%. UNMOVED.
- text L5 enc H: R12 97.30 (93.32-98.04) vs R11 97.60 (96.71-98.12): rel -0.3%. UNMOVED.
- text L9 dec: R12 720.46 (703.44-737.46) vs R11 702.25 (690.42-714.49): rel +2.6%. UNMOVED.
- text L9 enc: R12 78.19 (74.65-78.72) vs R11 78.79 (77.52-79.09): rel -0.8%. UNMOVED.
- zeros L0 dec: R12 62500.00 (62500.00-62500.00) vs R11 62500.00 (62500.00-62500.00): rel +0.0%. UNMOVED.
- zeros L0 enc: R12 1488.10 (1453.49-1524.39) vs R11 1524.39 (1524.39-1524.39): rel -2.4%. UNMOVED.
- zeros L1 dec: R12 31250.00 (31250.00-62500.00) vs R11 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L1 enc: R12 2976.19 (2840.91-3125.00) vs R11 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L5 dec: R12 31250.00 (31250.00-62500.00) vs R11 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L5 enc: R12 2976.19 (2840.91-3125.00) vs R11 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L9 dec: R12 31250.00 (31250.00-62500.00) vs R11 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L9 enc: R12 2976.19 (2976.19-3125.00) vs R11 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.

## Apple exact-cap baseline (closes R11 lastblock gap-pp N/A)

Exact-shape gaps (port-exact vs apple-exact, n=70). Cross-shape ref = R11 std gap (different Apple baseline, labeled).

cell | port-ex MiB/s | apple-ex MiB/s | exact gap | n | verdict || R11 std gap | xshape-delta-pp
text L1 dec | 746.27 (722.54-757.58) | 1428.57 (1419.65-1428.57) | -47.8% | 70/70 | SEP Apple || -49.0% | +1.2
text L5 dec | 729.93 (710.03-737.46) | 1552.80 (1497.01-1552.80) | -53.0% | 70/70 | SEP Apple || -53.2% | +0.2
text L9 dec | 724.64 (712.05-739.64) | 1572.33 (1562.50-1572.33) | -53.9% | 70/70 | SEP Apple || -54.5% | +0.6
mixed L1 dec | 1054.87 (990.51-1157.41) | 2450.98 (2314.81-2500.00) | -57.0% | 70/70 | SEP Apple || -57.5% | +0.5
mixed L5 dec | 1373.63 (1126.13-1489.89) | 2659.57 (2500.00-2717.39) | -48.4% | 70/70 | SEP Apple || -49.5% | +1.1
mixed L9 dec | 1237.62 (1050.42-1329.79) | 2403.85 (2272.73-2450.98) | -48.5% | 70/70 | SEP Apple || -48.5% | +0.0

## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || R11 uplift | R11 v
text L0 enc | 384.32 (379.88-386.46) | 394.32 (389.95-397.46) | +2.6% | 70/70 | SEPARATED(opt faster) || +2.7 | SEP
text L0 dec | 1302.08 (1288.66-1302.08) | 1295.34 (1288.66-1302.08) | -0.5% | 70/70 | OVERLAP || +0.0 | OV
text L1 enc | 122.55 (121.12-123.16) | 135.98 (134.40-136.91) | +11.0% | 70/70 | SEPARATED(opt faster) || +10.4 | SEP
text L1 dec | 746.27 (714.29-757.58) | 768.05 (733.14-796.43) | +2.9% | 70/70 | OVERLAP || +7.8 | OV
text L5 enc | 97.62 (97.01-98.00) | 101.79 (101.01-102.59) | +4.3% | 70/70 | SEPARATED(opt faster) || +4.5 | SEP
text L5 dec | 724.64 (710.23-735.29) | 771.60 (733.14-783.70) | +6.5% | 70/70 | OVERLAP || +8.4 | SEP
text L9 enc | 78.62 (78.02-78.89) | 83.39 (82.66-83.67) | +6.1% | 70/70 | SEPARATED(opt faster) || +5.8 | SEP
text L9 dec | 728.86 (710.23-737.68) | 766.87 (739.64-776.40) | +5.2% | 70/70 | SEPARATED(opt faster) || +8.3 | SEP
mixed L0 enc | 261.51 (253.04-263.71) | 271.15 (252.02-275.33) | +3.7% | 70/70 | OVERLAP || +1.7 | OV
mixed L0 dec | 1237.62 (1213.59-1250.00) | 1231.56 (1168.22-1237.62) | -0.5% | 70/70 | OVERLAP || -1.0 | OV
mixed L1 enc | 158.43 (154.32-160.05) | 179.60 (170.30-180.92) | +13.4% | 70/70 | SEPARATED(opt faster) || +12.0 | SEP
mixed L1 dec | 1068.38 (999.21-1147.85) | 1116.07 (984.25-1190.48) | +4.5% | 70/70 | OVERLAP || +3.9 | OV
mixed L5 enc | 119.22 (117.59-120.08) | 131.58 (128.32-132.98) | +10.4% | 70/70 | SEPARATED(opt faster) || +9.4 | SEP
mixed L5 dec | 1381.26 (1213.59-1488.10) | 1453.49 (1250.00-1543.21) | +5.2% | 70/70 | OVERLAP || +1.1 | OV
mixed L9 enc | 97.69 (95.49-98.59) | 105.80 (102.08-107.49) | +8.3% | 70/70 | SEPARATED(opt faster) || +7.6 | SEP
mixed L9 dec | 1250.00 (1106.19-1344.09) | 1269.07 (1106.19-1344.09) | +1.5% | 70/70 | OVERLAP || +0.5 | OV
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1488.10-1524.39) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 67/65 | OVERLAP || +0.0 | OV
zeros L1 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L5 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV

PGO verdicts: 8 SEPARATED, 16 OVERLAP (R11: 9/15). tL1d suspect-run watch: see LANE.
