# R25 RANKING (fresh ship-tip matrix n=70 + PGO reprice)

Tree: lanes/lane-4 @7b4e78291 (R24 land, tL5d pure-PGO SHIP +8.2 in tip, zero src delta; enc 3fec8aa3/dec 0dae2df4).
Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0, pin taskpolicy-t0l0.
Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.
Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).

## R25 gap ranking (worst port deficit first)

rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R24 gap (R24#) | delta-pp
1 | mixed L9 enc | 112.01 (107.28-113.96) | 296.91 (278.96-301.28) | 117.45 | 311.33 | -62.3% | 70/70 | SEP Apple || -62.3% (#1) | +0.0
2 | text L9 enc | 87.97 (84.94-88.28) | 226.96 (222.73-228.52) | 92.24 | 237.98 | -61.2% | 70/70 | SEP Apple || -61.2% (#2) | -0.0
3 | mixed L5 enc | 140.45 (136.65-141.88) | 348.19 (332.36-356.13) | 147.27 | 365.10 | -59.7% | 70/70 | SEP Apple || -59.8% (#3) | +0.1
4 | mixed L1 enc | 187.27 (181.13-189.68) | 459.56 (448.03-464.68) | 196.37 | 481.88 | -59.3% | 70/70 | SEP Apple || -59.4% (#4) | +0.1
5 | text L1 enc | 137.51 (132.94-138.20) | 324.68 (317.95-326.37) | 144.19 | 340.45 | -57.6% | 70/70 | SEP Apple || -57.6% (#5) | -0.0
6 | text L5 enc | 105.75 (102.03-106.20) | 245.82 (240.76-247.52) | 110.89 | 257.76 | -57.0% | 70/70 | SEP Apple || -57.0% (#6) | +0.0
7 | mixed L0 enc | 399.36 (381.10-404.66) | 862.07 (832.78-862.67) | 418.76 | 903.95 | -53.7% | 70/70 | SEP Apple || -54.0% (#8) | +0.3
8 | mixed L1 dec | 1190.48 (1059.32-1262.63) | 2450.98 (2314.81-2500.00) | 1248.31 | 2570.04 | -51.4% | 70/70 | SEP Apple || -51.4% (#9) | -0.0
9 | text L0 enc | 483.09 (392.46-488.38) | 953.00 (845.69-1082.25) | 506.56 | 999.29 | -49.3% | 70/70 | SEP Apple || -54.0% (#7) | +4.7
10 | text L9 dec | 818.33 (778.33-836.12) | 1543.21 (1497.01-1552.80) | 858.08 | 1618.17 | -47.0% | 70/70 | SEP Apple || -47.0% (#10) | +0.0
11 | text L5 dec | 825.08 (798.72-833.33) | 1515.15 (1470.59-1533.74) | 865.16 | 1588.75 | -45.5% | 70/70 | SEP Apple || -45.8% (#12) | +0.3
12 | mixed L0 dec | 1262.63 (1189.35-1275.51) | 2314.81 (2232.14-2314.81) | 1323.96 | 2427.25 | -45.5% | 70/70 | SEP Apple || -45.5% (#13) | +0.0
13 | zeros L1 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#14) | +0.0
14 | text L1 dec | 826.45 (793.65-838.93) | 1404.49 (1372.88-1412.43) | 866.60 | 1472.71 | -41.2% | 70/70 | SEP Apple || -41.1% (#16) | -0.1
15 | text L0 dec | 1278.78 (1136.36-1322.75) | 2168.22 (1981.03-2475.25) | 1340.90 | 2273.54 | -41.0% | 70/70 | SEP Apple || -46.4% (#11) | +5.4
16 | zeros L5 enc | 2976.19 (2976.19-3125.00) | 5008.01 (4807.69-5208.33) | 3120.76 | 5251.28 | -40.6% | 70/70 | SEP Apple || -42.9% (#15) | +2.3
17 | mixed L5 dec | 1582.28 (1344.09-1760.56) | 2604.17 (2500.00-2665.36) | 1659.14 | 2730.67 | -39.2% | 70/70 | SEP Apple || -40.5% (#17) | +1.3
18 | mixed L9 dec | 1462.04 (1236.41-1562.50) | 2403.85 (2272.73-2450.98) | 1533.06 | 2520.62 | -39.2% | 70/70 | SEP Apple || -40.0% (#18) | +0.8
19 | zeros L0 enc | 1524.39 (1488.10-1524.39) | 2016.13 (1893.94-2016.13) | 1598.44 | 2114.07 | -24.4% | 70/70 | SEP Apple || -23.2% (#19) | -1.2
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (30208.33-62500.00) | 65536.00 | 32768.00 | +100.0% | 64/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2976.19-3125.00) | 905.80 (822.37-919.12) | 3120.76 | 949.80 | +228.6% | 70/70 | SEP port || +223.8% (#21) | +4.8
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2962.66-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#22) | -0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-5681.82) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#23) | -0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (3125.00-5738.64) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#24) | -0.0

## R24-SHIP-CONFIRM (tL5d) + R24-HOLD reconfirm (B1P2 + mL9e)

rel% = (R25port-R24ref)/R24ref x100; gap-share pp = (R25port-R24tipport)/R25apple x100.
SHIP-CONFIRM = R25 PGO-stack arm median inside R24 gate bnew band (same artifact class: pure-T0-PGO).
HOLD-reconfirm = R25 tip-port median inside R24 tip-port band (zero src delta).

- text L5 dec (SHIP flagship): PGO arm 897.67 (844.31-922.85) vs gate 896.06 (842.89-924.56): median inside, rel +0.2%, gap-share +0.1pp. CONFIRMED. code leg: tip 825.08 (798.72-833.33) vs R24 823.73 (798.47-833.33): rel +0.2%, gap-share +0.1pp, UNMOVED (bands overlap, zero src delta).
- text L5 dec (B1P2 HOLD): banked stack 877.19 (814.33-896.06, +6.3 OV n=35) still above tip band (877.19 > 833.33): HOLD stands. tip stable, code unmerged.
- mixed L9 enc (mL9 HOLD flagship): R25 112.01 (107.28-113.96) vs R24 tip 111.51 (106.19-113.75): rel +0.4%, gap-share +0.2pp, median inside, bands overlap. RECONFIRM. banked V0-warmed 119.05 (118.14-119.86, warmed rig n=14) above tip band: HOLD stands.

## R24-tip stability (R25 tip port vs R24 tip port)

Zero src delta (tL5d pure-PGO ship); all cells UNMOVED = bands overlap expected.

- mixed L0 enc: R25 399.36 (381.10-404.66) vs R24 396.20 (379.71-406.11): rel +0.8%. UNMOVED.
- mixed L0 dec: R25 1262.63 (1189.35-1275.51) vs R24 1262.63 (1167.14-1275.51): rel +0.0%. UNMOVED.
- mixed L1 enc: R25 187.27 (181.13-189.68) vs R24 185.87 (179.57-189.11): rel +0.8%. UNMOVED.
- mixed L1 dec: R25 1190.48 (1059.32-1262.63) vs R24 1168.22 (1059.32-1262.63): rel +1.9%. UNMOVED.
- mixed L5 enc: R25 140.45 (136.65-141.88) vs R24 140.13 (135.22-141.90): rel +0.2%. UNMOVED.
- mixed L5 dec: R25 1582.28 (1344.09-1760.56) vs R24 1582.28 (1342.66-1666.67): rel +0.0%. UNMOVED.
- mixed L9 enc: R25 112.01 (107.28-113.96) vs R24 111.51 (106.19-113.75): rel +0.4%. UNMOVED.
- mixed L9 dec: R25 1462.04 (1236.41-1562.50) vs R24 1428.62 (1213.59-1562.50): rel +2.3%. UNMOVED.
- text L0 enc: R25 483.09 (392.46-488.38) vs R24 474.83 (394.94-488.38): rel +1.7%. UNMOVED.
- text L0 dec: R25 1278.78 (1136.36-1322.75) vs R24 1275.51 (1141.55-1315.79): rel +0.3%. UNMOVED.
- text L1 enc: R25 137.51 (132.94-138.20) vs R24 137.32 (132.35-138.27): rel +0.1%. UNMOVED.
- text L1 dec: R25 826.45 (793.65-838.93) vs R24 827.81 (793.65-841.75): rel -0.2%. UNMOVED.
- text L5 enc: R25 105.75 (102.03-106.20) vs R24 105.62 (102.00-106.20): rel +0.1%. UNMOVED.
- text L5 dec: R25 825.08 (798.72-833.33) vs R24 823.73 (798.47-833.33): rel +0.2%. UNMOVED.
- text L9 enc: R25 87.97 (84.94-88.28) vs R24 87.80 (83.83-88.28): rel +0.2%. UNMOVED.
- text L9 dec: R25 818.33 (778.33-836.12) vs R24 818.33 (769.23-836.12): rel +0.0%. UNMOVED.
- zeros L0 enc: R25 1524.39 (1488.10-1524.39) vs R24 1524.39 (1453.49-1524.39): rel +0.0%. UNMOVED.
- zeros L0 dec: R25 62500.00 (62500.00-62500.00) vs R24 62500.00 (62500.00-62500.00): rel +0.0%. UNMOVED.
- zeros L1 enc: R25 2976.19 (2976.19-3125.00) vs R24 2976.19 (2962.66-3125.00): rel +0.0%. UNMOVED.
- zeros L1 dec: R25 31250.00 (31250.00-62500.00) vs R24 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L5 enc: R25 2976.19 (2976.19-3125.00) vs R24 2976.19 (2840.91-3125.00): rel +0.0%. UNMOVED.
- zeros L5 dec: R25 31250.00 (31250.00-62500.00) vs R24 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L9 enc: R25 2976.19 (2976.19-3125.00) vs R24 2976.19 (2840.91-3125.00): rel +0.0%. UNMOVED.
- zeros L9 dec: R25 31250.00 (31250.00-62500.00) vs R24 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.

## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || R24 uplift | R24 v
mixed L0 enc | 400.64 (382.26-403.23) | 390.62 (375.38-409.97) | -2.5% | 70/70 | OVERLAP || -2.7% | OVERLAP
mixed L0 dec | 1275.51 (1250.00-1275.51) | 1262.63 (1248.76-1275.51) | -1.0% | 70/70 | OVERLAP || -1.0% | OVERLAP
mixed L1 enc | 187.83 (181.92-189.68) | 195.92 (189.37-198.10) | +4.3% | 70/70 | OVERLAP || +4.6% | OVERLAP
mixed L1 dec | 1201.92 (1059.32-1275.51) | 1250.00 (1059.32-1329.79) | +4.0% | 70/70 | OVERLAP || +2.5% | OVERLAP
mixed L5 enc | 141.00 (139.49-142.21) | 148.63 (144.68-149.52) | +5.4% | 70/70 | SEPARATED(opt faster) || +5.2% | SEPARATED
mixed L5 dec | 1644.74 (1420.45-1760.56) | 1785.71 (1436.78-1923.08) | +8.6% | 70/70 | OVERLAP || +10.8% | OVERLAP
mixed L9 enc | 113.28 (110.23-114.18) | 118.04 (114.14-119.51) | +4.2% | 70/70 | OVERLAP || +4.2% | SEPARATED
mixed L9 dec | 1488.10 (1302.08-1562.50) | 1602.56 (1302.08-1736.11) | +7.7% | 70/70 | OVERLAP || +7.7% | OVERLAP
text L0 enc | 487.33 (481.42-490.20) | 481.70 (475.29-483.56) | -1.2% | 70/70 | OVERLAP || -1.0% | OVERLAP
text L0 dec | 1315.79 (1268.39-1322.75) | 1308.90 (1269.04-1315.79) | -0.5% | 70/70 | OVERLAP || -0.5% | OVERLAP
text L1 enc | 137.67 (134.29-138.35) | 151.88 (149.25-152.44) | +10.3% | 70/70 | SEPARATED(opt faster) || +10.4% | SEPARATED
text L1 dec | 827.81 (791.14-839.21) | 866.55 (825.08-883.71) | +4.7% | 70/70 | OVERLAP || +4.7% | OVERLAP
text L5 enc | 105.89 (105.09-106.21) | 110.84 (109.65-111.61) | +4.7% | 70/70 | SEPARATED(opt faster) || +4.9% | SEPARATED
text L5 dec | 827.81 (801.28-833.33) | 897.67 (844.31-922.85) | +8.4% | 70/70 | SEPARATED(opt faster) || +8.4% | SEPARATED
text L9 enc | 88.06 (87.28-88.37) | 91.64 (90.70-92.12) | +4.1% | 70/70 | SEPARATED(opt faster) || +4.0% | SEPARATED
text L9 dec | 826.45 (803.86-836.12) | 896.06 (850.34-929.37) | +8.4% | 70/70 | SEPARATED(opt faster) || +8.4% | SEPARATED
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1524.39-1524.39) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 65/66 | OVERLAP || +0.0% | OVERLAP
zeros L1 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L5 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L9 enc | 2976.19 (2976.19-3125.00) | 3050.60 (2976.19-3125.00) | +2.5% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP

## PGO under extended-warmup rule (drop-1 secondary, n=60, droprep1.py + verbatim cmp.py)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || std-rig uplift | std v
mixed L0 enc | 401.93 (395.57-403.36) | 391.24 (383.32-411.32) | -2.7% | 60/60 | OVERLAP || -2.5 | OVERLAP
mixed L0 dec | 1275.51 (1262.63-1275.51) | 1262.63 (1262.63-1275.51) | -1.0% | 60/60 | OVERLAP || -1.0 | OVERLAP
mixed L1 enc | 187.97 (185.02-189.68) | 196.23 (192.87-198.13) | +4.4% | 60/60 | SEPARATED(opt faster) || +4.3 | OVERLAP
mixed L1 dec | 1213.59 (1106.19-1275.51) | 1262.63 (1126.13-1329.79) | +4.0% | 60/60 | OVERLAP || +4.0 | OVERLAP
mixed L5 enc | 141.16 (139.81-142.21) | 148.72 (146.37-149.52) | +5.4% | 60/60 | SEPARATED(opt faster) || +5.4 | SEPARATED(opt faster)
mixed L5 dec | 1666.67 (1470.59-1760.56) | 1785.71 (1543.21-1926.08) | +7.1% | 60/60 | OVERLAP || +8.6 | OVERLAP
mixed L9 enc | 113.58 (112.28-114.37) | 118.48 (115.29-119.63) | +4.3% | 60/60 | SEPARATED(opt faster) || +4.2 | OVERLAP
mixed L9 dec | 1515.21 (1344.09-1562.50) | 1634.06 (1388.89-1736.11) | +7.8% | 60/60 | OVERLAP || +7.7 | OVERLAP
text L0 enc | 487.81 (484.50-490.20) | 482.63 (478.01-483.56) | -1.1% | 60/60 | SEPARATED(opt slower) || -1.2 | OVERLAP
text L0 dec | 1315.79 (1268.39-1322.75) | 1315.79 (1269.04-1315.79) | +0.0% | 60/60 | OVERLAP || -0.5 | OVERLAP
text L1 enc | 137.82 (136.34-138.35) | 151.98 (151.06-152.44) | +10.3% | 60/60 | SEPARATED(opt faster) || +10.3 | SEPARATED(opt faster)
text L1 dec | 830.56 (811.69-841.75) | 874.13 (850.34-886.52) | +5.2% | 60/60 | SEPARATED(opt faster) || +4.7 | OVERLAP
text L5 enc | 105.98 (105.29-106.25) | 110.94 (109.88-111.61) | +4.7% | 60/60 | SEPARATED(opt faster) || +4.7 | SEPARATED(opt faster)
text L5 dec | 830.56 (814.33-833.33) | 900.90 (865.05-925.93) | +8.5% | 60/60 | SEPARATED(opt faster) || +8.4 | SEPARATED(opt faster)
text L9 enc | 88.11 (87.81-88.40) | 91.69 (91.09-92.19) | +4.1% | 60/60 | SEPARATED(opt faster) || +4.1 | SEPARATED(opt faster)
text L9 dec | 827.81 (803.86-836.12) | 900.90 (861.48-929.71) | +8.8% | 60/60 | SEPARATED(opt faster) || +8.4 | SEPARATED(opt faster)
zeros L0 enc | 1524.39 (1524.39-1524.39) | 1524.39 (1524.39-1524.39) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 55/56 | OVERLAP || +0.0 | OVERLAP
zeros L1 enc | 2976.19 (2976.19-3125.00) | 3050.60 (2976.19-3125.00) | +2.5% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L5 enc | 2976.19 (2976.19-3125.00) | 3050.60 (2976.19-3125.00) | +2.5% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 60/60 | OVERLAP || +2.5 | OVERLAP
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP

PGO verdicts: 6 SEPARATED, 18 OVERLAP (R24: 7/17). 0 slower (16th straight 0-slower round).
mL9e SEP->OV +4.2 (base hi 114.18 > opt lo 114.14, overlap 0.04, suspect-opt:run2 tail-driven; mirror of R24 flip-up on 0.19 sliver).
tL5d SEP +8.4 (margin 10.98); tL9d SEP +8.4; tL1e +10.3 / tL5e +4.7 / tL9e +4.1 / mL5e +5.4.

PGO drop-1 verdicts: 10 SEPARATED, 14 OVERLAP. New vs std: tL1d +5.2 SEP / mL1e +4.4 SEP / mL9e +4.3 SEP / tL0e -1.1 SEP-slower (PGO-inherited L0 lean, flagged limitation per RULING-L0-DROP1-ENCODE rule 1, std primary clean).
Matrix uniformity: 0 flips (23/1 both ways, same zL0d floor cell n=54/60 drop-1).

## plateau re-derive (R25 tip)

mL9e opt rep-ramp (PGO bnew, rep medians across runs): 114.00 117.59 118.71 115.31 118.43 119.39 119.67. plateau = top-2 avg 119.53 (~119.5; R24 ~119). base ramp tops ~114. mechanism intact on R25 tip.
