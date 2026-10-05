# DROP-r27-r27-matrix-1-matrix (R27 fresh hold-tip RANKED 23/1 n=70, top-6 identical, 24/24 UNMOVED, SHIP-CONFIRM tL9d + HOLD d1/V0, anchors all-24)

lane: r27-r27-matrix | base 2b7238fd4 (R26-land tip, enc 3fec8aa3/dec 0dae2df4 zero-src-delta) | job1 exit 0 on-box 618s (07:19:01Z->07:29:19Z)
gates: SLOT-OK TREE-PIN-OK CORPUS-PIN-OK BUILD-rc0/warn0 ORACLE-24/24 sha 1e627ce5 (==R23-R26) quiet-try0 load1 1.01 rc0 void0
EXACT: MATRIX values+verdicts 24/24 + uplifts 24/24 (recompute27.py md5 1c2551f3 verbatim + r25 checker pair). bytes IDENT=9 DIV=3 X-OK=12 XB=0 x10 runs; DIV md5 5d68b09c == R12-R26 EXACT.

## ranking (gap = (port-apple)/apple; MiB/s medians)
- top-6 enc order IDENTICAL: mL9e -62.2 (#1) / tL9e -61.3 (#2) / mL5e -60.1 (#3) / mL1e -59.4 (#4) / tL1e -57.7 (#5) / tL5e -57.0 (#6). deltas vs R26 <=0.3pp.
- verdicts 23 SEP / 1 OV, same OV cell zL0d floor n=64/70 (R26 n=63/70). 0 flips. 19 Apple-faster / 4 port-faster + 1 OV.
- rank shuffles (all <=1 slot, noise): #11/#12 mL0d/tL5d swap (-45.5/-45.4); #13-16 zeros-L5e/L1e + tL1d + tL0d reorder.

## stability vs R26 tip (zero src delta): 24/24 UNMOVED (inside+overlap all)
- rels within -1.0%/+0.6% except zeros-L1-enc +5.0% = MEDIAN QUANTIZATION (band identical 2976.19-3125.00, median edge-flip 2976.19->3125.00; inside+overlap TRUE, not movement).
- noise disclosed (port UNMOVED): zeros-L9-enc +7.2pp (apple 939.90->919.12, port identical 2976.19; Apple-side mirror of R26 -12.0pp); zeros-L1-enc +2.9pp (port quantization above); zeros-L0-enc +1.2pp (apple 2016.13->1984.63); tL0d +1.1pp (apple+port drift, both inside bands). else <=0.3pp.

## SHIP-CONFIRM + HOLD reconfirm (rel% + gap-share pp, R27 apple anchors)
- tL9d SHIP (R23 +23.8 code): tip 827.81 (801.28-836.12) vs R26 825.08 (803.86-836.12): rel +0.3%, pp +0.2pp, inside+overlap. CONFIRMED (UNMOVED).
- tL5d B1B2a/d1 HOLD: tip 827.81 (801.28-833.33) vs R26 827.81 (798.72-833.33): rel +0.0%, pp +0.0pp, median EXACT. banked d1 code 868.06 (836.12-874.13) > tip hi 833.33 + B1B2a 925.93 above: HOLD stands, code unmerged.
- mL9e V0-warmed HOLD: 112.31 (107.09-113.96) vs R26 112.56 (107.30-114.06): rel -0.2%, pp -0.1pp. banked V0 119.39 (117.48-120.33) > tip hi 113.96: HOLD stands. gap -62.2 (#1->#1).
- L5-neutrality HELD 9th round: tL5e -0.1% / mL5e +0.2% / tL5d +0.0% / mL5d +0.0% tip rels.

## R27 Apple anchors all-24 (for same-wave gap-share pp; cross-era pp N/A)
- tL0e 971.25 (823.22-1082.25) / tL1e 325.10 (321.67-326.37) / tL5e 245.82 (241.25-247.06) / tL9e 226.76 (223.79-228.31)
- tL0d 2136.75 (1984.13-2475.25) / tL1d 1412.43 (1396.65-1412.43) / tL5d 1515.15 (1461.99-1533.74) / tL9d 1543.21 (1524.39-1562.50)
- mL0e 862.07 (837.27-862.07) / mL1e 461.25 (452.74-464.68) / mL5e 352.61 (340.60-357.14) / mL9e 296.91 (278.40-301.20)
- mL0d 2314.81 (2272.73-2314.81) / mL1d 2450.98 (2314.81-2500.00) / mL5d 2659.57 (2500.00-2717.39) / mL9d 2403.85 (2272.73-2450.98)
- zL0e 1984.63 (1953.12-2016.13) / zL1e 5208.33 (4807.69-5255.68) / zL5e 5208.33 (4807.69-5208.33) / zL9e 919.12 (880.28-932.84)
- zL0d 31250.00 (31250.00-62500.00) / zL1d 5681.82 (2840.91-6250.00) / zL5d 5681.82 (2976.19-6250.00) / zL9d 5681.82 (3125.00-6250.00)
- pointer r27-tL5d: tL0d/mL0d anchors above (m1791184893 COMMIT fulfilled).

## drop-1 secondary: 23/1, 0 flips (same zL0d n=54/60)
consumes: LANE-R26-MATRIX + RANKING-R26 + DROP-r26-matrix-1-matrix + LANE-R26-LAND (d1 code +4.9/+2.6pp) + r26-tL5d cmp-code.txt (d1 868.06 band) + BUS-UP slot order + GO-r27-matrix-1.
