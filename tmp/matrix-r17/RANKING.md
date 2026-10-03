# R17 RANKING (fresh tip matrix n=70 + PGO re-measure)

Tree: lanes/lane-4 @5ec2d5d4d (R16 land, no ship; enc c5ed7082, dec db4ae6b7).
Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0, pin taskpolicy-t0l0.
Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.
Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).

## R17 gap ranking (worst port deficit first)

rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R16 gap (R16#) | delta-pp
1 | mixed L9 enc | 105.09 (100.32-106.03) | 296.91 (279.64-301.20) | 110.19 | 311.33 | -64.6% | 70/70 | SEP Apple || -64.7% (#1) | +0.1
2 | text L9 enc | 82.41 (80.98-82.75) | 226.65 (223.61-228.31) | 86.41 | 237.66 | -63.6% | 70/70 | SEP Apple || -63.7% (#2) | +0.1
3 | mixed L5 enc | 132.35 (130.33-133.70) | 351.12 (341.53-356.13) | 138.78 | 368.18 | -62.3% | 70/70 | SEP Apple || -62.1% (#4) | -0.2
4 | mixed L1 enc | 174.09 (169.15-175.59) | 461.25 (452.90-464.68) | 182.55 | 483.66 | -62.3% | 70/70 | SEP Apple || -62.3% (#3) | +0.0
5 | text L1 enc | 139.04 (137.28-139.74) | 325.10 (321.75-326.37) | 145.79 | 340.89 | -57.2% | 70/70 | SEP Apple || -57.1% (#5) | -0.1
6 | text L5 enc | 106.43 (105.22-106.84) | 246.06 (243.66-247.28) | 111.60 | 258.01 | -56.7% | 70/70 | SEP Apple || -56.7% (#6) | +0.0
7 | mixed L1 dec | 1096.49 (976.56-1157.41) | 2450.98 (2314.81-2500.00) | 1149.75 | 2570.04 | -55.3% | 70/70 | SEP Apple || -55.5% (#7) | +0.2
8 | mixed L0 enc | 400.00 (379.82-407.17) | 862.07 (843.47-862.07) | 419.43 | 903.95 | -53.6% | 70/70 | SEP Apple || -53.4% (#8) | -0.2
9 | text L9 dec | 729.93 (712.05-739.64) | 1543.21 (1524.39-1552.80) | 765.39 | 1618.17 | -52.7% | 70/70 | SEP Apple || -52.8% (#9) | +0.1
10 | text L5 dec | 728.86 (710.23-735.29) | 1510.59 (1478.42-1533.74) | 764.27 | 1583.97 | -51.7% | 70/70 | SEP Apple || -51.9% (#10) | +0.2
11 | text L0 enc | 482.63 (392.40-488.28) | 957.90 (861.77-1082.25) | 506.07 | 1004.43 | -49.6% | 70/70 | SEP Apple || -48.3% (#11) | -1.3
12 | text L1 dec | 746.27 (720.46-757.58) | 1404.49 (1396.65-1412.43) | 782.52 | 1472.71 | -46.9% | 70/70 | SEP Apple || -46.9% (#13) | +0.0
13 | mixed L9 dec | 1282.08 (1095.54-1358.70) | 2403.85 (2272.73-2450.98) | 1344.36 | 2520.62 | -46.7% | 70/70 | SEP Apple || -47.2% (#12) | +0.5
14 | mixed L0 dec | 1237.62 (1136.36-1250.00) | 2314.81 (2272.73-2314.81) | 1297.74 | 2427.25 | -46.5% | 70/70 | SEP Apple || -46.5% (#14) | +0.0
15 | mixed L5 dec | 1436.78 (1200.78-1506.02) | 2659.57 (2500.00-2659.57) | 1506.57 | 2788.76 | -46.0% | 70/70 | SEP Apple || -46.0% (#15) | +0.0
16 | zeros L1 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#17) | +0.0
17 | text L0 dec | 1278.78 (1121.08-1302.08) | 2201.92 (1984.13-2475.25) | 1340.90 | 2308.88 | -41.9% | 70/70 | SEP Apple || -45.0% (#16) | +3.1
18 | zeros L5 enc | 3125.00 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | 3276.80 | 5461.33 | -40.0% | 70/70 | SEP Apple || -42.9% (#18) | +2.9
19 | zeros L0 enc | 1524.39 (1488.10-1524.39) | 2016.13 (1893.94-2016.13) | 1598.44 | 2114.07 | -24.4% | 70/70 | SEP Apple || -24.4% (#19) | +0.0
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (31250.00-62500.00) | 65536.00 | 32768.00 | +100.0% | 63/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2976.19-3125.00) | 932.84 (880.28-946.97) | 3120.76 | 978.15 | +219.0% | 70/70 | SEP port || +223.8% (#21) | -4.8
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2962.66-6250.00) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

## R16-HOLD stability (R17 fresh n=70 vs R16 tip; both conventions)

rel% = (R17port-R16ref)/R16ref x100 (cross-run level shift); gap-pp = R17gap-R16gap (Apple-gap delta).
R16 shipped nothing (mL9/tL9 both HOLD no-op YF-MEMSET asm-KILLED): no CONFIRM section.
UNCHANGED = R17 tip-port band overlaps R16 tip-port band (UNMOVED rule: HOLD cells are
untouched paths; median-inside reported alongside for scale).
UNMOVED = R17 tip-port band overlaps R16 tip-port band (all other cells).

HOLD-check (R17 tip port vs R16 tip port; R16 mL9+tL9 HOLDs unmerged, expect overlap):

- mixed L9 enc: R17 105.09 (100.32-106.03) vs R16 tip 104.82 (100.39-105.93): rel +0.3%, bands overlap, median inside. UNCHANGED.
- text L9 enc: R17 82.41 (80.98-82.75) vs R16 tip 82.48 (81.08-82.84): rel -0.1%, bands overlap, median inside. UNCHANGED.

UNMOVED-check (R17 tip port vs R16 tip port; HOLD cells above excluded):

- mixed L0 dec: R17 1237.62 (1136.36-1250.00) vs R16 1237.62 (1156.35-1250.00): rel +0.0%. UNMOVED.
- mixed L0 enc: R17 400.00 (379.82-407.17) vs R16 401.93 (381.10-404.53): rel -0.5%. UNMOVED.
- mixed L1 dec: R17 1096.49 (976.56-1157.41) vs R16 1091.72 (976.56-1157.41): rel +0.4%. UNMOVED.
- mixed L1 enc: R17 174.09 (169.15-175.59) vs R16 173.85 (169.58-175.59): rel +0.1%. UNMOVED.
- mixed L5 dec: R17 1436.78 (1200.78-1506.02) vs R16 1436.78 (1178.14-1506.02): rel +0.0%. UNMOVED.
- mixed L5 enc: R17 132.35 (130.33-133.70) vs R16 132.63 (130.33-133.83): rel -0.2%. UNMOVED.
- mixed L9 dec: R17 1282.08 (1095.54-1358.70) vs R16 1269.07 (1076.67-1358.70): rel +1.0%. UNMOVED.
- text L0 dec: R17 1278.78 (1121.08-1302.08) vs R16 1262.63 (1121.08-1302.08): rel +1.3%. UNMOVED.
- text L0 enc: R17 482.63 (392.40-488.28) vs R16 483.09 (392.22-489.33): rel -0.1%. UNMOVED.
- text L1 dec: R17 746.27 (720.46-757.58) vs R16 746.27 (722.54-757.58): rel +0.0%. UNMOVED.
- text L1 enc: R17 139.04 (137.28-139.74) vs R16 138.97 (137.43-139.66): rel +0.1%. UNMOVED.
- text L5 dec: R17 728.86 (710.23-735.29) vs R16 728.86 (708.22-735.29): rel +0.0%. UNMOVED.
- text L5 enc: R17 106.43 (105.22-106.84) vs R16 106.43 (105.30-106.84): rel +0.0%. UNMOVED.
- text L9 dec: R17 729.93 (712.05-739.64) vs R16 728.86 (710.23-737.46): rel +0.1%. UNMOVED.
- zeros L0 dec: R17 62500.00 (62500.00-62500.00) vs R16 62500.00 (62500.00-62500.00): rel +0.0%. UNMOVED.
- zeros L0 enc: R17 1524.39 (1488.10-1524.39) vs R16 1524.39 (1453.49-1524.39): rel +0.0%. UNMOVED.
- zeros L1 dec: R17 31250.00 (31250.00-62500.00) vs R16 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L1 enc: R17 2976.19 (2976.19-3125.00) vs R16 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L5 dec: R17 31250.00 (31250.00-62500.00) vs R16 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L5 enc: R17 3125.00 (2976.19-3125.00) vs R16 2976.19 (2976.19-3125.00): rel +5.0%. UNMOVED.
- zeros L9 dec: R17 31250.00 (31250.00-62500.00) vs R16 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L9 enc: R17 2976.19 (2976.19-3125.00) vs R16 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.

## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || R16 uplift | R16 v
text L0 enc | 486.38 (478.65-489.24) | 480.77 (474.38-483.56) | -1.2% | 70/70 | OVERLAP || -1.1 | OV
text L0 dec | 1295.34 (1256.28-1302.08) | 1288.66 (1255.65-1295.34) | -0.5% | 70/70 | OVERLAP || -0.5 | OV
text L1 enc | 139.00 (136.99-139.59) | 149.39 (147.06-149.71) | +7.5% | 70/70 | SEPARATED(opt faster) || +7.2 | SEP
text L1 dec | 746.27 (720.25-757.58) | 764.53 (728.65-776.64) | +2.4% | 70/70 | OVERLAP || +2.4 | OV
text L5 enc | 106.43 (105.75-106.75) | 109.22 (108.69-109.60) | +2.6% | 70/70 | SEPARATED(opt faster) || +2.7 | SEP
text L5 dec | 727.80 (712.25-735.29) | 772.80 (733.14-786.16) | +6.2% | 70/70 | OVERLAP || +5.5 | OV
text L9 enc | 82.45 (81.77-82.76) | 84.76 (83.52-85.22) | +2.8% | 70/70 | SEPARATED(opt faster) || +3.0 | SEP
text L9 dec | 729.93 (712.05-739.64) | 765.70 (737.46-786.16) | +4.9% | 70/70 | OVERLAP || +6.4 | OV
mixed L0 enc | 408.50 (384.62-412.54) | 389.41 (377.64-400.90) | -4.7% | 70/70 | OVERLAP || -4.1 | OV
mixed L0 dec | 1250.00 (1213.59-1250.00) | 1225.49 (1179.25-1237.62) | -2.0% | 70/70 | OVERLAP || +0.0 | OV
mixed L1 enc | 174.34 (170.07-176.06) | 189.39 (180.38-191.42) | +8.6% | 70/70 | SEPARATED(opt faster) || +8.9 | SEP
mixed L1 dec | 1106.19 (975.81-1157.41) | 1121.10 (976.56-1190.48) | +1.3% | 70/70 | OVERLAP || +1.3 | OV
mixed L5 enc | 132.70 (130.60-133.56) | 141.32 (137.21-142.21) | +6.5% | 70/70 | SEPARATED(opt faster) || +6.8 | SEP
mixed L5 dec | 1436.78 (1225.49-1506.02) | 1488.10 (1262.63-1582.28) | +3.6% | 70/70 | OVERLAP || +3.6 | OV
mixed L9 enc | 105.17 (102.96-106.20) | 110.28 (106.83-112.11) | +4.9% | 70/70 | SEPARATED(opt faster) || +5.2 | SEP
mixed L9 dec | 1302.08 (1126.13-1358.70) | 1315.79 (1136.36-1390.45) | +1.1% | 70/70 | OVERLAP || +2.1 | OV
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1520.76-1524.39) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 66/65 | OVERLAP || +0.0 | OV
zeros L1 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L5 enc | 3125.00 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | -4.8% | 70/70 | OVERLAP || -4.8 | OV
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +5.0 | OV
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV

PGO verdicts: 6 SEPARATED, 18 OVERLAP (R16: 6/18). tL9d sliver persists OV (+4.9%, no exact touch this round); L0 PGO ~0 5th round; 8th straight 0-slower round.
