# R20 RANKING (fresh tip matrix n=70 + PGO re-measure)

Tree: lanes/lane-4 @b1998617f (R19 land, 0 ships, H9 tip 3fec8aa3; enc 3fec8aa3, dec db4ae6b7).
Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0, pin taskpolicy-t0l0.
Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.
Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).

## R20 gap ranking (worst port deficit first)

rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R19 gap (R19#) | delta-pp
1 | mixed L9 enc | 112.41 (107.47-114.36) | 296.21 (278.40-301.20) | 117.87 | 310.60 | -62.1% | 70/70 | SEP Apple || -61.9% (#1) | -0.2
2 | text L9 enc | 87.97 (85.16-88.34) | 226.86 (222.33-228.33) | 92.24 | 237.88 | -61.2% | 70/70 | SEP Apple || -61.2% (#2) | +0.0
3 | mixed L5 enc | 140.45 (136.58-142.06) | 349.16 (339.67-355.21) | 147.27 | 366.12 | -59.8% | 70/70 | SEP Apple || -59.8% (#3) | +0.0
4 | mixed L1 enc | 185.74 (178.07-187.97) | 460.41 (432.53-464.68) | 194.76 | 482.77 | -59.7% | 70/70 | SEP Apple || -59.4% (#4) | -0.3
5 | text L1 enc | 136.95 (135.03-137.74) | 324.25 (316.30-326.37) | 143.60 | 340.00 | -57.8% | 70/70 | SEP Apple || -57.7% (#5) | -0.1
6 | text L5 enc | 106.16 (104.42-106.66) | 245.34 (234.24-247.04) | 111.32 | 257.26 | -56.7% | 70/70 | SEP Apple || -56.8% (#6) | +0.1
7 | mixed L1 dec | 1096.49 (968.99-1157.41) | 2450.98 (2272.73-2455.88) | 1149.75 | 2570.04 | -55.3% | 70/70 | SEP Apple || -55.7% (#7) | +0.4
8 | text L0 enc | 474.38 (393.02-489.24) | 1037.34 (871.08-1082.25) | 497.42 | 1087.73 | -54.3% | 70/70 | SEP Apple || -49.8% (#11) | -4.5
9 | mixed L0 enc | 400.64 (381.10-410.11) | 862.07 (853.88-862.07) | 420.10 | 903.95 | -53.5% | 70/70 | SEP Apple || -53.5% (#8) | +0.0
10 | text L9 dec | 721.50 (697.74-737.46) | 1543.21 (1506.02-1552.80) | 756.55 | 1618.17 | -53.2% | 70/70 | SEP Apple || -52.8% (#9) | -0.4
11 | text L5 dec | 726.74 (708.02-735.29) | 1506.02 (1453.49-1533.74) | 762.04 | 1579.18 | -51.7% | 70/70 | SEP Apple || -52.1% (#10) | +0.4
12 | mixed L5 dec | 1396.69 (1167.14-1506.02) | 2659.57 (2500.00-2659.57) | 1464.54 | 2788.76 | -47.5% | 70/70 | SEP Apple || -47.8% (#12) | +0.3
13 | mixed L9 dec | 1275.51 (1059.32-1344.09) | 2403.85 (2272.73-2450.98) | 1337.47 | 2520.62 | -46.9% | 70/70 | SEP Apple || -46.4% (#15) | -0.5
14 | text L1 dec | 746.27 (718.64-755.29) | 1404.49 (1379.71-1412.43) | 782.52 | 1472.71 | -46.9% | 70/70 | SEP Apple || -46.9% (#13) | +0.0
15 | text L0 dec | 1250.00 (1121.08-1302.08) | 2347.88 (1984.13-2475.25) | 1310.72 | 2461.93 | -46.8% | 70/70 | SEP Apple || -44.2% (#16) | -2.6
16 | mixed L0 dec | 1237.62 (1144.72-1250.00) | 2314.81 (2232.14-2314.81) | 1297.74 | 2427.25 | -46.5% | 70/70 | SEP Apple || -46.5% (#14) | +0.0
17 | zeros L1 enc | 2976.19 (2840.91-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#17) | +0.0
18 | zeros L5 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#18) | +0.0
19 | zeros L0 enc | 1524.39 (1488.10-1524.39) | 1953.12 (1893.94-2016.13) | 1598.44 | 2047.99 | -22.0% | 70/70 | SEP Apple || -24.4% (#19) | +2.4
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (30208.33-62500.00) | 65536.00 | 32768.00 | +100.0% | 64/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2976.19-3125.00) | 912.46 (868.06-961.54) | 3120.76 | 956.78 | +226.2% | 70/70 | SEP port || +219.0% (#21) | +7.2
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2840.91-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2962.66-6250.00) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

## R19-HOLD/KILL stability (R20 fresh n=70 vs R19 tip; both conventions)

rel% = (R20port-R19ref)/R19ref x100 (cross-run level shift); gap-pp = R20gap-R19gap (Apple-gap delta).
RECONFIRM = R20 tip-port median inside R19 tip-port band (0 ships, tip == bytes 3fec8aa3, expect ~0% rel).
gap-share pp = (R20port-R19tipport)/R20apple x100 (level shift as share of Apple level; 2nd convention).
UNMOVED = R20 tip-port band overlaps R19 tip-port band.

HOLD-reconfirm (R20 tip port vs R19 tip port; R19 mL9 V1 HOLD flagship mL9e banked, expect median inside):

- mixed L9 enc: R20 112.41 (107.47-114.36) vs R19 tip 112.77 (107.85-114.16): rel -0.3%, gap-share -0.1pp, median inside, bands overlap. RECONFIRM.

KILL-reconfirm (R20 tip port vs R19 tip port; R19 tL9 E3 KILL flagship tL9e banked, expect median inside):

- text L9 enc: R20 87.97 (85.16-88.34) vs R19 tip 88.00 (86.71-88.28): rel -0.0%, gap-share -0.0pp, median inside, bands overlap. RECONFIRM.

UNMOVED-check (R20 tip port vs R19 tip port; HOLD/KILL flagships above excluded):

- mixed L0 dec: R20 1237.62 (1144.72-1250.00) vs R19 1237.62 (1145.75-1250.00): rel +0.0%. UNMOVED.
- mixed L0 enc: R20 400.64 (381.10-410.11) vs R19 400.64 (381.10-412.54): rel +0.0%. UNMOVED.
- mixed L1 dec: R20 1096.49 (968.99-1157.41) vs R19 1086.96 (976.56-1157.41): rel +0.9%. UNMOVED.
- mixed L1 enc: R20 185.74 (178.07-187.97) vs R19 186.43 (181.40-188.25): rel -0.4%. UNMOVED.
- mixed L5 dec: R20 1396.69 (1167.14-1506.02) vs R19 1388.89 (1168.22-1506.02): rel +0.6%. UNMOVED.
- mixed L5 enc: R20 140.45 (136.58-142.06) vs R19 140.61 (138.43-142.21): rel -0.1%. UNMOVED.
- mixed L9 dec: R20 1275.51 (1059.32-1344.09) vs R19 1288.66 (1059.32-1344.09): rel -1.0%. UNMOVED.
- text L0 dec: R20 1250.00 (1121.08-1302.08) vs R19 1265.83 (1054.85-1302.08): rel -1.3%. UNMOVED.
- text L0 enc: R20 474.38 (393.02-489.24) vs R19 476.64 (392.46-488.28): rel -0.5%. UNMOVED.
- text L1 dec: R20 746.27 (718.64-755.29) vs R19 746.27 (720.46-755.52): rel +0.0%. UNMOVED.
- text L1 enc: R20 136.95 (135.03-137.74) vs R19 137.29 (135.86-137.82): rel -0.2%. UNMOVED.
- text L5 dec: R20 726.74 (708.02-735.29) vs R19 725.69 (706.21-735.29): rel +0.1%. UNMOVED.
- text L5 enc: R20 106.16 (104.42-106.66) vs R19 106.25 (104.95-106.56): rel -0.1%. UNMOVED.
- text L9 dec: R20 721.50 (697.74-737.46) vs R19 728.86 (712.25-737.68): rel -1.0%. UNMOVED.
- zeros L0 dec: R20 62500.00 (62500.00-62500.00) vs R19 62500.00 (62500.00-62500.00): rel +0.0%. UNMOVED.
- zeros L0 enc: R20 1524.39 (1488.10-1524.39) vs R19 1524.39 (1488.10-1524.39): rel +0.0%. UNMOVED.
- zeros L1 dec: R20 31250.00 (31250.00-62500.00) vs R19 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L1 enc: R20 2976.19 (2840.91-3125.00) vs R19 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L5 dec: R20 31250.00 (31250.00-62500.00) vs R19 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L5 enc: R20 2976.19 (2976.19-3125.00) vs R19 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L9 dec: R20 31250.00 (31250.00-62500.00) vs R19 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L9 enc: R20 2976.19 (2976.19-3125.00) vs R19 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.

## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || R19 uplift | R19 v
text L0 enc | 487.33 (481.70-489.24) | 482.63 (475.29-484.50) | -1.0% | 70/70 | OVERLAP || -1.2 | OV
text L0 dec | 1295.34 (1256.28-1302.08) | 1288.66 (1256.28-1295.34) | -0.5% | 70/70 | OVERLAP || -0.3 | OV
text L1 enc | 137.21 (135.27-137.67) | 151.84 (149.61-152.35) | +10.7% | 70/70 | SEPARATED(opt faster) || +10.7 | SEP
text L1 dec | 746.27 (718.39-757.58) | 765.70 (730.57-778.82) | +2.6% | 70/70 | OVERLAP || +2.4 | OV
text L5 enc | 106.36 (105.61-106.75) | 110.82 (110.08-111.41) | +4.2% | 70/70 | SEPARATED(opt faster) || +4.1 | SEP
text L5 dec | 726.74 (710.23-735.29) | 771.60 (733.14-783.70) | +6.2% | 70/70 | OVERLAP || +6.2 | OV
text L9 enc | 87.94 (87.32-88.28) | 91.47 (90.67-91.95) | +4.0% | 70/70 | SEPARATED(opt faster) || +4.0 | SEP
text L9 dec | 728.86 (712.25-739.64) | 771.60 (739.64-786.16) | +5.9% | 70/70 | OVERLAP || +6.0 | OV
mixed L0 enc | 405.19 (383.32-411.32) | 394.32 (372.02-404.66) | -2.7% | 70/70 | OVERLAP || -3.0 | OV
mixed L0 dec | 1237.62 (1201.92-1250.00) | 1225.49 (1201.92-1237.62) | -1.0% | 70/70 | OVERLAP || -1.0 | OV
mixed L1 enc | 186.85 (182.96-188.82) | 196.54 (190.52-198.13) | +5.2% | 70/70 | SEPARATED(opt faster) || +5.5 | SEP
mixed L1 dec | 1101.34 (983.48-1157.41) | 1126.13 (984.25-1201.92) | +2.3% | 70/70 | OVERLAP || +4.5 | OV
mixed L5 enc | 141.24 (139.66-142.05) | 149.08 (144.34-149.88) | +5.5% | 70/70 | SEPARATED(opt faster) || +5.4 | SEP
mixed L5 dec | 1436.78 (1225.49-1524.39) | 1488.10 (1262.63-1602.56) | +3.6% | 70/70 | OVERLAP || +4.1 | OV
mixed L9 enc | 113.53 (110.42-114.58) | 118.04 (114.35-119.27) | +4.0% | 70/70 | OVERLAP || +4.0 | OV
mixed L9 dec | 1256.31 (1126.13-1344.09) | 1344.09 (1136.36-1436.78) | +7.0% | 70/70 | OVERLAP || +5.4 | OV
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1488.10-1524.39) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 67/68 | OVERLAP || +0.0 | OV
zeros L1 enc | 3050.60 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | -2.4% | 70/70 | OVERLAP || +0.0 | OV
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L5 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || -4.8 | OV
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 enc | 3125.00 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | -4.8% | 70/70 | OVERLAP || +0.0 | OV
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0 | OV

PGO verdicts: 5 SEPARATED, 19 OVERLAP (R19: 5/19). mL9e OV 2nd round (+4.0, bands overlap 114.35<114.58); tL9d sliver touches EXACTLY (739.64==739.64) yet OV.
