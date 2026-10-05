# R27 RANKING (fresh hold-tip matrix n=70 + PGO reprice)

Tree: lanes/lane-4 @2b7238fd4 (R26 land, all-HOLD zero-src-delta; enc 3fec8aa3/dec 0dae2df4).
Box: MacBookAir.lan/27.0.1, ncpu=8, clang 21.0.0, pin taskpolicy-t0l0.
Matrix: RUNS=10 REPS=7 interleaved port-vs-in-process-Apple, both n=70.
Gap = (port-apple)/apple x100 (R5 convention). Medians MiB/s primary, MB/s alongside.
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (full-precision TSV re-derive).

## R27 gap ranking (worst port deficit first)

rank | cell | port MiB/s (band) | apple MiB/s (band) | port MB/s | apple MB/s | gap | n | verdict || R26 gap (R26#) | delta-pp
1 | mixed L9 enc | 112.31 (107.09-113.96) | 296.91 (278.40-301.20) | 117.77 | 311.33 | -62.2% | 70/70 | SEP Apple || -62.0% (#1) | -0.2
2 | text L9 enc | 87.81 (86.53-88.28) | 226.76 (223.79-228.31) | 92.08 | 237.78 | -61.3% | 70/70 | SEP Apple || -61.3% (#2) | +0.0
3 | mixed L5 enc | 140.61 (138.57-141.88) | 352.61 (340.60-357.14) | 147.44 | 369.74 | -60.1% | 70/70 | SEP Apple || -59.9% (#3) | -0.2
4 | mixed L1 enc | 187.41 (181.40-189.68) | 461.25 (452.74-464.68) | 196.51 | 483.66 | -59.4% | 70/70 | SEP Apple || -59.5% (#4) | +0.1
5 | text L1 enc | 137.36 (136.00-138.20) | 325.10 (321.67-326.37) | 144.03 | 340.89 | -57.7% | 70/70 | SEP Apple || -57.7% (#5) | +0.0
6 | text L5 enc | 105.80 (104.64-106.29) | 245.82 (241.25-247.06) | 110.94 | 257.76 | -57.0% | 70/70 | SEP Apple || -56.9% (#6) | -0.1
7 | mixed L0 enc | 399.36 (382.26-403.23) | 862.07 (837.27-862.07) | 418.76 | 903.95 | -53.7% | 70/70 | SEP Apple || -53.4% (#7) | -0.3
8 | mixed L1 dec | 1184.86 (1059.32-1275.51) | 2450.98 (2314.81-2500.00) | 1242.42 | 2570.04 | -51.7% | 70/70 | SEP Apple || -51.4% (#8) | -0.3
9 | text L0 enc | 485.44 (392.96-488.28) | 971.25 (823.22-1082.25) | 509.02 | 1018.43 | -50.0% | 70/70 | SEP Apple || -50.2% (#9) | +0.2
10 | text L9 dec | 827.81 (801.28-836.12) | 1543.21 (1524.39-1562.50) | 868.02 | 1618.17 | -46.4% | 70/70 | SEP Apple || -46.5% (#10) | +0.1
11 | mixed L0 dec | 1262.63 (1190.48-1275.51) | 2314.81 (2272.73-2314.81) | 1323.96 | 2427.25 | -45.5% | 70/70 | SEP Apple || -45.5% (#12) | +0.0
12 | text L5 dec | 827.81 (801.28-833.33) | 1515.15 (1461.99-1533.74) | 868.02 | 1588.75 | -45.4% | 70/70 | SEP Apple || -45.7% (#11) | +0.3
13 | zeros L5 enc | 2976.19 (2976.19-3125.00) | 5208.33 (4807.69-5208.33) | 3120.76 | 5461.33 | -42.9% | 70/70 | SEP Apple || -42.9% (#14) | +0.0
14 | text L1 dec | 830.56 (796.18-839.21) | 1412.43 (1396.65-1412.43) | 870.91 | 1481.04 | -41.2% | 70/70 | SEP Apple || -41.2% (#16) | +0.0
15 | text L0 dec | 1272.27 (1093.23-1316.49) | 2136.75 (1984.13-2475.25) | 1334.07 | 2240.54 | -40.5% | 70/70 | SEP Apple || -41.6% (#15) | +1.1
16 | zeros L1 enc | 3125.00 (2976.19-3125.00) | 5208.33 (4807.69-5255.68) | 3276.80 | 5461.33 | -40.0% | 70/70 | SEP Apple || -42.9% (#13) | +2.9
17 | mixed L5 dec | 1602.56 (1370.67-1760.56) | 2659.57 (2500.00-2717.39) | 1680.41 | 2788.76 | -39.7% | 70/70 | SEP Apple || -39.7% (#17) | +0.0
18 | mixed L9 dec | 1462.04 (1224.30-1562.50) | 2403.85 (2272.73-2450.98) | 1533.06 | 2520.62 | -39.2% | 70/70 | SEP Apple || -39.5% (#18) | +0.3
19 | zeros L0 enc | 1524.39 (1488.10-1524.39) | 1984.63 (1953.12-2016.13) | 1598.44 | 2081.04 | -23.2% | 70/70 | SEP Apple || -24.4% (#19) | +1.2
20 | zeros L0 dec | 62500.00 (62500.00-62500.00) | 31250.00 (31250.00-62500.00) | 65536.00 | 32768.00 | +100.0% | 64/70 | OVERLAP || +100.0% (#20) | +0.0
21 | zeros L9 enc | 2976.19 (2976.19-3125.00) | 919.12 (880.28-932.84) | 3120.76 | 963.77 | +223.8% | 70/70 | SEP port || +216.6% (#21) | +7.2
22 | zeros L1 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2840.91-6250.00) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#22) | +0.0
23 | zeros L5 dec | 31250.00 (31250.00-62500.00) | 5681.82 (2976.19-6250.00) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#23) | +0.0
24 | zeros L9 dec | 31250.00 (31250.00-62500.00) | 5681.82 (3125.00-6250.00) | 32768.00 | 5957.82 | +450.0% | 70/70 | SEP port || +450.0% (#24) | +0.0

## R26-SHIP-CONFIRM (tL9d + tL5d) + R26-HOLD reconfirm (d1 + V0-warmed)

rel% = (R27port-R26ref)/R26ref x100; gap-share pp = (R27port-R26tipport)/R27apple x100.
SHIP-CONFIRM = R27 arm median inside prior band (tL5d: PGO-stack arm vs R24 gate bnew band, same artifact class pure-T0-PGO; tL9d: tip code leg vs R26 tip band, code in tip since R23).
HOLD-reconfirm = R27 tip-port median inside R26 tip-port band (zero src delta) + banked stack still above tip band.

- text L5 dec (SHIP flagship, R24 +8.2 pure-PGO): PGO arm 904.16 (841.75-925.93) vs gate 896.06 (842.89-924.56): median INSIDE, rel +0.9%, gap-share +0.5pp (R27 apple 1515.15). CONFIRMED. code leg: tip 827.81 (801.28-833.33) vs R26 827.81 (798.72-833.33): median EXACT, rel +0.0%, gap-share +0.0pp, UNMOVED (zero src delta).
- text L9 dec (SHIP flagship, R23 +23.8 D1P4 code): tip 827.81 (801.28-836.12) vs R26 825.08 (803.86-836.12): rel +0.3%, gap-share +0.2pp, median inside, bands overlap. CONFIRMED (code leg UNMOVED).
- text L5 dec (d1 HOLD): banked d1 code 868.06 (836.12-874.13, +4.9 SEP n=35 G1) still above tip band (868.06 > 833.33) + B1B2a 925.93 above: HOLD stands. tip stable, code unmerged.
- mixed L9 enc (V0-warmed HOLD flagship): R27 112.31 (107.09-113.96) vs R26 tip 112.56 (107.30-114.06): rel -0.2%, gap-share -0.1pp, median inside, bands overlap. RECONFIRM. banked V0-warmed 119.39 (117.48-120.33, +4.7 SEP n=35) above tip band: HOLD stands.

## R26-tip stability (R27 tip port vs R26 tip port)

Zero src delta (R26 all-HOLD); all cells UNMOVED = bands overlap expected.

- mixed L0 enc: R27 399.36 (382.26-403.23) vs R26 401.93 (381.10-411.18): rel -0.6%. UNMOVED.
- mixed L0 dec: R27 1262.63 (1190.48-1275.51) vs R26 1262.63 (1190.48-1275.51): rel +0.0%. UNMOVED.
- mixed L1 enc: R27 187.41 (181.40-189.68) vs R26 186.85 (181.03-189.39): rel +0.3%. UNMOVED.
- mixed L1 dec: R27 1184.86 (1059.32-1275.51) vs R26 1190.48 (1059.32-1263.91): rel -0.5%. UNMOVED.
- mixed L5 enc: R27 140.61 (138.57-141.88) vs R26 140.37 (138.12-142.05): rel +0.2%. UNMOVED.
- mixed L5 dec: R27 1602.56 (1370.67-1760.56) vs R26 1602.56 (1373.63-1760.56): rel +0.0%. UNMOVED.
- mixed L9 enc: R27 112.31 (107.09-113.96) vs R26 112.56 (107.30-114.06): rel -0.2%. UNMOVED.
- mixed L9 dec: R27 1462.04 (1224.30-1562.50) vs R26 1453.68 (1225.49-1562.50): rel +0.6%. UNMOVED.
- text L0 enc: R27 485.44 (392.96-488.28) vs R26 482.63 (383.83-489.24): rel +0.6%. UNMOVED.
- text L0 dec: R27 1272.27 (1093.23-1316.49) vs R26 1285.36 (1116.52-1315.79): rel -1.0%. UNMOVED.
- text L1 enc: R27 137.36 (136.00-138.20) vs R26 137.51 (135.86-138.27): rel -0.1%. UNMOVED.
- text L1 dec: R27 830.56 (796.18-839.21) vs R26 830.56 (796.18-841.75): rel +0.0%. UNMOVED.
- text L5 enc: R27 105.80 (104.64-106.29) vs R26 105.91 (104.77-106.25): rel -0.1%. UNMOVED.
- text L5 dec: R27 827.81 (801.28-833.33) vs R26 827.81 (798.72-833.33): rel +0.0%. UNMOVED.
- text L9 enc: R27 87.81 (86.53-88.28) vs R26 87.78 (86.42-88.25): rel +0.0%. UNMOVED.
- text L9 dec: R27 827.81 (801.28-836.12) vs R26 825.08 (803.86-836.12): rel +0.3%. UNMOVED.
- zeros L0 enc: R27 1524.39 (1488.10-1524.39) vs R26 1524.39 (1484.63-1524.39): rel +0.0%. UNMOVED.
- zeros L0 dec: R27 62500.00 (62500.00-62500.00) vs R26 62500.00 (62500.00-62500.00): rel +0.0%. UNMOVED.
- zeros L1 enc: R27 3125.00 (2976.19-3125.00) vs R26 2976.19 (2976.19-3125.00): rel +5.0% MEDIAN-QUANTIZATION (band identical, inside+overlap). UNMOVED.
- zeros L1 dec: R27 31250.00 (31250.00-62500.00) vs R26 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L5 enc: R27 2976.19 (2976.19-3125.00) vs R26 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L5 dec: R27 31250.00 (31250.00-62500.00) vs R26 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.
- zeros L9 enc: R27 2976.19 (2976.19-3125.00) vs R26 2976.19 (2976.19-3125.00): rel +0.0%. UNMOVED.
- zeros L9 dec: R27 31250.00 (31250.00-62500.00) vs R26 31250.00 (31250.00-62500.00): rel +0.0%. UNMOVED.

## PGO adjudication (bench vs build-pgo/bench, --ab n=70, EXACT 24/24)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || R26 uplift | R26 v
mixed L0 enc | 401.93 (382.26-404.53) | 390.62 (376.51-411.46) | -2.8% | 70/70 | OVERLAP || -2.5% | OVERLAP
mixed L0 dec | 1275.51 (1261.36-1275.51) | 1262.63 (1237.62-1275.51) | -1.0% | 70/70 | OVERLAP || -1.0% | OVERLAP
mixed L1 enc | 187.55 (183.02-189.71) | 195.92 (189.11-197.82) | +4.5% | 70/70 | OVERLAP || +4.6% | OVERLAP
mixed L1 dec | 1179.25 (1049.54-1275.51) | 1250.00 (1059.32-1329.79) | +6.0% | 70/70 | OVERLAP || +4.0% | OVERLAP
mixed L5 enc | 140.92 (139.18-142.05) | 148.54 (143.51-149.70) | +5.4% | 70/70 | SEPARATED(opt faster) || +5.1% | OVERLAP
mixed L5 dec | 1623.38 (1404.49-1760.56) | 1785.71 (1436.78-1923.08) | +10.0% | 70/70 | OVERLAP || +9.3% | OVERLAP
mixed L9 enc | 113.02 (109.77-114.36) | 117.37 (112.69-119.17) | +3.8% | 70/70 | OVERLAP || +3.9% | OVERLAP
mixed L9 dec | 1488.10 (1302.08-1562.50) | 1602.56 (1302.08-1736.11) | +7.7% | 70/70 | OVERLAP || +7.0% | OVERLAP
text L0 enc | 487.33 (480.31-490.20) | 480.31 (471.52-483.56) | -1.4% | 70/70 | OVERLAP || -1.3% | OVERLAP
text L0 dec | 1315.79 (1269.04-1315.79) | 1308.90 (1262.63-1315.79) | -0.5% | 70/70 | OVERLAP || -0.5% | OVERLAP
text L1 enc | 137.70 (134.60-138.20) | 151.79 (147.12-152.35) | +10.2% | 70/70 | SEPARATED(opt faster) || +10.2% | SEPARATED
text L1 dec | 827.81 (791.14-841.75) | 865.05 (819.40-883.71) | +4.5% | 70/70 | OVERLAP || +4.5% | OVERLAP
text L5 enc | 105.86 (105.12-106.25) | 110.96 (109.88-111.72) | +4.8% | 70/70 | SEPARATED(opt faster) || +4.7% | SEPARATED
text L5 dec | 827.81 (801.28-833.33) | 904.16 (841.75-925.93) | +9.2% | 70/70 | SEPARATED(opt faster) || +7.9% | SEPARATED
text L9 enc | 88.11 (87.08-88.37) | 91.44 (90.36-92.18) | +3.8% | 70/70 | SEPARATED(opt faster) || +4.1% | SEPARATED
text L9 dec | 827.81 (801.28-836.12) | 891.27 (850.34-929.37) | +7.7% | 70/70 | SEPARATED(opt faster) || +8.2% | SEPARATED
zeros L0 enc | 1524.39 (1520.76-1524.39) | 1524.39 (1488.10-1524.39) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 64/66 | OVERLAP || +0.0% | OVERLAP
zeros L1 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L5 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 70/70 | OVERLAP || +0.0% | OVERLAP

## PGO under extended-warmup rule (drop-1 secondary, n=60, droprep1.py + verbatim cmp.py)

cell | base MiB/s (band) | pgo MiB/s (band) | uplift | n | verdict || std-rig uplift | std v
mixed L0 enc | 402.58 (395.57-404.66) | 391.85 (382.26-413.91) | -2.7% | 60/60 | OVERLAP || -2.8 | OVERLAP
mixed L0 dec | 1275.51 (1262.63-1275.51) | 1262.63 (1262.63-1275.51) | -1.0% | 60/60 | OVERLAP || -1.0 | OVERLAP
mixed L1 enc | 188.25 (185.74-189.97) | 196.23 (193.50-198.10) | +4.2% | 60/60 | SEPARATED(opt faster) || +4.5 | OVERLAP
mixed L1 dec | 1201.92 (1096.49-1275.51) | 1262.63 (1126.13-1331.22) | +5.1% | 60/60 | OVERLAP || +6.0 | OVERLAP
mixed L5 enc | 141.08 (139.65-142.06) | 148.63 (145.98-149.70) | +5.4% | 60/60 | SEPARATED(opt faster) || +5.4 | SEPARATED(opt faster)
mixed L5 dec | 1644.74 (1453.49-1760.56) | 1824.91 (1543.21-1923.08) | +11.0% | 60/60 | OVERLAP || +10.0 | OVERLAP
mixed L9 enc | 113.48 (110.59-114.36) | 117.59 (113.62-119.29) | +3.6% | 60/60 | OVERLAP || +3.8 | OVERLAP
mixed L9 dec | 1515.21 (1344.09-1562.50) | 1634.06 (1388.89-1736.11) | +7.8% | 60/60 | OVERLAP || +7.7 | OVERLAP
text L0 enc | 487.33 (481.70-490.20) | 480.77 (471.17-483.56) | -1.3% | 60/60 | OVERLAP || -1.4 | OVERLAP
text L0 dec | 1315.79 (1269.04-1315.79) | 1308.90 (1262.63-1315.79) | -0.5% | 60/60 | OVERLAP || -0.5 | OVERLAP
text L1 enc | 137.82 (136.45-138.20) | 151.93 (147.12-152.35) | +10.2% | 60/60 | SEPARATED(opt faster) || +10.2 | SEPARATED(opt faster)
text L1 dec | 830.56 (811.43-841.75) | 866.55 (827.00-886.52) | +4.3% | 60/60 | OVERLAP || +4.5 | OVERLAP
text L5 enc | 105.91 (105.35-106.25) | 111.06 (110.08-111.81) | +4.9% | 60/60 | SEPARATED(opt faster) || +4.8 | SEPARATED(opt faster)
text L5 dec | 827.81 (814.33-833.33) | 905.80 (862.07-925.93) | +9.4% | 60/60 | SEPARATED(opt faster) || +9.2 | SEPARATED(opt faster)
text L9 enc | 88.15 (87.84-88.37) | 91.51 (90.80-92.19) | +3.8% | 60/60 | SEPARATED(opt faster) || +3.8 | SEPARATED(opt faster)
text L9 dec | 830.57 (806.45-836.12) | 894.46 (868.06-929.37) | +7.7% | 60/60 | SEPARATED(opt faster) || +7.7 | SEPARATED(opt faster)
zeros L0 enc | 1524.39 (1520.76-1524.39) | 1524.39 (1488.10-1524.39) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L0 dec | 62500.00 (62500.00-62500.00) | 62500.00 (62500.00-62500.00) | +0.0% | 54/56 | OVERLAP || +0.0 | OVERLAP
zeros L1 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L1 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L5 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L5 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L9 enc | 2976.19 (2976.19-3125.00) | 2976.19 (2976.19-3125.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP
zeros L9 dec | 62500.00 (31250.00-62500.00) | 62500.00 (31250.00-62500.00) | +0.0% | 60/60 | OVERLAP || +0.0 | OVERLAP

PGO verdicts: 6 SEPARATED, 18 OVERLAP (R26: 5/19). 0 slower (18th straight 0-slower round).
mL5e SEP +5.4 FLIP-BACK (R25 SEP +5.4 -> R26 OV +5.1 -> R27 SEP +5.4; gap opt-lo 143.51 - base-hi 142.05 = 1.46).
tripwire review (Q1 PRELIM + t3watch1): (i) drop-1 SEP +5.4 agrees = SIGNAL, TRIPPED -> review conducted;
(ii) run5 recurs low (144.01 vs pack 148.1-149.2, min 126.65) as DRAG not driver (SEP holds with run5 in; ex-run5 cleaner); run7 clean (148.63); single-index 2x = FLAG, T3 promotion needs SEP-slower (absent);
(iii) no slower. VERDICT mL5e SEP +5.4 STANDS, disclosed + T3 carried (3rd recurrence = pattern).
tL5d SEP +9.2 (was +7.9; base 827.81, opt 904.16); tL9d SEP +7.7 (was +8.2; base 827.81, opt 891.27).
tL1e +10.2 / tL5e +4.8 / tL9e +3.8.

PGO drop-1 verdicts: 7 SEPARATED, 17 OVERLAP. New vs std: mL1e +4.2 SEP. tL0e drop-1 -1.3 OV (R26 SEP-slower limitation NOT reproduced; std primary clean both waves).
Matrix uniformity: 0 flips (23/1 both ways, same zL0d floor cell n=54/60 drop-1).

## plateau re-derive (R27 tip)

mL9e opt rep-ramp (PGO bnew, rep medians across runs): 113.84 117.21 117.87 115.05 117.76 118.88 119.16. plateau = top-2 avg 119.02 (~119.0; R26 119.31, R25 119.53). base ramp tops ~114 (109.94 112.56 113.43 112.51 113.90 114.16 114.36, top-2 114.26). mechanism intact on R27 tip.
