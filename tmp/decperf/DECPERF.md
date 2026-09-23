# DECPERF — LZMESH decode throughput (clean-room black-box)

Rig: MacBookPro18,4, Apple M1 Max 10c, 32GB, macOS 27.0 26A428, Darwin 27.0.0.
Oracle: dyld shared-cache libcompression via dlopen("/usr/lib/libcompression.dylib").
Timers: clock_gettime(CLOCK_MONOTONIC) user-space only. No root. lldb unused.
Units: MB/s = 1e6 bytes/s. Decode bytes = original size. Medians (+min in CSV).
Cells: 128 (4 levels × 8 sizes × 4 corpora). All verify OK, walk_ok=1 all cells.
Predictions: PREDICTIONS.md (mtime precedes probe start; see rig.txt + run.log).
encperf2: NEVER read (wall). Ratios below same-rig same-run; join keys recorded §B5.

Method: per cell: 1 encode (verify roundtrip + block walk), warmup 1–2, then N timed
encodes + N timed decodes (N: 200 @ ≤4K, 100 @ 16K, 50 @ 64K, 20 @ 256K, 10 @ 1M,
5 @ 4M, 3 @ 16M); median reported. Corpora: text (deterministic word-table English),
zeros, random (xorshift64* seed fixed), mixed (4K text/4K random interleave; sizes
<8K are pattern prefixes, so 1K/4K mixed == text — visible in identical numbers).
Probe: 2026-09-17T04:40:06Z–04:40:14Z (8 s). Follow-ups: confirm.csv, footerwalk.txt.

CAVEAT (heavy tails): large cells show run-to-run variance ±15% typical, tails to
2–3x (suspect P/E-core migration, unproven — U7). Evidence: T1 random-16M identical
streams (enc 16777222 all 24 runs): 389–626 µs, median 452 µs. T3 text-1M same op:
213–710 µs, min matches main median. E01-4M-mixed main: median 2244 µs vs min
838 µs. Headline numbers = medians; min column in CSV bounds capability.

## A. Decode throughput medians (MB/s) — 128 cells

### A1. text

| size | E00 | E01 | E05 | E09 |
|------|-----|-----|-----|-----|
| 1K | 512.00 | 341.33 | 256.00 | 256.00 |
| 4K | 1365.33 | 819.20 | 819.20 | 819.20 |
| 16K | 2048.00 | 1820.44 | 2048.00 | 2048.00 |
| 64K | 2259.86 | 2849.39 | 3120.76 | 3048.19 |
| 256K | 2427.26 | 3883.61 | 4332.96 | 4369.07 |
| 1M | 2054.02 | 4228.13 | 5017.11 | 5077.85 |
| 4M | 2123.70 | 4190.11 | 5065.58 | 5210.32 |
| 16M | 2240.85 | 3537.26 | 3722.48 | 3986.98 |

### A2. zeros

| size | E00 | E01 | E05 | E09 |
|------|-----|-----|-----|-----|
| 1K | 1024.00 | 1024.00 | 1024.00 | 1024.00 |
| 4K | 4096.00 | 2048.00 | 4096.00 | 4096.00 |
| 16K | 16384.00 | 4096.00 | 4096.00 | 4096.00 |
| 64K | 21845.33 | 5461.33 | 5041.23 | 5041.23 |
| 256K | 29127.11 | 5295.84 | 5461.33 | 5461.33 |
| 1M | 32768.00 | 5461.33 | 5461.33 | 4821.04 |
| 4M | 34379.54 | 4696.87 | 4539.29 | 4793.49 |
| 16M | 17403.75 | 3880.92 | 3866.61 | 4547.90 |

### A3. random (all single raw blocks; level deltas = noise, proven T1)

| size | E00 | E01 | E05 | E09 |
|------|-----|-----|-----|-----|
| 1K | 1024.00 | 1024.00 | 1024.00 | 1024.00 |
| 4K | 4096.00 | 4096.00 | 4096.00 | 4096.00 |
| 16K | 16384.00 | 16384.00 | 16384.00 | 16384.00 |
| 64K | 32768.00 | 32768.00 | 32768.00 | 32768.00 |
| 256K | 58254.22 | 52428.80 | 52428.80 | 43690.67 |
| 1M | 38836.15 | 40329.85 | 30393.51 | 42799.02 |
| 4M | 21959.71 | 29330.80 | 29330.80 | 33288.13 |
| 16M | 25614.07 | 18477.11 | 38043.57 | 37449.14 |

T1 pooled best random-16M: 452 µs → ~37100 MB/s (24 interleaved runs, all levels).

### A4. mixed

| size | E00 | E01 | E05 | E09 |
|------|-----|-----|-----|-----|
| 1K | 512.00 | 341.33 | 256.00 | 256.00 |
| 4K | 1365.33 | 819.20 | 819.20 | 819.20 |
| 16K | 1820.44 | 2730.67 | 2730.67 | 2730.67 |
| 64K | 2114.06 | 4369.07 | 4369.07 | 4369.07 |
| 256K | 2299.51 | 5461.33 | 4854.52 | 5825.42 |
| 1M | 2455.68 | 5363.56 | 4120.14 | 3979.42 |
| 4M | 1929.30 | 1869.12 | 4324.02 | 4132.32 |
| 16M | 2200.87 | 5029.14 | 3749.10 | 5194.18 |

## B. Decode ÷ encode ratio per cell (same-rig, same-run)

### B1. text

| size | E00 | E01 | E05 | E09 |
|------|-----|-----|-----|-----|
| 1K | 3.500 | 7.667 | 6.250 | 25.000 |
| 4K | 3.333 | 5.800 | 6.600 | 20.600 |
| 16K | 2.500 | 4.889 | 6.500 | 15.875 |
| 64K | 2.379 | 4.478 | 6.143 | 12.256 |
| 256K | 2.301 | 6.178 | 6.612 | 9.442 |
| 1M | 1.992 | 5.139 | 7.624 | 10.499 |
| 4M | 2.343 | 8.697 | 9.676 | 13.135 |
| 16M | 3.533 | 7.314 | 10.258 | 15.048 |

### B2. zeros (encode FASTER than decode at E01+ ≥256K)

| size | E00 | E01 | E05 | E09 |
|------|-----|-----|-----|-----|
| 1K | 5.000 | 15.000 | 15.000 | 86.000 |
| 4K | 6.000 | 9.500 | 20.000 | 92.000 |
| 16K | 12.000 | 7.125 | 6.500 | 25.500 |
| 64K | 12.667 | 2.167 | 2.154 | 16.731 |
| 256K | 14.889 | 0.788 | 0.906 | 3.625 |
| 1M | 17.672 | 0.432 | 0.440 | 1.025 |
| 4M | 17.984 | 0.290 | 0.329 | 0.470 |
| 16M | 11.483 | 0.247 | 0.233 | 0.313 |

### B3. random

| size | E00 | E01 | E05 | E09 |
|------|-----|-----|-----|-----|
| 1K | 9.000 | 21.000 | 22.000 | 93.000 |
| 4K | 12.000 | 25.000 | 30.000 | 102.000 |
| 16K | 22.000 | 41.000 | 43.000 | 122.000 |
| 64K | 38.500 | 48.500 | 53.500 | 123.500 |
| 256K | 60.889 | 63.100 | 88.600 | 87.500 |
| 1M | 48.574 | 44.231 | 41.913 | 66.490 |
| 4M | 31.440 | 37.273 | 44.350 | 52.071 |
| 16M | 30.531 | 33.330 | 60.646 | 84.386 |

### B4. mixed

| size | E00 | E01 | E05 | E09 |
|------|-----|-----|-----|-----|
| 1K | 3.500 | 8.000 | 6.250 | 24.250 |
| 4K | 3.333 | 5.600 | 6.400 | 21.100 |
| 16K | 2.667 | 8.167 | 9.333 | 21.667 |
| 64K | 2.597 | 8.133 | 10.767 | 19.233 |
| 256K | 2.447 | 7.917 | 13.583 | 23.267 |
| 1M | 2.458 | 14.790 | 9.644 | 12.125 |
| 4M | 2.117 | 5.140 | 20.108 | 13.969 |
| 16M | 3.073 | 14.123 | 20.821 | 32.459 |

### B5. encperf2 comparability

encperf2 numbers never read (wall). Ratios above need no join (same binary, same
run, same rig). Future join keys: rig MacBookPro18,4/M1Max/26A428; sizes
1K–16M; levels E00/E01/E05/E09; corpora = decperf.c gens (text word-table v1,
xorshift64* seeds 0x1234…/0xC0FF…, mixed 4K interleave). Cross-rig ratio joins
invalid without encperf2 rig record. Encode medians below (same run) for reference.

## C. Encode medians same run (MB/s, denominators of §B)

text E00: 146.29, 409.60, 819.20, 949.80, 1054.91, 1031.05, 906.29, 634.18
text E01: 44.52, 141.24, 372.36, 636.27, 628.64, 822.74, 481.77, 483.60
text E05: 40.96, 124.12, 315.08, 508.03, 655.36, 658.03, 523.50, 362.90
text E09: 10.24, 39.77, 129.01, 248.71, 462.74, 483.66, 396.66, 264.96
zeros E00: 204.80, 682.67, 1365.33, 1724.63, 1956.30, 1854.25, 1911.72, 1515.56
zeros E01: 68.27, 215.58, 574.88, 2520.62, 6721.64, 12633.45, 16194.22, 15694.31
zeros E05: 68.27, 204.80, 630.15, 2340.57, 6026.30, 12409.18, 13797.05, 16578.28
zeros E09: 11.91, 44.52, 160.63, 301.31, 1506.57, 4702.13, 10205.12, 14525.73
random E00: 113.78, 341.33, 744.73, 851.12, 956.73, 799.52, 698.47, 838.94
random E01: 48.76, 163.84, 399.61, 675.63, 830.88, 911.81, 786.92, 554.36
random E05: 46.55, 136.53, 381.02, 612.49, 591.75, 725.16, 661.35, 627.30
random E09: 11.01, 40.16, 134.30, 265.33, 499.32, 643.69, 639.28, 443.78
mixed E00: 146.29, 409.60, 682.67, 814.11, 939.58, 999.12, 911.41, 716.30
mixed E01: 42.67, 146.29, 334.37, 537.18, 689.85, 362.64, 363.62, 356.10
mixed E05: 40.96, 128.00, 292.57, 405.80, 357.39, 427.21, 215.04, 180.07
mixed E09: 10.56, 38.82, 126.03, 227.16, 250.38, 328.19, 295.81, 160.03
(sizes ascend 1K 4K 16K 64K 256K 1M 4M 16M per row)

Fixed overheads: decode ~1–4 µs (random 1K: 1 µs; text 1K E05: 4 µs).
Encode: E00 ~5–9 µs, E01/E05 ~15–25 µs, E09 ~86–100 µs @1K (E09 hash alloc suspected, U8).

## D. Stream shapes (enc bytes; blocks)

text enc E00: 636, 2375, 9365, 37549, 150544, 602968, 2416883, 9669495
text enc E01: 367, 735, 2036, 6680, 22087, 84377, 337706, 1366513
text enc E05: 378, 725, 1954, 6297, 20419, 76894, 302792, 1207037
text enc E09: 378, 725, 1955, 6299, 20412, 76694, 302497, 1204708
zeros enc E00: 27, 27, 27, 79, 157, 491, 1795, 7021
zeros enc E01/E05/E09: 27 all sizes (single-block RUN-27 analog)
random enc all levels: size+6 (single raw block + FF)
mixed enc E00: 636, 2375, 14427, 57709, 230529, 922308, 3691675, 14768326
mixed enc E01: 367, 735, 9575, 37176, 145130, 577361, 2308193, 9232987
mixed enc E05: 378, 725, 9483, 36867, 143435, 567877, 2269310, 9074996
mixed enc E09: 378, 725, 9485, 36866, 143410, 568051, 2272933, 9060073

blocks (comp+raw) text E00: 1,1,1,3,6,19,69,270 (all comp)
text E01: 1,1,1,2,3,6,18,66; E05: 1,1,1,2,3,5,16,60; E09: 1,1,1,2,3,5,16,60
zeros E00: 1,1,1,3,6,19,69,270; E01+: 1 block all sizes
random: 1 raw block all cells. mixed E00: 1,1,1,3,6,19(1 raw),69,270
mixed E01: 1,1,1,2,4,12,43,169; E05: 1,1,1,2,4,12,42,163
mixed E09: 1,1,1,2,4,12,42,162(1 raw)

## E. Footer census (footerwalk.txt; Part A offsets only)

E05 1M text: 5 blocks, ALL substreams HUFFMAN. sums lit=3145 tok=35159 len=17380
dst=34857 → ~90541 Huffman symbols + suffix pass. decode 209 µs.
E05 1M mixed: 12 blocks, literals ALL RAW (527504 bytes), tok/len/dst HUFFMAN.
sums tok=17840 len=8165 dst=15718 → ~41723 symbols + 527K raw literals. decode 254 µs.
E05 1M zeros: 1 block, lit REPEAT, tok REPEAT, len RAW, dst RAW(0) → flags 0x0009,
EXACT S3.13 worked-example shape. sums lit=1 tok=1 len=5 dst=0.
E00 1M text: 19 blocks, lit HUFFMAN (1048576 symbols), tok REPEAT, len RAW, dst RAW(0).
decode 510.5 µs → ~0.49 ns/symbol all-in (table builds amortized over ~55K symb/block).
E05 16M text: 60 blocks, all HUFFMAN. lit=28986 tok=555994 len=281486 dst=551502.

## F. Scaling shape

- F-a 1K→64K steep rise (fixed-overhead amortization): text E05 256→3121 (12x).
- F-b 64K→4M flat-ish: text E05 3121→5066; E00 text 2260→2124 (flat from 16K).
- F-c NO 16M cliff: main showed −26% (E05 text 5066→3722) but T3 same-session
  refutes: 1M 432 µs (2427) vs 16M 3423 µs (4901) — 16M FASTER. Noise, not shape. U1 closed.
- F-d block count irrelevant to decode rate: E00 zeros 16M = 270 blocks yet 17403 MB/s,
  fastest zeros cell (REPEAT fills, no overlap copies).
- F-e random: cache-resident small (58 GB/s @256K) → DRAM-bound large (~37 GB/s pooled).
- F-f level acts ONLY via stream content (match coverage, block count), never via
  decoder path: identical streams (random, enc=size+6 all levels) decode identically
  modulo environmental noise (T1: no level pattern across 24 interleaved runs).

## G. Hot-stage attribution (inferred via corpus deltas + census; INFERRED strength)

- G1 Huffman symbol ≈ 0.45–0.5 ns/symbol (~1.5 cycles @3.2 GHz). Source: E00 1M text
  1048576 symbols / 510.5 µs minus ~19 table builds. Table-index only; tree-walk excluded.
- G2 wide match copy (d≥len) ≈ 15–30 GB/s implied. Source: E05 1M text residual after
  Huffman (~41 µs) + table builds (~40 µs) + token loop leaves ~50–130 µs for ~1M match bytes.
- G3 overlap match copy (d<len, incl d=1) ≈ 4–5.2 GB/s bytewise-forward. Sources: zeros
  E05 16M single-token 16M copy: main 4339 µs (3867), T2 median 3216 µs (5217). No d==1
  memset fast path in Apple (memset would exceed 30 GB/s). Ratio ≈ 1 byte/cycle.
- G4 raw path = memcpy: 25–58 GB/s measured (§A3).
- G5 per-token replay overhead ≈ low ns/token: E05 text 35K tokens within 209 µs budget
  alongside G1+G2 implies ≤6 ns/token all-in.
- G6 per-block setup ≈ 1–3 µs implied (E00 1K: 2 µs total for 1K symbols + 1 table build).
- G7 E05-text-1M budget model: Huffman 41 + tables ~40 + match copy ~50 + token loop
  ~70 ≈ 200 µs vs measured 209 µs. No single stage >50% — P4 "Huffman >70%" FALSIFIED,
  corrected to balanced thirds (symbols/copy/replay).
- G8 mixed<text explained (footerwalk): mixed carries 527K RAW literals + 17.8K-token
  replay vs text's match-covered bytes via cheap wide copies. Matches make decode
  FASTER per byte (fewer symbols/byte) — also why E00 (literals-only) slowest on text.

## H. Port PERF MUSTs (decode side; evidence-backed)

- PM-D1 table-index Huffman, ≤1 ns/symbol steady-state (G1). Tree-walk forbidden.
- PM-D2 batched round-robin refill, 40 symbols / 16 suffix, all-lanes per batch (S3.5).
  Per-symbol refill forbidden (breaks G1 budget).
- PM-D3 match copy dual path: wide (memmove-class) for d≥len; bytewise-forward ONLY
  for overlap d<len (G2/G3). Single-path bytewise caps text at ~4 GB/s.
- PM-D4 d==1 MAY use memset/run fast path (beats Apple 4–5 GB/s; output-identical).
  Apple shows no such path — port floor = bytewise, ceiling open.
- PM-D5 raw-block = memcpy, zero entropy setup (G4, §A3 38 GB/s pooled).
- PM-D6 REPEAT = fill from byte region, skip bitstream (§A2 E00 zeros 17–34 GB/s).
- PM-D7 strictly sequential blocks; recent[4] + output window carried (S3.12.b/S4.2).
  No block parallelism exists to exploit.
- PM-D8 scratch reused across blocks; zero allocs in steady state; per-block setup
  ≤ ~2 µs (G6).
- PM-D9 distance-suffix separate pass after 4 symbol streams, batches of 16 (S3.11.d).
  Interleaving desynchronises lanes (correctness + perf).
- PM-D10 token loop ≤6 ns/token all-in (G5): tight literal/match fast paths, minimal
  per-token branching.
- PM-D11 64-bit LSB-first window + sentinel refill (S3.4); refill cost ≈ 0 amortized.
- PM-D12 hot path checks only: Kraft once/table, counts once/block (S4.3). No per-symbol
  validation.
- PM-D13 decoder takes NO level input (F-f): level affects encoder streams only.

## I. Predictions scorecard

- P0.1 flat-across-levels ±25%: FALSIFIED on text (E00 2.1G vs E05 5.1G @1M, systematic)
  and zeros (E00 17.4G vs E05 3.9–5.2G @16M). Cause: level changes stream content
  (match coverage, block shapes), decode cost follows content. HELD on random (T1).
- P0.2 E00 slowest on text: CONFIRMED all sizes (1M: 2054 vs 4228/5017/5078).
- P0.3 ordering random>zeros>mixed/text: PARTIAL. random fastest held. zeros≥text held
  mostly. mixed SLOWEST at E05+ large (4120 vs 5017 @1M) — inverted, explained G8.
- Absolute values: pessimistic 3–8x everywhere (text predicted 600, actual ~5000;
  random 9000 vs ~37000; zeros 3000 vs 5500–17000). Rig (M1 Max) faster than guessed.
- P2 ratios: direction held (ratio grows with level), magnitudes off (text E09 @1M:
  predicted 60x, actual 10.5x — encode also faster than guessed: 484 vs 10).
- P2 zeros <1 ratios at E01+ ≥256K (0.23–0.91x): surprise, unpredicted direction
  (F5 named E00-text; actual zeros). Encode run-detection beats bytewise overlap fill.
- P3.2 flat 256K→16M: HELD within noise after T3 correction (no cliff).
- P3.5/P4 Huffman >70%: FALSIFIED, corrected G7 (balanced thirds).
- P4 zeros-overlap>60%: CONFIRMED (~100% single-token copy). random-memcpy>85%: CONFIRMED.
- F1 (E00> E09 text): not fired. F2 (random level>20%): fired in main, ROOT-CAUSED to
  noise via T1 (identical streams, order-correlated). F3 (cliff>30%): not fired
  (26% apparent dip refuted T3). F4 (zeros<text @1M+): not fired. F5 (<1 ratio):
  FIRED on zeros (see P2).

## J. Unresolved

- U1 CLOSED: 16M dip = noise (T3: 16M faster than 1M same session).
- U2 CLOSED: random level deltas = environmental (T1: 24 interleaved runs, identical
  streams, no level pattern; first-in-round slower).
- U3 OPEN: encperf2 quantitative join pending (wall: numbers never read). Join keys §B5.
- U4 OPEN (soft): stage ns (§G) inferred via deltas, not directly isolated. Direct needs
  instrumented port or HW counters (not run: user-space timers only per brief).
- U5 CLOSED: mixed<text mechanism confirmed via footer mode census (E: 527K RAW literals).
- U6 OPEN: single Apple build validated (26A428). Second build pending (R3.41 analog).
- U7 OPEN: tail-noise source unpinned (P/E migration suspected; no pinning run done).
  Mitigation: medians + mins in CSV; pooled T1 median for random-16M.
- U8 OPEN (encode-side, noted): E09 ~90 µs fixed overhead @1K (hash-table alloc per
  S5.7.d sizing suspected). Out of decperf scope.

## K. Transcripts / files (all in tmp/decperf/)

PREDICTIONS.md (predates probes) · decperf.c · results.csv (128 rows) · run.log ·
rig.txt · build.log · confirm.c · confirm.csv · footerwalk.c · footerwalk.txt ·
confirm.log · DECPERF.md (this file). Binaries decperf/confirm/footerwalk rebuilt
from source in-repo. No commits (per brief). lldb unused (no TEXT inspection needed;
attribution via black-box deltas). No decompiler output anywhere.

