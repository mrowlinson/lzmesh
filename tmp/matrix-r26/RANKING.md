# R26 RANKING (fresh hold-tip matrix n=70 + PGO reprice)

Tree: lanes/lane-4 @3acc740e6 (R25 land, all-HOLD zero-src-delta; enc 3fec8aa3/dec 0dae2df4).
Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0, pin taskpolicy-t0l0.
Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.
Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).

## R26 gap ranking (worst port deficit first)

rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R25 gap (R25#) | delta-pp
1 | mixed L9 enc | 112.56 (107.30-114.06) | 296.21 (279.64-301.20) | 118.03 | 310.60 | -62.0% | 70/70 | SEP Apple || -62.3% (#1) | +0.3
2 | text L9 enc | 87.78 (86.42-88.25) | 226.86 (222.55-228.54) | 92.04 | 237.88 | -61.3% | 70/70 | SEP Apple || -61.2% (#2) | -0.1
3 | mixed L5 enc | 140.37 (138.12-142.05) | 350.14 (341.53-356.13) | 147.19 | 367.15 | -59.9% | 70/70 | SEP Apple || -59.7% (#3) | -0.2
4 | mixed L1 enc | 186.85 (181.03-189.39) | 461.25 (452.90-464.68) | 195.93 | 483.66 | -59.5% | 70/70 | SEP Apple || -59.3% (#4) | -0.2
5 | text L1 enc | 137.51 (135.86-138.27) | 325.10 (321.25-326.37) | 144.19 | 340.89 | -57.7% | 70/70 | SEP Apple || -57.6% (#5) | -0.1
6 | text L5 enc | 105.91 (104.77-106.25) | 245.82 (243.90-247.28) | 111.05 | 257.76 | -56.9% | 70/70 | SEP Apple || -57.0% (#6) | +0.1
7 | mixed L0 enc | 401.93 (381.10-411.18) | 862.07 (843.47-862.07) | 421.45 | 903.95 | -53.4% | 70/70 | SEP Apple || -53.7% (#7) | +0.3
8 | mixed L1 dec | 1190.48 (1059.32-1263.91) | 2450.98 (2314.81-2450.98) | 1248.31 | 2570.04 | -51.4% | 70/70 | SEP Apple || -51.4% (#8) | +0.0
9 | text L0 enc | 482.63 (383.83-489.24) | 968.98 (851.19-1077.59) | 506.07 | 1016.05 | -50.2% | 70/70 | SEP Apple || -49.3% (#9) | -0.9
10 | text L9 dec | 825.08 (803.86-836.12) | 1543.21 (1491.81-1552.80) | 865.16 | 1618.17 | -46.5% | 70/70 | SEP Apple || -47.0% (#10) | +0.5
11 | text L5 dec | 827.81 (798.72-833.33) | 1524.39 (1479.29-1533.74) | 868.02 | 1598.44 | -45.7% | 70/70 | SEP Apple || -45.5% (#11) | -0.2
12 | mixed L0 dec | 1262.63 (1190.48-1275.51) | 2314.81 (2268.67-2314.81) | 1323.96 | 2427.25 | -45.5% | 70/70 | SEP Apple || -45.5% (#12) | +0.0
13 | zeros L1 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#13) | +0.0
14 | zeros L5 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -40.6% (#16) | -2.3
15 | text L0 dec | 1285.36 (1116.52-1315.79) | 2201.92 (1984.13-2475.25) | 1347.80 | 2308.88 | -41.6% | 70/70 | SEP Apple || -41.0% (#15) | -0.6
16 | text L1 dec | 830.56 (796.18-841.75) | 1412.43 (1396.65-1412.43) | 870.91 | 1481.04 | -41.2% | 70/70 | SEP Apple || -41.2% (#14) | +0.0
17 | mixed L5 dec | 1602.56 (1373.63-1760.56) | 2659.57 (2500.00-2665.36) | 1680.41 | 2788.76 | -39.7% | 70/70 | SEP Apple || -39.2% (#17) | -0.5
18 | mixed L9 dec | 1453.68 (1225.49-1562.50) | 2403.85 (2272.73-2450.98) | 1524.29 | 2520.62 | -39.5% | 70/70 | SEP Apple || -39.2% (#18) | -0.3
19 | zeros L0 enc | 1524.39 (1484.63-1524.39) | 2016.13 (1953.12-2016.13) | 1598.44 | 2114.07 | -24.4% | 70/70 | SEP Apple || -24.4% (#19) | +0.0
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (31250.00-62500.00) | 65536.00 | 32768.00 | +100.0% | 63/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2976.19-3125.00) | 939.90 (919.12-946.97) | 3120.76 | 985.56 | +216.6% | 70/70 | SEP port || +228.6% (#21) | -12.0
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2840.91-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (3110.12-6250.00) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (3125.00-6250.00) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

## R25-SHIP-CONFIRM (tL9d + tL5d) + R25-HOLD reconfirm (B1B2a + V0-warmed)

rel% = (R26port-R25ref)/R25ref x100; gap-share pp = (R26port-R25tipport)/R26apple x100.
SHIP-CONFIRM = R26 arm median inside prior band (tL5d: PGO-stack arm vs R24 gate bnew band, same artifact class pure-T0-PGO; tL9d: tip code leg vs R25 tip band, code in tip since R23).
HOLD-reconfirm = R26 tip-port median inside R25 tip-port band (zero src delta) + banked stack still above tip band.

- text L5 dec (SHIP flagship, R24 +8.2 pure-PGO): PGO arm 896.06 (841.75-922.85) vs gate 896.06 (842.89-924.56): median EXACT, inside, rel +0.0%, gap-share +0.0pp. CONFIRMED. code leg: tip 827.81 (798.72-833.33) vs R25 825.08 (798.72-833.33): rel +0.3%, gap-share +0.2pp, UNMOVED (bands overlap, zero src delta).
- text L9 dec (SHIP flagship, R23 +23.8 D1P4 code): tip 825.08 (803.86-836.12) vs R25 818.33 (778.33-836.12): rel +0.8%, gap-share +0.4pp, median inside, bands overlap. CONFIRMED (code leg UNMOVED).
- text L5 dec (B1B2a HOLD): banked stack 925.93 (862.07-950.57, +3.3 OV n=35) still above tip band (925.93 > 833.33): HOLD stands. tip stable, code unmerged.
- mixed L9 enc (V0-warmed HOLD flagship): R26 112.56 (107.30-114.06) vs R25 tip 112.01 (107.28-113.96): rel +0.5%, gap-share +0.2pp, median inside, bands overlap. RECONFIRM. banked V0-warmed 119.39 (117.48-120.33, +4.7 SEP n=35) above tip band: HOLD stands.

## R25-tip stability (R26 tip port vs R25 tip port)

Zero src delta (R25 all-HOLD); all cells UNMOVED = bands overlap expected.

- mixed L0 enc: R26 401.93 (381.10-411.18) vs R25 399.36 (381.10-404.66): rel +0.6%. UNMOVED.
- mixed L0 dec: R26 1262.63 (1190.48-1275.51) vs R25 1262.63 (1189.35-1275.51): rel +0.0%. UNMOVED.
- mixed L1 enc: R26 186.85 (181.03-189.39) vs R25 187.27 (181.13-189.68): rel -0.2%. UNMOVED.
- mixed L1 dec: R26 1190.48 (1059.32-1263.91) vs R25 1190.48 (1059.32-1262.63): rel +0.0%. UNMOVED.
- mixed L5 enc: R26 140.37 (138.12-142.05) vs R25 140.45 (136.65-141.88): rel -0.1%. UNMOVED.
- mixed L5 dec: R26 1602.56 (1373.63-1760.56) vs R25 1582.28 (1344.09-1760.56): rel +1.3%. UNMOVED.
- mixed L9 enc: R26 112.56 (107.30-114.06) vs R25 112.01 (107.28-113.96): rel +0.5%. UNMOVED.
- mixed L9 dec: R26 1453.68 (1225.49-1562.50) vs R25 1462.04 (1236.41-1562.50): rel -0.6%. UNMOVED.
- text L0 enc: R26 482.63 (383.83-489.24) vs R25 483.09 (392.46-488.38): rel -0.1%. UNMOVED.
- text L0 dec: R26 1285.36 (1116.52-1315.79) vs R25 1278.78 (1136.36-1322.75): rel +0.5%. UNMOVED.
- text L1 enc: R26 137.51 (135.86-138.27) vs R25 137.51 (132.94-138.20): rel +0.0%. UNMOVED.
- text L1 dec: R26 830.56 (796.18-841.75) vs R25 826.45 (793.65-838.93): rel +0.5%. UNMOVED.
- text L5 enc: R26 105.91 (104.77-106.25) vs R25 105.75 (102.03-106.20): rel +0.2%. UNMOVED.
- text L5 dec: R26 827.81 (798.72-833.33) vs R25 825.08 (798.72-833.33): rel +0.3%. UNMOVED.
- text L9 enc: R26 87.78 (86.42-88.25) vs R25 87.97 (84.94-88.28): rel -0.2%. UNMOVED.
- text L9 dec: R26 825.08 (803.86-836.12) vs R25 818.33 (778.33-836.12): rel +0.8%. UNMOVED.
- zeros L0 enc: R26 1524.39 (1484.63-1524.39) vs R25 1524.39 (1488.10-1524.39): rel +0.0%. UNMOVED.
- zeros L0 dec: R26 62500.00 (62500.00-62500.00) vs R25 62500.00 (62500.00-62500.00): rel +0.0%. UNMOVED.
- zeros L1 enc: R26 2976.19 (2976.19-3125.00) vs R25 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L1 dec: R26 31250.00 (31250.00-62500.00) vs R25 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L5 enc: R26 2976.19 (2976.19-3125.00) vs R25 2976.19 (2840.91-3125.00): rel +0.0%. UNMOVED.
- zeros L5 dec: R26 31250.00 (31250.00-62500.00) vs R25 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L9 enc: R26 2976.19 (2976.19-3125.00) vs R25 2976.19 (2840.91-3125.00): rel +0.0%. UNMOVED.
- zeros L9 dec: R26 31250.00 (31250.00-62500.00) vs R25 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.

## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || R25 uplift | R25 v
mixed L0 enc | 400.64 (382.26-404.53) | 390.62 (376.51-403.89) | -2.5% | 70/70 | OVERLAP || -2.5% | OVERLAP
mixed L0 dec | 1275.51 (1262.63-1275.51) | 1262.63 (1250.00-1275.51) | -1.0% | 70/70 | OVERLAP || -1.0% | OVERLAP
mixed L1 enc | 187.69 (183.28-189.71) | 196.23 (189.65-198.10) | +4.6% | 70/70 | OVERLAP || +4.3% | OVERLAP
mixed L1 dec | 1201.92 (1059.32-1275.51) | 1250.00 (1058.43-1329.79) | +4.0% | 70/70 | OVERLAP || +4.0% | OVERLAP
mixed L5 enc | 140.92 (139.51-142.21) | 148.10 (141.31-149.70) | +5.1% | 70/70 | OVERLAP || +5.4% | SEPARATED
mixed L5 dec | 1634.06 (1418.86-1760.56) | 1785.71 (1436.78-1953.12) | +9.3% | 70/70 | OVERLAP || +8.6% | OVERLAP
mixed L9 enc | 113.38 (110.33-114.36) | 117.81 (113.30-119.50) | +3.9% | 70/70 | OVERLAP || +4.2% | OVERLAP
mixed L9 dec | 1497.06 (1300.74-1582.28) | 1602.56 (1302.08-1736.11) | +7.0% | 70/70 | OVERLAP || +7.7% | OVERLAP
text L0 enc | 487.33 (482.63-489.24) | 480.77 (475.29-483.56) | -1.3% | 70/70 | OVERLAP || -1.2% | OVERLAP
text L0 dec | 1315.79 (1275.51-1322.75) | 1308.90 (1269.04-1315.79) | -0.5% | 70/70 | OVERLAP || -0.5% | OVERLAP
text L1 enc | 137.74 (135.57-138.20) | 151.84 (149.43-152.35) | +10.2% | 70/70 | SEPARATED(opt faster) || +10.3% | SEPARATED
text L1 dec | 830.56 (796.18-841.75) | 868.06 (824.81-883.71) | +4.5% | 70/70 | OVERLAP || +4.7% | OVERLAP
text L5 enc | 105.93 (105.17-106.38) | 110.96 (109.98-111.77) | +4.7% | 70/70 | SEPARATED(opt faster) || +4.7% | SEPARATED
text L5 dec | 830.56 (801.28-833.33) | 896.06 (841.75-922.85) | +7.9% | 70/70 | SEPARATED(opt faster) || +8.4% | SEPARATED
text L9 enc | 87.97 (87.13-88.22) | 91.56 (90.50-92.29) | +4.1% | 70/70 | SEPARATED(opt faster) || +4.1% | SEPARATED
text L9 dec | 825.08 (803.86-836.12) | 892.86 (850.34-929.37) | +8.2% | 70/70 | SEPARATED(opt faster) || +8.4% | SEPARATED
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1488.10-1524.39) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 63/68 | OVERLAP || +0.0% | OVERLAP
zeros L1 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L5 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +2.5% | OVERLAP
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP

## PGO under extended-warmup rule (drop-1 secondary, n=60, droprep1.py + verbatim cmp.py)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || std-rig uplift | std v
mixed L0 enc | 401.93 (395.57-404.53) | 391.85 (383.20-409.97) | -2.5% | 60/60 | OVERLAP || -2.5 | OVERLAP
mixed L0 dec | 1275.51 (1262.63-1275.51) | 1262.63 (1262.63-1275.51) | -1.0% | 60/60 | OVERLAP || -1.0 | OVERLAP
mixed L1 enc | 188.39 (185.98-189.97) | 196.85 (192.84-198.10) | +4.5% | 60/60 | SEPARATED(opt faster) || +4.6 | OVERLAP
mixed L1 dec | 1213.59 (1106.19-1275.51) | 1256.31 (1126.13-1331.22) | +3.5% | 60/60 | OVERLAP || +4.0 | OVERLAP
mixed L5 enc | 141.40 (139.98-142.21) | 148.46 (140.43-149.70) | +5.0% | 60/60 | OVERLAP || +5.1 | OVERLAP
mixed L5 dec | 1666.67 (1470.59-1760.56) | 1798.65 (1541.33-1953.12) | +7.9% | 60/60 | OVERLAP || +9.3 | OVERLAP
mixed L9 enc | 113.48 (112.41-114.37) | 118.04 (113.30-119.53) | +4.0% | 60/60 | OVERLAP || +3.9 | OVERLAP
mixed L9 dec | 1515.21 (1344.09-1582.28) | 1634.06 (1388.89-1736.11) | +7.8% | 60/60 | OVERLAP || +7.0 | OVERLAP
text L0 enc | 487.33 (484.40-489.24) | 481.70 (478.93-483.56) | -1.2% | 60/60 | SEPARATED(opt slower) || -1.3 | OVERLAP
text L0 dec | 1315.79 (1275.51-1322.75) | 1308.90 (1269.04-1315.79) | -0.5% | 60/60 | OVERLAP || -0.5 | OVERLAP
text L1 enc | 137.82 (136.98-138.20) | 151.98 (151.15-152.36) | +10.3% | 60/60 | SEPARATED(opt faster) || +10.2 | SEPARATED(opt faster)
text L1 dec | 833.33 (814.33-841.75) | 871.08 (850.34-886.52) | +4.5% | 60/60 | SEPARATED(opt faster) || +4.5 | OVERLAP
text L5 enc | 105.98 (105.48-106.38) | 111.14 (110.18-111.86) | +4.9% | 60/60 | SEPARATED(opt faster) || +4.7 | SEPARATED(opt faster)
text L5 dec | 830.56 (816.73-833.61) | 900.90 (862.07-925.93) | +8.5% | 60/60 | SEPARATED(opt faster) || +7.9 | SEPARATED(opt faster)
text L9 enc | 88.03 (87.75-88.25) | 91.64 (90.94-92.32) | +4.1% | 60/60 | SEPARATED(opt faster) || +4.1 | SEPARATED(opt faster)
text L9 dec | 827.81 (803.86-836.40) | 902.53 (863.87-929.37) | +9.0% | 60/60 | SEPARATED(opt faster) || +8.2 | SEPARATED(opt faster)
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1488.10-1524.39) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 53/58 | OVERLAP || +0.0 | OVERLAP
zeros L1 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L5 enc | 3125.00 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | -4.8% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP

PGO verdicts: 5 SEPARATED, 19 OVERLAP (R25: 6/18). 0 slower (17th straight 0-slower round).
mL5e SEP->OV +5.1 (opt lo 141.31 < base hi 142.21, overlap 0.90, suspect-opt:run5 tail-driven; mirror of mL9e R24->R25 flip).
tL5d SEP +7.9 (was +8.4; base 830.56, opt 896.06); tL9d SEP +8.2 (was +8.4; base 825.08, opt 892.86).
tL1e +10.2 / tL5e +4.7 / tL9e +4.1.

PGO drop-1 verdicts: 8 SEPARATED, 16 OVERLAP. New vs std: tL1d +4.5 SEP / mL1e +4.5 SEP / tL0e -1.2 SEP-slower (PGO-inherited L0 lean, flagged limitation per RULING-L0-DROP1-ENCODE rule 1, std primary clean).
Matrix uniformity: 0 flips (23/1 both ways, same zL0d floor cell n=53/60 drop-1).

## plateau re-derive (R26 tip)

mL9e opt rep-ramp (PGO bnew, rep medians across runs): 114.16 117.59 118.20 115.15 118.26 119.11 119.50. plateau = top-2 avg 119.31 (~119.3; R25 119.53). base ramp tops ~114. mechanism intact on R26 tip.
