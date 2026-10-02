# DROP-r15-matrix-1-matrix (fresh R14-land tip n=70; EXACT-24/24 x2, oracle green)

Tree: lanes/lane-4 @a131f7ce8 (R14 land, 0 ships; enc 992a8804). Box Air/27.0.1 clang 21, pin t0l0.
Gates: MATRIX EXACT-24/24 + UPLIFT EXACT-24/24; oracle-gate 24/24 (sha 1e627ce5 == R14);
23 SEP/1 OV; rows 20/20x168; gate 264/264; voids 0; DIV md5 5d68b09c == R14 (bytes untouched).

R13-stability CONFIRM (l0res A/B-opt bands; rel = (R15-R13opt)/R13opt):
- mL0e: R15 396.83 (370.92-412.68) MiB/s = 416.11 MB/s vs opt 408.50 (383.91-412.54).
  rel -2.9%, median inside. CONFIRM. gap -54.0% (R14 -53.4, -0.6pp).
- mL1e: R15 174.34 (158.37-176.55) = 182.81 MB/s vs opt 175.56 (171.00-176.95).
  rel -0.7%, inside. CONFIRM. gap -62.1% (R14 -62.1, +0.0pp).
- mL5e: R15 130.48 (124.85-132.29) = 136.82 MB/s vs opt 131.30 (129.45-132.42).
  rel -0.6%, inside. CONFIRM. gap -62.6% (R14 -62.5, -0.1pp).

R14-HOLD unchanged-check (HOLDs unmerged; overlap rule, rel vs R14 tip):
- tL1e: R15 128.40 (121.55-129.20) = 134.64 MB/s vs R14 tip 128.70 (127.29-129.33).
  rel -0.2%, bands overlap, median inside. UNCHANGED. gap -60.5% (R14 -60.4, -0.1pp).
- tL5e: R15 101.79 (98.77-102.38) = 106.73 MB/s vs R14 tip 101.98 (100.88-102.46).
  rel -0.2%, median inside. UNCHANGED. gap -58.4% (R14 -58.6, +0.2pp).
- mL9e: R15 104.21 (98.06-105.40) = 109.27 MB/s vs R14 tip 104.43 (99.68-105.32).
  rel -0.2%, median inside. UNCHANGED. gap -64.7% (R14 -64.8, +0.1pp).
(mL5e rides in CONFIRM: mL9-best cell is also an R13-ship cell.)

Top-5 (same cells as R14; #1/#2 swap on 0.1pp noise): tL9e -64.8 (79.82/83.70) /
mL9e -64.7 (104.21/109.27) / mL5e -62.6 / mL1e -62.1 / tL1e -60.5.
UNMOVED 18/18 (loudest rels: mL9d +3.1% / mL1d -2.6%, wide-band noise, overlap).
Noise (disclosed): zL9e +223.8 (apple floor-band 919 vs 947 drift, display-only);
tL0d -47.2 (apple 2381 vs 2294 drift, wide bands); tL0e -54.3 (apple 1037 vs 997 drift).
PGO: 6 SEP/18 OV, 0 slower (6th straight); drop-2 has the re-price.
