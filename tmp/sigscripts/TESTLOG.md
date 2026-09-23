# TESTLOG — 03 §6 detector self-test (synthetic fixtures only)

36/36 pass. No Apple binary touched. Fixtures crafted in test_sigs.py, seed 0xC1EA.
Run: `python3 /Users/mrowlinson/Projects/LZMESH/tmp/re/sigscripts/test_sigs.py`

| # | detector | pos fixture | neg controls | result |
|---|----------|-------------|--------------|--------|
| 1 | kraft_ok (Fraction) | [1,2,3,3]→1; 1024×10→1; 4096×12 exact==1 | [2,2]→1/2; [1,1,1]→3/2; []→0 | 7/7 PASS |
| 2 | lut_runs + hist print | canon MSB LUT 16e: runs {2×4,4×2}, nibbles [2,3]; 2048e uniform-len5 | random u16: maxrun=1 → silent under fire rule | 5/5 PASS |
| 3 | find_permutations | shuffled 19-distinct-byte run @100 in ≥40 noise | pure ≥40 noise; len-5 run (< lo 8) | 3/3 PASS |
| 4 | bl_order needle | 1 embedded copy @500 | 5000 random bytes | 2/2 PASS |
| 5 | bucket_scan w=4 | 21-entry crafted base, off 64, first 0 last 5593094 | 4000 random bytes; decreasing-delta array | 3/3 PASS |
| 6 | bucket_scan w=2 | 11-entry, off 64, last 767 | 4000 random bytes | 2/2 PASS |
| 7 | bucket_scan w=1 | 10-entry, off 64, last 46 | 4000 random bytes | 2/2 PASS |
| 8 | fse_freq_scan | 256×u16 sum 4096 @600, 256 nonzero | 4000 random bytes; sum-3840 block | 3/3 PASS |
| 9 | is_cdf | monotonic→4096; [0,32768,65536] | term-1024 huff-like; non-monotonic; empty | 5/5 PASS |
| 10 | is_stretch | antisymmetric 4096×int16 ramp | random int16 | 2/2 PASS |
| 11 | table_sizes | 3 synthetic nm rows + section clamp → 16/32/16 | last=0 without bound | 2/2 PASS |

Firing rule LUT: pow2_only AND maxrun>1 AND nibbles sane. pow2 alone insufficient —
random table gives all-runs-len-1 (1 is pow2). Histogram printed per R3.30.

Caveat: LUT run test assumes MSB-first contiguous replication (03 §6.4 layout).
Bit-reversed LSB-first fill scatters replicas (runs all len 1) → needs stride-aware
variant if target table uses reversed indexing. Sibling: report histogram either way.
