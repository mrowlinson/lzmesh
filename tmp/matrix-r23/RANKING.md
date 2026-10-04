# R23 RANKING (fresh tip matrix n=70 + PGO re-measure)

Tree: lanes/lane-4 @9a4c6fc0c (R22 land, 0 ships, H9 tip 3fec8aa3; enc 3fec8aa3, dec db4ae6b7).
Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0, pin taskpolicy-t0l0.
Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.
Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).

## R23 gap ranking (worst port deficit first)

rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R22 gap (R22#) | delta-pp
1 | mixed L9 enc | 112.51 (107.63-114.26) | 296.91 (274.85-301.20) | 117.98 | 311.33 | -62.1% | 70/70 | SEP Apple || -62.2% (#1) | +0.1
2 | text L9 enc | 87.90 (85.83-88.25) | 226.86 (217.56-228.73) | 92.17 | 237.88 | -61.3% | 70/70 | SEP Apple || -61.3% (#2) | +0.0
3 | mixed L5 enc | 140.29 (137.79-141.90) | 350.63 (341.53-356.13) | 147.10 | 367.66 | -60.0% | 70/70 | SEP Apple || -59.8% (#3) | -0.2
4 | mixed L1 enc | 185.74 (179.31-187.97) | 461.25 (449.64-464.68) | 194.76 | 483.66 | -59.7% | 70/70 | SEP Apple || -59.6% (#4) | -0.1
5 | text L1 enc | 137.10 (131.16-137.74) | 323.42 (317.28-326.37) | 143.76 | 339.13 | -57.6% | 70/70 | SEP Apple || -57.7% (#5) | +0.1
6 | text L5 enc | 106.13 (103.98-106.61) | 245.58 (241.46-247.04) | 111.29 | 257.51 | -56.8% | 70/70 | SEP Apple || -56.8% (#6) | +0.0
7 | mixed L1 dec | 1096.49 (968.99-1146.79) | 2450.98 (2314.81-2500.00) | 1149.75 | 2570.04 | -55.3% | 70/70 | SEP Apple || -55.3% (#7) | +0.0
8 | mixed L0 enc | 399.36 (377.64-411.18) | 862.07 (824.65-862.07) | 418.76 | 903.95 | -53.7% | 70/70 | SEP Apple || -53.5% (#8) | -0.2
9 | text L9 dec | 728.86 (708.02-737.46) | 1543.21 (1488.10-1553.77) | 764.27 | 1618.17 | -52.8% | 70/70 | SEP Apple || -52.8% (#9) | +0.0
10 | text L5 dec | 726.74 (704.23-735.29) | 1510.59 (1461.99-1534.69) | 762.04 | 1583.97 | -51.9% | 70/70 | SEP Apple || -52.0% (#11) | +0.1
11 | text L0 enc | 481.70 (393.70-488.28) | 943.73 (801.03-1077.59) | 505.10 | 989.57 | -49.0% | 70/70 | SEP Apple || -52.6% (#10) | +3.6
12 | mixed L9 dec | 1275.51 (1068.38-1344.09) | 2403.85 (2268.67-2450.98) | 1337.47 | 2520.62 | -46.9% | 70/70 | SEP Apple || -46.9% (#12) | +0.0
13 | mixed L5 dec | 1412.84 (1167.14-1524.39) | 2659.57 (2500.00-2659.57) | 1481.47 | 2788.76 | -46.9% | 70/70 | SEP Apple || -46.0% (#15) | -0.9
14 | text L1 dec | 746.27 (720.25-757.58) | 1404.49 (1375.37-1412.43) | 782.52 | 1472.71 | -46.9% | 70/70 | SEP Apple || -46.9% (#13) | +0.0
15 | mixed L0 dec | 1237.62 (1145.75-1250.00) | 2314.81 (2232.14-2314.81) | 1297.74 | 2427.25 | -46.5% | 70/70 | SEP Apple || -46.5% (#14) | +0.0
16 | zeros L1 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#17) | +0.0
17 | zeros L5 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#18) | +0.0
18 | text L0 dec | 1282.05 (1121.08-1302.08) | 2174.57 (1838.24-2475.25) | 1344.33 | 2280.20 | -41.0% | 70/70 | SEP Apple || -44.3% (#16) | +3.3
19 | zeros L0 enc | 1524.39 (1488.10-1524.39) | 1953.12 (1893.94-2016.13) | 1598.44 | 2047.99 | -22.0% | 70/70 | SEP Apple || -24.4% (#19) | +2.4
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (31250.00-62500.00) | 65536.00 | 32768.00 | +100.0% | 64/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2976.19-3125.00) | 905.80 (868.06-919.12) | 3120.76 | 949.80 | +228.6% | 70/70 | SEP port || +223.8% (#21) | +4.8
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (3110.12-5738.64) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

## R22-HOLD stability (R23 fresh n=70 vs R22 tip; both conventions)

rel% = (R23port-R22ref)/R22ref x100 (cross-run level shift); gap-pp = R23gap-R22gap (Apple-gap delta).
RECONFIRM = R23 tip-port median inside R22 tip-port band (0 ships, tip == bytes 3fec8aa3, expect ~0% rel).
gap-share pp = (R23port-R22tipport)/R23apple x100 (level shift as share of Apple level; 2nd convention).
UNMOVED = R23 tip-port band overlaps R22 tip-port band.

HOLD-reconfirm (R23 tip port vs R22 tip port; R22 tL9 V3 HOLD flagship tL9e banked, expect median inside):

- text L9 enc: R23 87.90 (85.83-88.25) vs R22 tip 87.89 (86.58-88.19): rel +0.0%, gap-share +0.0pp, median inside, bands overlap. RECONFIRM.

UNMOVED-check (R23 tip port vs R22 tip port; HOLD flagship above excluded):

- mixed L0 dec: R23 1237.62 (1145.75-1250.00) vs R22 1237.62 (1146.79-1250.00): rel +0.0%. UNMOVED.
- mixed L0 enc: R23 399.36 (377.64-411.18) vs R22 400.64 (376.39-409.84): rel -0.3%. UNMOVED.
- mixed L1 dec: R23 1096.49 (968.99-1146.79) vs R22 1096.49 (976.56-1157.41): rel +0.0%. UNMOVED.
- mixed L1 enc: R23 185.74 (179.31-187.97) vs R22 186.57 (180.87-188.00): rel -0.4%. UNMOVED.
- mixed L5 dec: R23 1412.84 (1167.14-1524.39) vs R22 1436.78 (1190.48-1506.02): rel -1.7%. UNMOVED.
- mixed L5 enc: R23 140.29 (137.79-141.90) vs R22 140.29 (138.11-142.05): rel +0.0%. UNMOVED.
- mixed L9 dec: R23 1275.51 (1068.38-1344.09) vs R22 1275.51 (1059.32-1344.09): rel +0.0%. UNMOVED.
- mixed L9 enc: R23 112.51 (107.63-114.26) vs R22 112.36 (107.76-114.27): rel +0.1%. UNMOVED.
- text L0 dec: R23 1282.05 (1121.08-1302.08) vs R22 1278.78 (1121.08-1302.08): rel +0.3%. UNMOVED.
- text L0 enc: R23 481.70 (393.70-488.28) vs R22 471.32 (392.40-488.28): rel +2.2%. UNMOVED.
- text L1 dec: R23 746.27 (720.25-757.58) vs R22 746.27 (722.54-757.58): rel +0.0%. UNMOVED.
- text L1 enc: R23 137.10 (131.16-137.74) vs R22 137.14 (135.65-137.82): rel -0.0%. UNMOVED.
- text L5 dec: R23 726.74 (704.23-735.29) vs R22 726.74 (708.22-735.29): rel +0.0%. UNMOVED.
- text L5 enc: R23 106.13 (103.98-106.61) vs R22 106.16 (104.55-106.61): rel -0.0%. UNMOVED.
- text L9 dec: R23 728.86 (708.02-737.46) vs R22 728.86 (712.25-737.46): rel +0.0%. UNMOVED.
- zeros L0 dec: R23 62500.00 (62500.00-62500.00) vs R22 62500.00 (62500.00-62500.00): rel +0.0%. UNMOVED.
- zeros L0 enc: R23 1524.39 (1488.10-1524.39) vs R22 1524.39 (1453.49-1524.39): rel +0.0%. UNMOVED.
- zeros L1 dec: R23 31250.00 (31250.00-62500.00) vs R22 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L1 enc: R23 2976.19 (2976.19-3125.00) vs R22 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L5 dec: R23 31250.00 (31250.00-62500.00) vs R22 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L5 enc: R23 2976.19 (2976.19-3125.00) vs R22 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L9 dec: R23 31250.00 (31250.00-62500.00) vs R22 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L9 enc: R23 2976.19 (2976.19-3125.00) vs R22 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || R22 uplift | R22 v
text L0 enc | 486.38 (475.56-488.28) | 481.70 (473.40-483.56) | -1.0% | 70/70 | OVERLAP || -1.2 | OV
text L1 enc | 137.21 (135.13-137.74) | 151.75 (149.78-152.26) | +10.6% | 70/70 | SEPARATED(opt faster) || +10.7 | OV
text L5 enc | 106.22 (105.34-106.66) | 110.77 (109.94-111.46) | +4.3% | 70/70 | SEPARATED(opt faster) || +4.1 | OV
text L9 enc | 87.90 (87.10-88.25) | 91.46 (90.55-91.98) | +4.0% | 70/70 | SEPARATED(opt faster) || +4.0 | OV
text L0 dec | 1295.34 (1250.00-1302.08) | 1288.66 (1256.28-1295.34) | -0.5% | 70/70 | OVERLAP || -0.5 | OV
text L1 dec | 746.27 (720.46-757.58) | 765.70 (730.99-779.06) | +2.6% | 70/70 | OVERLAP || +2.6 | OV
text L5 dec | 728.86 (710.23-735.29) | 773.99 (733.14-786.16) | +6.2% | 70/70 | OVERLAP || +6.0 | OV
text L9 dec | 727.80 (702.05-737.68) | 771.60 (739.64-783.70) | +6.0% | 70/70 | SEPARATED(opt faster) || +5.5 | OV
mixed L0 enc | 405.84 (384.62-412.54) | 394.32 (370.92-412.82) | -2.8% | 70/70 | OVERLAP || -3.2 | OV
mixed L1 enc | 186.29 (179.01-188.57) | 196.54 (190.55-198.10) | +5.5% | 70/70 | SEPARATED(opt faster) || +5.3 | OV
mixed L5 enc | 140.92 (139.49-142.06) | 149.08 (144.64-149.88) | +5.8% | 70/70 | SEPARATED(opt faster) || +5.7 | OV
mixed L9 enc | 113.28 (110.32-114.47) | 118.15 (114.47-119.74) | +4.3% | 70/70 | OVERLAP || +3.7 | OV
mixed L0 dec | 1237.62 (1190.48-1250.00) | 1237.62 (1201.92-1237.62) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
mixed L1 dec | 1106.19 (984.25-1157.41) | 1126.13 (984.25-1201.92) | +1.8% | 70/70 | OVERLAP || +2.3 | OV
mixed L5 dec | 1436.78 (1225.49-1524.39) | 1488.10 (1262.63-1602.56) | +3.6% | 70/70 | OVERLAP || +5.3 | OV
mixed L9 dec | 1275.51 (1126.13-1344.09) | 1358.70 (1145.75-1438.45) | +6.5% | 70/70 | OVERLAP || +7.0 | OV
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1524.39-1524.39) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L1 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || -2.4 | OV
zeros L5 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 64/65 | OVERLAP || +0.0 | OV
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV

PGO verdicts: 6 SEPARATED, 18 OVERLAP (R22: 5/19). 0 slower (14th straight 0-slower round).
tL9d OV->SEP +6.0 (exact-touch sliver RESOLVED: base hi 737.68 < opt lo 739.64, margin 1.96); mL9e OV 5th round +4.3 (EXACT-touch: opt lo 114.47 == base hi 114.47, suspect-base:run1.tsv).

## PGO under extended-warmup rule (prospective re-derivation, n=60, droprep1.py + verbatim cmp.py)

Rule pre-registered DROP-r23-matrix-3-methodology BEFORE PGO submit. R21/R22 verdicts stand.

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || std-rig uplift | std v
text L0 enc | 487.33 (475.56-488.28) | 482.63 (478.84-483.56) | -1.0% | 60/60 | OVERLAP || -1.0 | OV
text L1 enc | 137.36 (136.84-137.75) | 151.93 (151.06-152.36) | +10.6% | 60/60 | SEPARATED(opt faster) || +10.6 | SEP
text L5 enc | 106.29 (105.39-106.66) | 110.82 (110.18-111.46) | +4.3% | 60/60 | SEPARATED(opt faster) || +4.3 | SEP
text L9 enc | 87.97 (87.22-88.25) | 91.63 (91.10-91.98) | +4.2% | 60/60 | SEPARATED(opt faster) || +4.0 | SEP
text L0 dec | 1295.34 (1255.65-1302.08) | 1292.00 (1256.28-1295.34) | -0.3% | 60/60 | OVERLAP || -0.5 | OV
text L1 dec | 748.50 (735.29-757.58) | 771.60 (750.75-781.25) | +3.1% | 60/60 | OVERLAP || +2.6 | OV
text L5 dec | 729.93 (718.39-735.29) | 777.61 (748.50-786.16) | +6.5% | 60/60 | SEPARATED(opt faster) || +6.2 | OV
text L9 dec | 728.86 (702.05-739.64) | 773.99 (744.05-783.70) | +6.2% | 60/60 | SEPARATED(opt faster) || +6.0 | SEP
mixed L0 enc | 407.83 (396.83-412.54) | 394.32 (388.20-415.28) | -3.3% | 60/60 | OVERLAP || -2.8 | OV
mixed L1 enc | 186.85 (179.01-188.82) | 196.85 (193.20-198.10) | +5.4% | 60/60 | SEPARATED(opt faster) || +5.5 | SEP
mixed L5 enc | 141.08 (140.12-142.21) | 149.34 (147.41-149.88) | +5.9% | 60/60 | SEPARATED(opt faster) || +5.8 | SEP
mixed L9 enc | 113.58 (112.30-114.47) | 118.26 (116.81-119.85) | +4.1% | 60/60 | SEPARATED(opt faster) || +4.3 | OV
mixed L0 dec | 1237.62 (1190.48-1250.00) | 1237.62 (1224.30-1237.62) | +0.0% | 60/60 | OVERLAP || +0.0 | OV
mixed L1 dec | 1116.07 (1024.59-1157.41) | 1136.36 (1033.06-1201.92) | +1.8% | 60/60 | OVERLAP || +1.8 | OV
mixed L5 dec | 1453.49 (1288.66-1524.39) | 1515.21 (1315.79-1602.56) | +4.2% | 60/60 | OVERLAP || +3.6 | OV
mixed L9 dec | 1288.66 (1178.14-1345.55) | 1373.63 (1213.59-1453.49) | +6.6% | 60/60 | OVERLAP || +6.5 | OV
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1524.39-1524.39) | +0.0% | 60/60 | OVERLAP || +0.0 | OV
zeros L1 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OV
zeros L5 enc | 2976.19 (2976.19-3125.00) | 3050.60 (2976.19-3125.00) | +2.5% | 60/60 | OVERLAP || +0.0 | OV
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OV
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 54/55 | OVERLAP || +0.0 | OV
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OV
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OV
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OV

drop-1 verdicts: 8 SEPARATED, 16 OVERLAP, 0 slower. mL9e OV->SEP flip 3/3 rounds (+4.1, margin 2.34 vs 1.15/1.81); same 8 SEP cells as R21/R22 drop-1. Matrix uniformity: 0 flips under drop-1 (23/1 both ways).
