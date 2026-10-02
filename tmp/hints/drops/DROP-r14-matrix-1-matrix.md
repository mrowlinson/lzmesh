# DROP-r14-matrix-1-matrix (fresh R13-shipped tip n=70; EXACT-24/24 x2, oracle green)

Tree: lanes/lane-4 @2c00ece7c (R13 SHIP l0res, enc 992a8804). Box Air/27.0.1 clang 21, pin t0l0.
Gates: MATRIX EXACT-24/24 + UPLIFT EXACT-24/24; oracle-gate 24/24 + local recheck; 23 SEP/1 OV;
rows 20/20x168; gate 264/264; voids 0; DIV md5 5d68b09c == R13 (l0res perf-only confirmed).

R13-projection CONFIRM (l0res A/B-opt bands; rel = (R14-R13opt)/R13opt):
- mL0e: R14 401.93 (382.26-407.17) MiB/s = 421.45 MB/s vs opt 408.50 (383.91-412.54).
  rel -1.6%, median inside. CONFIRM. gap -53.4% (proj -52.6, apple 862.07 flat).
- mL1e: R14 174.83 (170.07-176.33) = 183.32 MB/s vs opt 175.56 (171.00-176.95).
  rel -0.4%, inside. CONFIRM. gap -62.1% (proj -61.9).
- mL5e: R14 130.96 (129.00-132.42) = 137.32 MB/s vs opt 131.30 (129.45-132.42).
  rel -0.3%, inside. CONFIRM. gap -62.5% (proj -62.5 EXACT).

tl1-HOLD unchanged-check (H5 unmerged; overlap rule, rel vs R13 tip):
- tL1e: R14 128.70 (127.29-129.33) = 134.95 MB/s vs R13 tip 127.94 (126.24-128.61).
  rel +0.6%, bands overlap. UNCHANGED. note: median 0.09 over R13 p90 (noise; far from H5-sized jump).
- tL5e: R14 101.98 (100.88-102.46) = 106.93 MB/s vs R13 tip 101.83 (100.64-102.25).
  rel +0.1%, median inside. UNCHANGED. gap -58.6% (R13 -58.6, +0.0pp).

Top-5 (same order as R13): mL9e -64.8 (104.43/109.50) / tL9e -64.7 (80.10/83.99) /
mL5e -62.5 / mL1e -62.1 / tL1e -60.4.
Watch: mL9e 104.43 (+3.3% vs R13, inside l0res A/B-opt 101.35-105.77; OV-consistent g1 drift).
Noise (disclosed): tL0e -52.6 (apple 997 vs 933 drift, wide bands); zL9e +214.3 (apple floor drift).
PGO next (pid 30002); drop-2 follows with PGO-stack re-price.
