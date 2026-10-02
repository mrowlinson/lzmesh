# R15 RANKING (fresh tip matrix n=70 + PGO re-measure)

Tree: lanes/lane-4 @a131f7ce8 (R14 land, 0 ships; enc 992a8804, dec db4ae6b7).
Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0, pin taskpolicy-t0l0.
Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.
Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).

## R15 gap ranking (worst port deficit first)

rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R14 gap (R14#) | delta-pp
1 | text L9 enc | 79.82 (75.55-80.42) | 226.45 (218.32-228.31) | 83.70 | 237.45 | -64.8% | 70/70 | SEP Apple || -64.7% (#2) | -0.1
2 | mixed L9 enc | 104.21 (98.06-105.40) | 295.16 (278.33-301.20) | 109.27 | 309.50 | -64.7% | 70/70 | SEP Apple || -64.8% (#1) | +0.1
3 | mixed L5 enc | 130.48 (124.85-132.29) | 349.16 (336.48-355.21) | 136.82 | 366.12 | -62.6% | 70/70 | SEP Apple || -62.5% (#3) | -0.1
4 | mixed L1 enc | 174.34 (158.37-176.55) | 460.41 (444.68-466.42) | 182.81 | 482.77 | -62.1% | 70/70 | SEP Apple || -62.1% (#4) | +0.0
5 | text L1 enc | 128.40 (121.55-129.20) | 324.89 (313.64-326.37) | 134.64 | 340.67 | -60.5% | 70/70 | SEP Apple || -60.4% (#5) | -0.1
6 | text L5 enc | 101.79 (98.77-102.38) | 244.98 (237.17-247.04) | 106.73 | 256.88 | -58.4% | 70/70 | SEP Apple || -58.6% (#6) | +0.2
7 | mixed L1 dec | 1068.38 (961.54-1147.85) | 2450.98 (2314.81-2455.88) | 1120.28 | 2570.04 | -56.4% | 70/70 | SEP Apple || -55.3% (#7) | -1.1
8 | text L0 enc | 473.94 (392.78-488.38) | 1037.34 (871.08-1077.59) | 496.96 | 1087.73 | -54.3% | 70/70 | SEP Apple || -52.6% (#10) | -1.7
9 | mixed L0 enc | 396.83 (370.92-412.68) | 862.07 (806.45-862.07) | 416.11 | 903.95 | -54.0% | 70/70 | SEP Apple || -53.4% (#8) | -0.6
10 | text L9 dec | 720.46 (688.33-737.46) | 1543.21 (1497.01-1562.50) | 755.46 | 1618.17 | -53.3% | 70/70 | SEP Apple || -52.8% (#9) | -0.5
11 | text L5 dec | 724.64 (702.25-735.29) | 1515.15 (1469.73-1533.74) | 759.84 | 1588.75 | -52.2% | 70/70 | SEP Apple || -52.2% (#11) | +0.0
12 | text L1 dec | 737.46 (714.29-755.29) | 1404.49 (1365.38-1412.43) | 773.28 | 1472.71 | -47.5% | 70/70 | SEP Apple || -46.9% (#13) | -0.6
13 | mixed L5 dec | 1396.69 (1168.22-1506.02) | 2659.57 (2500.00-2665.36) | 1464.54 | 2788.76 | -47.5% | 70/70 | SEP Apple || -46.6% (#14) | -0.9
14 | text L0 dec | 1256.28 (1105.04-1302.08) | 2380.95 (2000.00-2475.25) | 1317.31 | 2496.61 | -47.2% | 70/70 | SEP Apple || -45.0% (#16) | -2.2
15 | mixed L0 dec | 1237.62 (1135.34-1250.00) | 2314.81 (2189.20-2314.81) | 1297.74 | 2427.25 | -46.5% | 70/70 | SEP Apple || -46.5% (#15) | +0.0
16 | mixed L9 dec | 1288.66 (1050.42-1345.55) | 2403.85 (2272.73-2450.98) | 1351.26 | 2520.62 | -46.4% | 70/70 | SEP Apple || -48.0% (#12) | +1.6
17 | zeros L1 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5681.82) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#17) | +0.0
18 | zeros L5 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#18) | +0.0
19 | zeros L0 enc | 1524.39 (1420.45-1524.39) | 1953.12 (1838.24-2016.13) | 1598.44 | 2047.99 | -22.0% | 70/70 | SEP Apple || -22.0% (#19) | +0.0
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (31250.00-62500.00) | 65536.00 | 32768.00 | +100.0% | 68/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2840.91-3125.00) | 919.12 (880.28-961.54) | 3120.76 | 963.77 | +223.8% | 70/70 | SEP port || +214.3% (#21) | +9.5
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2962.66-5738.64) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

## R13-ship stability (R15 fresh n=70 vs R13 A/B-opt; both conventions)

rel% = (R15port-R13ref)/R13ref x100 (cross-run level shift); gap-pp = R15gap-R14gap (Apple-gap delta).
CONFIRM = R15 tip-port median inside R13 A/B-opt band (tip == shipped bytes, expect ~0% rel).
UNMOVED = R15 tip-port band overlaps R14 std-port band (untouched paths).

- mixed L0 enc: R15 396.83 (370.92-412.68) vs A/B opt 408.50 (383.91-412.54): rel -2.9%, median inside. CONFIRM.
- mixed L1 enc: R15 174.34 (158.37-176.55) vs A/B opt 175.56 (171.00-176.95): rel -0.7%, median inside. CONFIRM.
- mixed L5 enc: R15 130.48 (124.85-132.29) vs A/B opt 131.30 (129.45-132.42): rel -0.6%, median inside. CONFIRM.

HOLD-check (R15 tip port vs R14 tip port; R14 HOLDs unmerged, expect overlap):

UNCHANGED = R15 tip-port band overlaps R14 tip-port band (UNMOVED rule: HOLD cells are
untouched paths; median-inside reported alongside for scale).
(mL5e rides in CONFIRM above: mL9-best cell is also an R13-ship cell.)

- text L1 enc: R15 128.40 (121.55-129.20) vs R14 tip 128.70 (127.29-129.33): rel -0.2%, bands overlap, median inside. UNCHANGED.
- text L5 enc: R15 101.79 (98.77-102.38) vs R14 tip 101.98 (100.88-102.46): rel -0.2%, bands overlap, median inside. UNCHANGED.
- mixed L9 enc: R15 104.21 (98.06-105.40) vs R14 tip 104.43 (99.68-105.32): rel -0.2%, bands overlap, median inside. UNCHANGED.

UNMOVED-check (R15 tip port vs R14 std port; ship+HOLD cells above excluded):

- mixed L0 dec: R15 1237.62 (1135.34-1250.00) vs R14 1237.62 (1166.08-1250.00): rel +0.0%. UNMOVED.
- mixed L1 dec: R15 1068.38 (961.54-1147.85) vs R14 1096.49 (968.99-1146.79): rel -2.6%. UNMOVED.
- mixed L5 dec: R15 1396.69 (1168.22-1506.02) vs R14 1420.45 (1190.48-1524.39): rel -1.7%. UNMOVED.
- mixed L9 dec: R15 1288.66 (1050.42-1345.55) vs R14 1250.00 (1050.42-1358.70): rel +3.1%. UNMOVED.
- text L0 dec: R15 1256.28 (1105.04-1302.08) vs R14 1262.63 (1050.42-1302.08): rel -0.5%. UNMOVED.
- text L0 enc: R15 473.94 (392.78-488.38) vs R14 473.04 (390.02-489.24): rel +0.2%. UNMOVED.
- text L1 dec: R15 737.46 (714.29-755.29) vs R14 746.27 (716.33-757.58): rel -1.2%. UNMOVED.
- text L5 dec: R15 724.64 (702.25-735.29) vs R14 726.74 (708.22-735.29): rel -0.3%. UNMOVED.
- text L9 dec: R15 720.46 (688.33-737.46) vs R14 728.86 (712.05-737.46): rel -1.2%. UNMOVED.
- text L9 enc: R15 79.82 (75.55-80.42) vs R14 80.10 (79.06-80.44): rel -0.3%. UNMOVED.
- zeros L0 dec: R15 62500.00 (62500.00-62500.00) vs R14 62500.00 (62500.00-62500.00): rel +0.0%. UNMOVED.
- zeros L0 enc: R15 1524.39 (1420.45-1524.39) vs R14 1524.39 (1524.39-1524.39): rel +0.0%. UNMOVED.
- zeros L1 dec: R15 31250.00 (31250.00-62500.00) vs R14 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L1 enc: R15 2976.19 (2976.19-3125.00) vs R14 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L5 dec: R15 31250.00 (31250.00-62500.00) vs R14 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L5 enc: R15 2976.19 (2976.19-3125.00) vs R14 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L9 dec: R15 31250.00 (31250.00-62500.00) vs R14 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L9 enc: R15 2976.19 (2840.91-3125.00) vs R14 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.

## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || R14 uplift | R14 v
text L0 enc | 486.86 (480.77-488.28) | 481.70 (475.29-483.56) | -1.1% | 70/70 | OVERLAP || -0.8 | OV
text L0 dec | 1295.34 (1262.63-1302.08) | 1288.66 (1250.00-1295.34) | -0.5% | 70/70 | OVERLAP || -0.5 | OV
text L1 enc | 128.83 (127.22-129.33) | 144.26 (142.04-144.68) | +12.0% | 70/70 | SEPARATED(opt faster) || +12.0 | SEP
text L1 dec | 746.27 (720.25-755.52) | 771.60 (730.99-793.65) | +3.4% | 70/70 | OVERLAP || +2.8 | OV
text L5 enc | 102.17 (101.66-102.54) | 106.79 (106.38-107.25) | +4.5% | 70/70 | SEPARATED(opt faster) || +4.5 | SEP
text L5 dec | 728.86 (712.25-735.29) | 776.40 (733.14-786.16) | +6.5% | 70/70 | OVERLAP || +6.0 | OV
text L9 enc | 80.10 (79.69-80.34) | 84.75 (83.97-85.06) | +5.8% | 70/70 | SEPARATED(opt faster) || +5.8 | SEP
text L9 dec | 730.99 (712.25-739.64) | 766.87 (739.64-786.16) | +4.9% | 70/70 | OVERLAP || +5.9 | OV
mixed L0 enc | 408.50 (384.62-412.54) | 388.20 (376.39-405.98) | -5.0% | 70/70 | OVERLAP || -5.0 | OV
mixed L0 dec | 1237.62 (1190.48-1250.00) | 1225.49 (1179.25-1237.62) | -1.0% | 70/70 | OVERLAP || +0.0 | OV
mixed L1 enc | 176.18 (171.68-177.30) | 187.41 (178.78-189.97) | +6.4% | 70/70 | SEPARATED(opt faster) || +6.7 | SEP
mixed L1 dec | 1096.58 (984.25-1157.41) | 1116.07 (976.56-1190.48) | +1.8% | 70/70 | OVERLAP || +2.2 | OV
mixed L5 enc | 131.86 (130.21-132.56) | 140.21 (135.85-141.24) | +6.3% | 70/70 | SEPARATED(opt faster) || +6.8 | SEP
mixed L5 dec | 1428.62 (1225.49-1524.39) | 1488.10 (1250.00-1602.56) | +4.2% | 70/70 | OVERLAP || +3.6 | OV
mixed L9 enc | 104.52 (101.96-105.84) | 110.04 (106.73-111.81) | +5.3% | 70/70 | SEPARATED(opt faster) || +5.1 | SEP
mixed L9 dec | 1295.37 (1116.07-1358.70) | 1329.79 (1126.13-1422.09) | +2.7% | 70/70 | OVERLAP || +3.2 | OV
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1524.39-1524.39) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 65/65 | OVERLAP || +0.0 | OV
zeros L1 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L5 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 enc | 3125.00 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | -4.8% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV

PGO verdicts: 6 SEPARATED, 18 OVERLAP (R14: 6/18). tL9d sliver persists OV (+4.9%, touch 739.64); L0 PGO ~0 3rd round.
