# R24 RANKING (fresh ship-tip matrix n=70 + PGO reprice)

Tree: lanes/lane-4 @add6cd20d (R23 land, tL9d D1P4 SHIP dec 0dae2df4 in tip; enc 3fec8aa3).
Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0, pin taskpolicy-t0l0.
Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.
Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).

## R24 gap ranking (worst port deficit first)

rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R23 gap (R23#) | delta-pp
1 | mixed L9 enc | 111.51 (106.19-113.75) | 295.51 (276.55-301.20) | 116.93 | 309.86 | -62.3% | 70/70 | SEP Apple || -62.1% (#1) | -0.2
2 | text L9 enc | 87.80 (83.83-88.28) | 226.55 (217.56-228.31) | 92.06 | 237.55 | -61.2% | 70/70 | SEP Apple || -61.3% (#2) | +0.1
3 | mixed L5 enc | 140.13 (135.22-141.90) | 348.19 (335.03-356.13) | 146.94 | 365.10 | -59.8% | 70/70 | SEP Apple || -60.0% (#3) | +0.2
4 | mixed L1 enc | 185.87 (179.57-189.11) | 457.88 (440.14-464.68) | 194.90 | 480.12 | -59.4% | 70/70 | SEP Apple || -59.7% (#4) | +0.3
5 | text L1 enc | 137.32 (132.35-138.27) | 324.04 (311.68-326.37) | 143.99 | 339.78 | -57.6% | 70/70 | SEP Apple || -57.6% (#5) | +0.0
6 | text L5 enc | 105.62 (102.00-106.20) | 245.70 (237.06-247.06) | 110.75 | 257.64 | -57.0% | 70/70 | SEP Apple || -56.8% (#6) | -0.2
7 | text L0 enc | 474.83 (394.94-488.38) | 1033.06 (845.95-1078.05) | 497.90 | 1083.24 | -54.0% | 70/70 | SEP Apple || -49.0% (#11) | -5.0
8 | mixed L0 enc | 396.20 (379.71-406.11) | 862.07 (833.33-862.07) | 415.45 | 903.95 | -54.0% | 70/70 | SEP Apple || -53.7% (#8) | -0.3
9 | mixed L1 dec | 1168.22 (1059.32-1262.63) | 2403.85 (2310.61-2450.98) | 1224.97 | 2520.62 | -51.4% | 70/70 | SEP Apple || -55.3% (#7) | +3.9
10 | text L9 dec | 818.33 (769.23-836.12) | 1543.21 (1497.01-1552.80) | 858.08 | 1618.17 | -47.0% | 70/70 | SEP Apple || -52.8% (#9) | +5.8
11 | text L0 dec | 1275.51 (1141.55-1315.79) | 2380.95 (1984.13-2475.25) | 1337.47 | 2496.61 | -46.4% | 70/70 | SEP Apple || -41.0% (#18) | -5.4
12 | text L5 dec | 823.73 (798.47-833.33) | 1519.77 (1461.99-1533.74) | 863.74 | 1593.59 | -45.8% | 70/70 | SEP Apple || -51.9% (#10) | +6.1
13 | mixed L0 dec | 1262.63 (1167.14-1275.51) | 2314.81 (2232.14-2314.81) | 1323.96 | 2427.25 | -45.5% | 70/70 | SEP Apple || -46.5% (#15) | +1.0
14 | zeros L1 enc | 2976.19 (2962.66-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#16) | +0.0
15 | zeros L5 enc | 2976.19 (2840.91-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#17) | +0.0
16 | text L1 dec | 827.81 (793.65-841.75) | 1404.49 (1341.26-1412.43) | 868.02 | 1472.71 | -41.1% | 70/70 | SEP Apple || -46.9% (#14) | +5.8
17 | mixed L5 dec | 1582.28 (1342.66-1666.67) | 2659.57 (2500.00-2717.39) | 1659.14 | 2788.76 | -40.5% | 70/70 | SEP Apple || -46.9% (#13) | +6.4
18 | mixed L9 dec | 1428.62 (1213.59-1562.50) | 2381.17 (2272.73-2450.98) | 1498.02 | 2496.84 | -40.0% | 70/70 | SEP Apple || -46.9% (#12) | +6.9
19 | zeros L0 enc | 1524.39 (1453.49-1524.39) | 1984.63 (1838.24-2016.13) | 1598.44 | 2081.04 | -23.2% | 70/70 | SEP Apple || -22.0% (#19) | -1.2
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (20833.33-62500.00) | 65536.00 | 32768.00 | +100.0% | 63/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2840.91-3125.00) | 919.12 (880.28-946.97) | 3120.76 | 963.77 | +223.8% | 70/70 | SEP port || +228.6% (#21) | -4.8
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2840.91-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5738.64) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5738.64) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

## R23-SHIP-CONFIRM (tL9d) + R23-HOLD reconfirm (mL9e)

rel% = (R24port-R23ref)/R23ref x100; gap-share pp = (R24port-R23tipport)/R24apple x100.
SHIP-CONFIRM = R24 PGO-stack arm median inside R23 gate bnew band (same artifact class: D1P4+PGO).
HOLD-reconfirm = R24 tip-port median inside R23 tip-port band (enc untouched by ship).

- text L9 dec (SHIP flagship): PGO arm 894.46 (850.34-929.37) vs gate 902.53 (850.34-924.56): median inside, rel -0.9%, gap-share -0.5pp. CONFIRMED. code leg: tip 818.33 (769.23-836.12) vs R23 728.86 (708.02-737.46): rel +12.3%, gap-share +5.8pp, SEP-faster (bands disjoint).
- mixed L9 enc (HOLD flagship): R24 111.51 (106.19-113.75) vs R23 tip 112.51 (107.63-114.26): rel -0.9%, gap-share -0.3pp, median inside, bands overlap. RECONFIRM. banked 118.26 (114.62-119.96) above tip band: HOLD stands.

## R23-tip stability (R24 tip port vs R23 tip port)

Ship dec cells move by construction (SEP/OV-faster, no regressions); enc cells UNMOVED = band overlap.

- mixed L0 dec: R24 1262.63 (1167.14-1275.51) vs R23 1237.62 (1145.75-1250.00): rel +2.0%. UNMOVED.
- mixed L0 enc: R24 396.20 (379.71-406.11) vs R23 399.36 (377.64-411.18): rel -0.8%. UNMOVED.
- mixed L1 dec: R24 1168.22 (1059.32-1262.63) vs R23 1096.49 (968.99-1146.79): rel +6.5%. UNMOVED.
- mixed L1 enc: R24 185.87 (179.57-189.11) vs R23 185.74 (179.31-187.97): rel +0.1%. UNMOVED.
- mixed L5 dec: R24 1582.28 (1342.66-1666.67) vs R23 1412.84 (1167.14-1524.39): rel +12.0%. UNMOVED.
- mixed L5 enc: R24 140.13 (135.22-141.90) vs R23 140.29 (137.79-141.90): rel -0.1%. UNMOVED.
- mixed L9 dec: R24 1428.62 (1213.59-1562.50) vs R23 1275.51 (1068.38-1344.09): rel +12.0%. UNMOVED.
- text L0 dec: R24 1275.51 (1141.55-1315.79) vs R23 1282.05 (1121.08-1302.08): rel -0.5%. UNMOVED.
- text L0 enc: R24 474.83 (394.94-488.38) vs R23 481.70 (393.70-488.28): rel -1.4%. UNMOVED.
- text L1 dec: R24 827.81 (793.65-841.75) vs R23 746.27 (720.25-757.58): rel +10.9%. MOVED (ship effect, SEP-faster).
- text L1 enc: R24 137.32 (132.35-138.27) vs R23 137.10 (131.16-137.74): rel +0.2%. UNMOVED.
- text L5 dec: R24 823.73 (798.47-833.33) vs R23 726.74 (704.23-735.29): rel +13.3%. MOVED (ship effect, SEP-faster).
- text L5 enc: R24 105.62 (102.00-106.20) vs R23 106.13 (103.98-106.61): rel -0.5%. UNMOVED.
- text L9 enc: R24 87.80 (83.83-88.28) vs R23 87.90 (85.83-88.25): rel -0.1%. UNMOVED.
- zeros L0 dec: R24 62500.00 (62500.00-62500.00) vs R23 62500.00 (62500.00-62500.00): rel +0.0%. UNMOVED.
- zeros L0 enc: R24 1524.39 (1453.49-1524.39) vs R23 1524.39 (1488.10-1524.39): rel +0.0%. UNMOVED.
- zeros L1 dec: R24 31250.00 (31250.00-62500.00) vs R23 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L1 enc: R24 2976.19 (2962.66-3125.00) vs R23 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L5 dec: R24 31250.00 (31250.00-62500.00) vs R23 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L5 enc: R24 2976.19 (2840.91-3125.00) vs R23 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L9 dec: R24 31250.00 (31250.00-62500.00) vs R23 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L9 enc: R24 2976.19 (2840.91-3125.00) vs R23 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.

## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || R23 uplift | R23 v
mixed L0 dec | 1275.51 (1261.36-1275.51) | 1262.63 (1237.62-1275.51) | -1.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
mixed L0 enc | 401.93 (382.26-404.66) | 391.24 (375.26-413.91) | -2.7% | 70/70 | OVERLAP || -2.8% | OVERLAP
mixed L1 dec | 1213.59 (1059.32-1275.51) | 1243.81 (1059.32-1329.79) | +2.5% | 70/70 | OVERLAP || +1.8% | OVERLAP
mixed L1 enc | 187.83 (183.80-189.71) | 196.39 (189.11-198.13) | +4.6% | 70/70 | OVERLAP || +5.5% | SEPARATED(opt faster)
mixed L5 dec | 1623.38 (1420.45-1760.56) | 1798.65 (1436.78-1953.12) | +10.8% | 70/70 | OVERLAP || +3.6% | OVERLAP
mixed L5 enc | 141.08 (139.04-142.22) | 148.37 (143.98-149.52) | +5.2% | 70/70 | SEPARATED(opt faster) || +5.8% | SEPARATED(opt faster)
mixed L9 dec | 1488.10 (1300.74-1564.48) | 1602.56 (1302.08-1736.11) | +7.7% | 70/70 | OVERLAP || +6.5% | OVERLAP
mixed L9 enc | 112.92 (110.39-114.16) | 117.70 (114.35-119.39) | +4.2% | 70/70 | SEPARATED(opt faster) || +4.3% | OVERLAP
text L0 dec | 1315.79 (1274.86-1322.75) | 1308.90 (1269.04-1315.79) | -0.5% | 70/70 | OVERLAP || -0.5% | OVERLAP
text L0 enc | 486.38 (481.70-489.24) | 481.70 (475.29-483.56) | -1.0% | 70/70 | OVERLAP || -1.0% | OVERLAP
text L1 dec | 830.56 (795.93-841.75) | 869.57 (827.81-883.71) | +4.7% | 70/70 | OVERLAP || +2.6% | OVERLAP
text L1 enc | 137.67 (135.69-138.20) | 151.93 (149.08-152.36) | +10.4% | 70/70 | SEPARATED(opt faster) || +10.6% | SEPARATED(opt faster)
text L5 dec | 827.81 (801.28-833.33) | 897.67 (841.75-925.93) | +8.4% | 70/70 | SEPARATED(opt faster) || +6.2% | OVERLAP
text L5 enc | 105.82 (105.21-106.16) | 110.96 (109.94-111.71) | +4.9% | 70/70 | SEPARATED(opt faster) || +4.3% | SEPARATED(opt faster)
text L9 dec | 825.08 (789.91-836.12) | 894.46 (850.34-929.37) | +8.4% | 70/70 | SEPARATED(opt faster) || +6.0% | SEPARATED(opt faster)
text L9 enc | 87.97 (87.10-88.25) | 91.49 (90.53-92.08) | +4.0% | 70/70 | SEPARATED(opt faster) || +4.0% | SEPARATED(opt faster)
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 64/66 | OVERLAP || +0.0% | OVERLAP
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1524.39-1524.39) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L1 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L5 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP

PGO verdicts: 7 SEPARATED, 17 OVERLAP (R23: 6/19). 0 slower (15th straight 0-slower round).
mL9e OV->SEP +4.2 sliver (base hi 114.16 < opt lo 114.35, margin 0.19); tL5d OV->SEP +8.4 (margin 8.42); mL1e SEP->OV +4.6 (overlap 0.60).

## PGO under extended-warmup rule (drop-1 secondary, n=60, droprep1.py + verbatim cmp.py)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || std-rig uplift | std v
mixed L0 dec | 1275.51 (1262.63-1275.51) | 1262.63 (1262.63-1275.51) | -1.0% | 60/60 | OVERLAP || -1.0 | OVERLAP
mixed L0 enc | 402.58 (395.57-405.84) | 391.85 (382.97-414.04) | -2.7% | 60/60 | OVERLAP || -2.7 | OVERLAP
mixed L1 dec | 1225.49 (1106.19-1275.51) | 1250.00 (1126.13-1329.79) | +2.0% | 60/60 | OVERLAP || +2.5 | OVERLAP
mixed L1 enc | 188.11 (185.74-189.97) | 196.85 (192.57-198.41) | +4.6% | 60/60 | SEPARATED(opt faster) || +4.6 | OVERLAP
mixed L5 dec | 1644.74 (1470.59-1760.56) | 1851.95 (1543.21-1953.12) | +12.6% | 60/60 | OVERLAP || +10.8 | OVERLAP
mixed L5 enc | 141.24 (139.95-142.37) | 148.72 (146.20-149.52) | +5.3% | 60/60 | SEPARATED(opt faster) || +5.2 | SEPARATED(opt faster)
mixed L9 dec | 1506.02 (1344.09-1582.28) | 1634.06 (1388.89-1736.11) | +8.5% | 60/60 | OVERLAP || +7.7 | OVERLAP
mixed L9 enc | 113.43 (112.21-114.17) | 118.26 (115.71-119.39) | +4.3% | 60/60 | SEPARATED(opt faster) || +4.2 | SEPARATED(opt faster)
text L0 dec | 1315.79 (1274.86-1322.75) | 1315.79 (1269.04-1315.79) | +0.0% | 60/60 | OVERLAP || -0.5 | OVERLAP
text L0 enc | 487.33 (484.50-489.24) | 481.70 (478.93-483.56) | -1.2% | 60/60 | SEPARATED(opt slower) || -1.0 | OVERLAP
text L1 dec | 833.33 (814.33-841.75) | 872.60 (850.34-886.52) | +4.7% | 60/60 | SEPARATED(opt faster) || +4.7 | OVERLAP
text L1 enc | 137.74 (137.14-138.20) | 152.07 (151.24-152.44) | +10.4% | 60/60 | SEPARATED(opt faster) || +10.4 | SEPARATED(opt faster)
text L5 dec | 830.56 (816.99-833.33) | 904.16 (862.07-925.93) | +8.9% | 60/60 | SEPARATED(opt faster) || +8.4 | SEPARATED(opt faster)
text L5 enc | 105.89 (105.34-106.16) | 111.14 (110.22-111.76) | +5.0% | 60/60 | SEPARATED(opt faster) || +4.9 | SEPARATED(opt faster)
text L9 dec | 827.81 (789.67-836.12) | 902.53 (853.24-929.37) | +9.0% | 60/60 | SEPARATED(opt faster) || +8.4 | SEPARATED(opt faster)
text L9 enc | 87.97 (87.72-88.28) | 91.61 (90.97-92.08) | +4.1% | 60/60 | SEPARATED(opt faster) || +4.0 | SEPARATED(opt faster)
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 54/56 | OVERLAP || +0.0 | OVERLAP
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1524.39-1524.39) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L1 enc | 2976.19 (2976.19-3125.00) | 3050.60 (2976.19-3125.00) | +2.5% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L5 enc | 3050.60 (2976.19-3125.00) | 3125.00 (2976.19-3125.00) | +2.4% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP

PGO drop-1 verdicts: 10 SEPARATED, 14 OVERLAP. New vs std: tL1d +4.7 SEP / mL1e +4.6 SEP / tL0e -1.2 SEP-slower (PGO-inherited L0 lean, flagged limitation per R23 land rule, std primary clean).
tL9d drop-1 opt 902.53 == gate median EXACTLY. Matrix uniformity: 0 flips (23/1 both ways).

