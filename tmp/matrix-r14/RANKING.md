# R14 RANKING (fresh tip matrix n=70 + PGO re-measure)

Tree: lanes/lane-4 @2c00ece7c (R13 SHIP l0res D1+D2b, enc 992a8804, dec db4ae6b7).
Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0, pin taskpolicy-t0l0.
Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.
Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).

## R14 gap ranking (worst port deficit first)

rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R13 gap (R13#) | delta-pp
1 | mixed L9 enc | 104.43 (99.68-105.32) | 296.91 (278.96-301.20) | 109.50 | 311.33 | -64.8% | 70/70 | SEP Apple || -66.0% (#1) | +1.2
2 | text L9 enc | 80.10 (79.06-80.44) | 227.17 (223.97-228.52) | 83.99 | 238.21 | -64.7% | 70/70 | SEP Apple || -64.8% (#2) | +0.1
3 | mixed L5 enc | 130.96 (129.00-132.42) | 349.65 (340.51-354.11) | 137.32 | 366.63 | -62.5% | 70/70 | SEP Apple || -64.0% (#3) | +1.5
4 | mixed L1 enc | 174.83 (170.07-176.33) | 461.25 (451.10-464.68) | 183.32 | 483.66 | -62.1% | 70/70 | SEP Apple || -64.0% (#4) | +1.9
5 | text L1 enc | 128.70 (127.29-129.33) | 325.10 (322.96-326.37) | 134.95 | 340.89 | -60.4% | 70/70 | SEP Apple || -60.6% (#5) | +0.2
6 | text L5 enc | 101.98 (100.88-102.46) | 246.06 (243.90-247.04) | 106.93 | 258.01 | -58.6% | 70/70 | SEP Apple || -58.6% (#6) | +0.0
7 | mixed L1 dec | 1096.49 (968.99-1146.79) | 2450.98 (2314.81-2500.00) | 1149.75 | 2570.04 | -55.3% | 70/70 | SEP Apple || -55.1% (#8) | -0.2
8 | mixed L0 enc | 401.93 (382.26-407.17) | 862.07 (861.48-868.06) | 421.45 | 903.95 | -53.4% | 70/70 | SEP Apple || -57.5% (#7) | +4.1
9 | text L9 dec | 728.86 (712.05-737.46) | 1543.21 (1515.15-1553.77) | 764.27 | 1618.17 | -52.8% | 70/70 | SEP Apple || -53.2% (#9) | +0.4
10 | text L0 enc | 473.04 (390.02-489.24) | 997.15 (870.78-1082.25) | 496.02 | 1045.59 | -52.6% | 70/70 | SEP Apple || -48.2% (#11) | -4.4
11 | text L5 dec | 726.74 (708.22-735.29) | 1519.77 (1470.59-1533.74) | 762.04 | 1593.59 | -52.2% | 70/70 | SEP Apple || -51.9% (#10) | -0.3
12 | mixed L9 dec | 1250.00 (1050.42-1358.70) | 2403.85 (2272.73-2450.98) | 1310.72 | 2520.62 | -48.0% | 70/70 | SEP Apple || -46.4% (#15) | -1.6
13 | text L1 dec | 746.27 (716.33-757.58) | 1404.49 (1396.65-1413.23) | 782.52 | 1472.71 | -46.9% | 70/70 | SEP Apple || -47.0% (#13) | +0.1
14 | mixed L5 dec | 1420.45 (1190.48-1524.39) | 2659.57 (2500.00-2665.36) | 1489.45 | 2788.76 | -46.6% | 70/70 | SEP Apple || -48.1% (#12) | +1.5
15 | mixed L0 dec | 1237.62 (1166.08-1250.00) | 2314.81 (2310.61-2314.81) | 1297.74 | 2427.25 | -46.5% | 70/70 | SEP Apple || -46.5% (#14) | +0.0
16 | text L0 dec | 1262.63 (1050.42-1302.08) | 2293.87 (2000.00-2475.25) | 1323.96 | 2405.30 | -45.0% | 70/70 | SEP Apple || -39.2% (#18) | -5.8
17 | zeros L1 enc | 2976.19 (2976.19-3125.00) | 5208.33 (5168.27-5681.82) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#16) | +0.0
18 | zeros L5 enc | 2976.19 (2976.19-3125.00) | 5208.33 (5208.33-5681.82) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#17) | +0.0
19 | zeros L0 enc | 1524.39 (1524.39-1524.39) | 1953.12 (1888.37-2016.13) | 1598.44 | 2047.99 | -22.0% | 70/70 | SEP Apple || -24.4% (#19) | +2.4
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (31250.00-62500.00) | 65536.00 | 32768.00 | +100.0% | 64/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2976.19-3125.00) | 946.97 (905.80-961.54) | 3120.76 | 992.97 | +214.3% | 70/70 | SEP port || +240.5% (#21) | -26.2
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2962.66-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2962.66-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (3110.12-6250.00) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

## R13-ship re-confirm (R14 fresh n=70 vs R13 A/B-opt; both conventions)

rel% = (R14port-R13ref)/R13ref x100 (cross-run level shift); gap-pp = R14gap-R13gap (Apple-gap delta).
CONFIRM = R14 tip-port median inside R13 A/B-opt band (tip == shipped bytes, expect ~0% rel).
UNMOVED = R14 tip-port band overlaps R13 std-port band (untouched paths).

- mixed L0 enc: R14 401.93 (382.26-407.17) vs A/B opt 408.50 (383.91-412.54): rel -1.6%, median inside. CONFIRM.
- mixed L1 enc: R14 174.83 (170.07-176.33) vs A/B opt 175.56 (171.00-176.95): rel -0.4%, median inside. CONFIRM.
- mixed L5 enc: R14 130.96 (129.00-132.42) vs A/B opt 131.30 (129.45-132.42): rel -0.3%, median inside. CONFIRM.

HOLD-check (R14 tip port vs R13 tip port; H5 HOLD unmerged, expect inside):

UNCHANGED = R14 tip-port band overlaps R13 tip-port band (UNMOVED rule: HOLD cells are
untouched paths; median-inside reported alongside for scale).

- text L1 enc: R14 128.70 (127.29-129.33) vs R13 tip 127.94 (126.24-128.61): rel +0.6%, bands overlap, median OUTSIDE. UNCHANGED.
- text L5 enc: R14 101.98 (100.88-102.46) vs R13 tip 101.83 (100.64-102.25): rel +0.1%, bands overlap, median inside. UNCHANGED.

UNMOVED-check (R14 tip port vs R13 std port; ship+HOLD cells above excluded):

- mixed L0 dec: R14 1237.62 (1166.08-1250.00) vs R13 1237.62 (1156.35-1250.00): rel +0.0%. UNMOVED.
- mixed L1 dec: R14 1096.49 (968.99-1146.79) vs R13 1101.34 (968.99-1157.41): rel -0.4%. UNMOVED.
- mixed L5 dec: R14 1420.45 (1190.48-1524.39) vs R13 1381.26 (1190.48-1506.02): rel +2.8%. UNMOVED.
- mixed L9 dec: R14 1250.00 (1050.42-1358.70) vs R13 1288.66 (1050.42-1358.70): rel -3.0%. UNMOVED.
- mixed L9 enc: R14 104.43 (99.68-105.32) vs R13 101.05 (96.29-102.22): rel +3.3%. UNMOVED.
- text L0 dec: R14 1262.63 (1050.42-1302.08) vs R13 1275.51 (1050.42-1302.08): rel -1.0%. UNMOVED.
- text L0 enc: R14 473.04 (390.02-489.24) vs R13 483.56 (363.85-488.38): rel -2.2%. UNMOVED.
- text L1 dec: R14 746.27 (716.33-757.58) vs R13 748.50 (722.34-755.52): rel -0.3%. UNMOVED.
- text L5 dec: R14 726.74 (708.22-735.29) vs R13 728.86 (710.23-735.29): rel -0.3%. UNMOVED.
- text L9 dec: R14 728.86 (712.05-737.46) vs R13 722.54 (708.22-735.29): rel +0.9%. UNMOVED.
- text L9 enc: R14 80.10 (79.06-80.44) vs R13 79.88 (78.40-80.28): rel +0.3%. UNMOVED.
- zeros L0 dec: R14 62500.00 (62500.00-62500.00) vs R13 62500.00 (62500.00-62500.00): rel +0.0%. UNMOVED.
- zeros L0 enc: R14 1524.39 (1524.39-1524.39) vs R13 1524.39 (1524.39-1524.39): rel +0.0%. UNMOVED.
- zeros L1 dec: R14 31250.00 (31250.00-62500.00) vs R13 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L1 enc: R14 2976.19 (2976.19-3125.00) vs R13 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L5 dec: R14 31250.00 (31250.00-62500.00) vs R13 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L5 enc: R14 2976.19 (2976.19-3125.00) vs R13 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L9 dec: R14 31250.00 (31250.00-62500.00) vs R13 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L9 enc: R14 2976.19 (2976.19-3125.00) vs R13 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.

## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || R13 uplift | R13 v
text L0 enc | 486.38 (480.77-488.28) | 482.63 (475.29-483.56) | -0.8% | 70/70 | OVERLAP || -1.0 | OV
text L0 dec | 1295.34 (1256.28-1302.08) | 1288.66 (1249.38-1295.34) | -0.5% | 70/70 | OVERLAP || -0.5 | OV
text L1 enc | 128.80 (126.87-129.21) | 144.26 (141.96-144.68) | +12.0% | 70/70 | SEPARATED(opt faster) || +12.2 | SEP
text L1 dec | 746.27 (716.33-757.58) | 766.87 (728.86-796.18) | +2.8% | 70/70 | OVERLAP || +1.5 | OV
text L5 enc | 102.25 (101.33-102.63) | 106.88 (106.24-107.30) | +4.5% | 70/70 | SEPARATED(opt faster) || +4.7 | SEP
text L5 dec | 730.99 (712.25-735.29) | 775.20 (733.14-786.16) | +6.0% | 70/70 | OVERLAP || +5.2 | OV
text L9 enc | 80.19 (79.72-80.44) | 84.83 (84.25-85.12) | +5.8% | 70/70 | SEPARATED(opt faster) || +6.1 | SEP
text L9 dec | 728.86 (712.25-739.64) | 771.60 (739.64-786.16) | +5.9% | 70/70 | OVERLAP || +5.7 | OV
mixed L0 enc | 408.50 (384.62-412.54) | 388.20 (376.51-403.23) | -5.0% | 70/70 | OVERLAP || -3.2 | OV
mixed L0 dec | 1237.62 (1213.59-1250.00) | 1237.62 (1179.25-1237.62) | +0.0% | 70/70 | OVERLAP || -1.0 | OV
mixed L1 enc | 175.81 (171.47-177.08) | 187.55 (180.04-189.97) | +6.7% | 70/70 | SEPARATED(opt faster) || +7.3 | SEP
mixed L1 dec | 1091.89 (984.25-1157.41) | 1116.07 (968.99-1190.48) | +2.2% | 70/70 | OVERLAP || -0.4 | OV
mixed L5 enc | 131.37 (126.90-132.56) | 140.29 (136.76-141.24) | +6.8% | 70/70 | SEPARATED(opt faster) || +6.3 | SEP
mixed L5 dec | 1436.78 (1225.49-1506.02) | 1488.10 (1250.00-1602.56) | +3.6% | 70/70 | OVERLAP || +1.2 | OV
mixed L9 enc | 104.56 (100.86-105.76) | 109.94 (106.75-111.61) | +5.1% | 70/70 | SEPARATED(opt faster) || +5.1 | SEP
mixed L9 dec | 1288.66 (1116.07-1358.70) | 1329.79 (1126.13-1420.45) | +3.2% | 70/70 | OVERLAP || +4.3 | OV
zeros L0 enc | 1524.39 (1488.10-1524.39) | 1524.39 (1524.39-1524.39) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 65/67 | OVERLAP || +0.0 | OV
zeros L1 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || -4.8 | OV
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L5 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || -4.8 | OV
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV

PGO verdicts: 6 SEPARATED, 18 OVERLAP (R13: 6/18). tL9d sliver persists OV (+5.9%, touch 739.64); mL0e PGO -5.0 OV (no L0 PGO gain).
