# R19 RANKING (fresh tip matrix n=70 + PGO re-measure)

Tree: lanes/lane-4 @abdcc25b9 (R18 land, 1 ship H9 mL9e 3fec8aa3; enc 3fec8aa3, dec db4ae6b7).
Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0, pin taskpolicy-t0l0.
Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.
Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).

## R19 gap ranking (worst port deficit first)

rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R18 gap (R18#) | delta-pp
1 | mixed L9 enc | 112.77 (107.85-114.16) | 296.21 (278.96-301.20) | 118.25 | 310.60 | -61.9% | 70/70 | SEP Apple || -63.4% (#1) | +1.5
2 | text L9 enc | 88.00 (86.71-88.28) | 226.55 (219.80-228.52) | 92.27 | 237.55 | -61.2% | 70/70 | SEP Apple || -61.5% (#4) | +0.3
3 | mixed L5 enc | 140.61 (138.43-142.21) | 350.14 (342.37-353.21) | 147.44 | 367.15 | -59.8% | 70/70 | SEP Apple || -61.9% (#3) | +2.1
4 | mixed L1 enc | 186.43 (181.40-188.25) | 459.56 (444.84-464.68) | 195.49 | 481.88 | -59.4% | 70/70 | SEP Apple || -62.3% (#2) | +2.9
5 | text L1 enc | 137.29 (135.86-137.82) | 324.68 (320.51-326.37) | 143.96 | 340.45 | -57.7% | 70/70 | SEP Apple || -57.2% (#5) | -0.5
6 | text L5 enc | 106.25 (104.95-106.56) | 245.82 (241.79-247.28) | 111.41 | 257.76 | -56.8% | 70/70 | SEP Apple || -56.7% (#6) | -0.1
7 | mixed L1 dec | 1086.96 (976.56-1157.41) | 2450.98 (2314.81-2450.98) | 1139.76 | 2570.04 | -55.7% | 70/70 | SEP Apple || -56.0% (#7) | +0.3
8 | mixed L0 enc | 400.64 (381.10-412.54) | 862.07 (856.16-862.67) | 420.10 | 903.95 | -53.5% | 70/70 | SEP Apple || -53.8% (#9) | +0.3
9 | text L9 dec | 728.86 (712.25-737.68) | 1543.21 (1496.11-1562.50) | 764.27 | 1618.17 | -52.8% | 70/70 | SEP Apple || -53.0% (#10) | +0.2
10 | text L5 dec | 725.69 (706.21-735.29) | 1515.15 (1461.99-1533.74) | 760.94 | 1588.75 | -52.1% | 70/70 | SEP Apple || -52.1% (#11) | +0.0
11 | text L0 enc | 476.64 (392.46-488.28) | 949.36 (868.06-1082.25) | 499.79 | 995.48 | -49.8% | 70/70 | SEP Apple || -54.6% (#8) | +4.8
12 | mixed L5 dec | 1388.89 (1168.22-1506.02) | 2659.57 (2500.00-2659.57) | 1456.36 | 2788.76 | -47.8% | 70/70 | SEP Apple || -47.2% (#13) | -0.6
13 | text L1 dec | 746.27 (720.46-755.52) | 1404.49 (1396.65-1412.43) | 782.52 | 1472.71 | -46.9% | 70/70 | SEP Apple || -47.4% (#12) | +0.5
14 | mixed L0 dec | 1237.62 (1145.75-1250.00) | 2314.81 (2272.73-2314.81) | 1297.74 | 2427.25 | -46.5% | 70/70 | SEP Apple || -46.5% (#15) | +0.0
15 | mixed L9 dec | 1288.66 (1059.32-1344.09) | 2403.85 (2232.14-2450.98) | 1351.26 | 2520.62 | -46.4% | 70/70 | SEP Apple || -46.5% (#16) | +0.1
16 | text L0 dec | 1265.83 (1054.85-1302.08) | 2270.30 (1984.13-2475.25) | 1327.32 | 2380.58 | -44.2% | 70/70 | SEP Apple || -47.0% (#14) | +2.8
17 | zeros L1 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5681.82) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#17) | +0.0
18 | zeros L5 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#18) | +0.0
19 | zeros L0 enc | 1524.39 (1488.10-1524.39) | 2016.13 (1953.12-2016.13) | 1598.44 | 2114.07 | -24.4% | 70/70 | SEP Apple || -23.8% (#19) | -0.6
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (30208.33-62500.00) | 65536.00 | 32768.00 | +100.0% | 65/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2976.19-3125.00) | 932.84 (904.50-961.54) | 3120.76 | 978.15 | +219.0% | 70/70 | SEP port || +228.6% (#21) | -9.6
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2962.66-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5738.64) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (3125.00-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

## R18-ship stability (R19 fresh n=70 vs R18 H9 A/B-new + R18 tip; both conventions)

rel% = (R19port-R18ref)/R18ref x100 (cross-run level shift); gap-pp = R19gap-R18gap (Apple-gap delta).
CONFIRM = R19 tip-port median inside R18 H9 abh9 bnew band (tip == shipped bytes 3fec8aa3, expect ~0% rel).
gap-share pp = (R19port-R18tipport)/R19apple x100 (ship gain as share of Apple level; 2nd convention).
UNCHANGED = R19 tip-port band overlaps R18 tip-port band (UNMOVED rule: HOLD cells are
untouched paths; median-inside reported alongside for scale).
UNMOVED = R19 tip-port band overlaps R18 tip-port band (all other cells).

SHIP-CONFIRM (R19 tip port vs R18 H9 abh9 bnew; H9 mL9e shipped, expect median inside):

- mixed L9 enc: R19 112.77 (107.85-114.16) vs H9 bnew 113.84 (109.30-114.68): rel -0.9%, gap-share +2.1pp, median inside. CONFIRM.

SHIP-COGAIN (R19 tip port vs R18 H9 abh9 bnew; H9 co-gains mL1e/mL5e, expect median inside):

- mixed L1 enc: R19 186.43 (181.40-188.25) vs H9 bnew 186.29 (179.44-188.54): rel +0.1%, gap-share +2.9pp, median inside. CONFIRM.
- mixed L5 enc: R19 140.61 (138.43-142.21) vs H9 bnew 140.45 (138.21-142.30): rel +0.1%, gap-share +2.4pp, median inside. CONFIRM.

HOLD-check (R19 tip port vs R18 tip port; R18 tL9 HOLD unmerged, expect overlap):

- text L9 enc: R19 88.00 (86.71-88.28) vs R18 tip 87.08 (83.67-87.66): rel +1.1%, bands overlap, median OUTSIDE; D21b tip-base 87.41 (86.31-87.72): median OUTSIDE. UNCHANGED.

UNMOVED-check (R19 tip port vs R18 tip port; ship+HOLD cells above excluded):

- mixed L0 dec: R19 1237.62 (1145.75-1250.00) vs R18 1237.62 (1167.14-1250.00): rel +0.0%. UNMOVED.
- mixed L0 enc: R19 400.64 (381.10-412.54) vs R18 398.09 (381.10-407.30): rel +0.6%. UNMOVED.
- mixed L1 dec: R19 1086.96 (976.56-1157.41) vs R18 1077.59 (975.81-1137.41): rel +0.9%. UNMOVED.
- mixed L5 dec: R19 1388.89 (1168.22-1506.02) vs R18 1388.89 (1188.25-1488.10): rel +0.0%. UNMOVED.
- mixed L9 dec: R19 1288.66 (1059.32-1344.09) vs R18 1262.76 (1059.32-1344.09): rel +2.1%. UNMOVED.
- text L0 dec: R19 1265.83 (1054.85-1302.08) vs R18 1256.28 (1121.08-1302.08): rel +0.8%. UNMOVED.
- text L0 enc: R19 476.64 (392.46-488.28) vs R18 470.37 (393.70-487.33): rel +1.3%. UNMOVED.
- text L1 dec: R19 746.27 (720.46-755.52) vs R18 738.55 (698.13-755.29): rel +1.0%. UNMOVED.
- text L1 enc: R19 137.29 (135.86-137.82) vs R18 139.04 (129.13-139.98): rel -1.3%. UNMOVED.
- text L5 dec: R19 725.69 (706.21-735.29) vs R18 725.69 (699.89-735.29): rel +0.0%. UNMOVED.
- text L5 enc: R19 106.25 (104.95-106.56) vs R18 106.25 (101.97-106.89): rel +0.0%. UNMOVED.
- text L9 dec: R19 728.86 (712.25-737.68) vs R18 720.46 (699.89-737.46): rel +1.2%. UNMOVED.
- zeros L0 dec: R19 62500.00 (62500.00-62500.00) vs R18 62500.00 (62500.00-62500.00): rel +0.0%. UNMOVED.
- zeros L0 enc: R19 1524.39 (1488.10-1524.39) vs R18 1488.10 (1420.45-1524.39): rel +2.4%. UNMOVED.
- zeros L1 dec: R19 31250.00 (31250.00-62500.00) vs R18 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L1 enc: R19 2976.19 (2976.19-3125.00) vs R18 2976.19 (2840.91-3125.00): rel +0.0%. UNMOVED.
- zeros L5 dec: R19 31250.00 (31250.00-62500.00) vs R18 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L5 enc: R19 2976.19 (2976.19-3125.00) vs R18 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L9 dec: R19 31250.00 (31250.00-62500.00) vs R18 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L9 enc: R19 2976.19 (2976.19-3125.00) vs R18 2976.19 (2840.91-3125.00): rel +0.0%. UNMOVED.

## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || R18 uplift | R18 v
text L0 enc | 486.38 (477.10-488.28) | 480.77 (475.29-484.50) | -1.2% | 70/70 | OVERLAP || -1.0 | OV
text L0 dec | 1295.34 (1250.00-1302.08) | 1292.00 (1255.65-1295.34) | -0.3% | 70/70 | OVERLAP || -0.5 | OV
text L1 enc | 137.21 (135.13-137.74) | 151.84 (149.69-152.35) | +10.7% | 70/70 | SEPARATED(opt faster) || +7.1 | SEP
text L1 dec | 746.27 (718.39-757.58) | 764.53 (732.92-778.82) | +2.4% | 70/70 | OVERLAP || +2.6 | OV
text L5 enc | 106.29 (105.70-106.70) | 110.62 (109.97-111.17) | +4.1% | 70/70 | SEPARATED(opt faster) || +2.4 | SEP
text L5 dec | 728.86 (712.05-735.29) | 773.99 (733.14-786.16) | +6.2% | 70/70 | OVERLAP || +5.9 | OV
text L9 enc | 87.90 (87.14-88.31) | 91.44 (90.58-91.95) | +4.0% | 70/70 | SEPARATED(opt faster) || +3.0 | SEP
text L9 dec | 727.80 (708.22-739.64) | 771.60 (739.43-786.16) | +6.0% | 70/70 | OVERLAP || +5.5 | OV
mixed L0 enc | 406.51 (383.44-412.54) | 394.32 (371.91-412.82) | -3.0% | 70/70 | OVERLAP || -3.8 | OV
mixed L0 dec | 1237.62 (1200.78-1250.00) | 1225.49 (1201.92-1237.62) | -1.0% | 70/70 | OVERLAP || -2.0 | OV
mixed L1 enc | 186.57 (181.69-188.57) | 196.85 (190.26-198.10) | +5.5% | 70/70 | SEPARATED(opt faster) || +8.9 | SEP
mixed L1 dec | 1077.59 (939.15-1157.41) | 1126.13 (984.25-1201.92) | +4.5% | 70/70 | OVERLAP || +0.9 | OV
mixed L5 enc | 141.24 (139.46-142.37) | 148.90 (143.84-149.88) | +5.4% | 70/70 | SEPARATED(opt faster) || +5.8 | SEP
mixed L5 dec | 1420.45 (1236.41-1524.39) | 1479.34 (1261.36-1602.56) | +4.1% | 70/70 | OVERLAP || +4.1 | OV
mixed L9 enc | 113.38 (110.42-114.36) | 117.92 (113.63-119.40) | +4.0% | 70/70 | OVERLAP || +4.8 | SEP
mixed L9 dec | 1275.64 (1126.13-1345.55) | 1344.09 (1136.36-1436.78) | +5.4% | 70/70 | OVERLAP || +6.0 | OV
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1520.76-1524.39) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 63/66 | OVERLAP || +0.0 | OV
zeros L1 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || -2.4 | OV
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L5 enc | 3125.00 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | -4.8% | 70/70 | OVERLAP || -2.4 | OV
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || -4.8 | OV
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV

PGO verdicts: 5 SEPARATED, 19 OVERLAP (R18: 6/18). mL9e SEP->OV flip on run9-opt transient (reps 104-113 vs 114-120 elsewhere); uplift +4.8->+4.0, median gain intact.
