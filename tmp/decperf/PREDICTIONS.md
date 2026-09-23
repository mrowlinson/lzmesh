# DECPERF predictions deck — committed BEFORE probes run

Committed: 2026-09-17T04:38Z (file mtime predates all probe logs in this dir).
Status: predictions only. No measurements consulted. No encperf2 numbers read (wall).
Units: MB/s = 1e6 decoded-output bytes per second. Medians predicted.
Rig: unknown until probe time; predictions assume Apple-silicon macOS 27 host, M-series.

## P0. Method predictions

- P0.1 decode throughput flat across levels within corpus+size (±25%), grammar identical (S5.7.b).
- P0.2 E00 decodes SLOWEST per MB on text (all-literals → most Huffman symbols per output byte).
- P0.3 random fastest (raw blocks → memcpy), zeros second (REPEAT, overlap copy), mixed mid, text slowest.
- P0.4 fixed per-call overhead ~5–20 µs dominates ≤4KB cells.
- P0.5 linear scaling ≥256KB; no sharp cliffs; mild steps at block-count increments only.

## P1. Predicted decode medians (MB/s) — 128 cells

Levels: E00 E01 E05 E09. Sizes bytes. Rows = size, cols = level.

### text (English-ish, Huffman-heavy)

| size  | E00 | E01 | E05 | E09 |
|-------|-----|-----|-----|-----|
| 1K    | 40  | 50  | 60  | 60  |
| 4K    | 100 | 130 | 150 | 150 |
| 16K   | 200 | 260 | 300 | 310 |
| 64K   | 300 | 400 | 450 | 470 |
| 256K  | 380 | 480 | 550 | 570 |
| 1M    | 420 | 530 | 600 | 620 |
| 4M    | 450 | 570 | 650 | 670 |
| 16M   | 450 | 570 | 650 | 670 |

### zeros (REPEAT mode, overlap copy)

| size  | E00  | E01  | E05  | E09  |
|-------|------|------|------|------|
| 1K    | 100  | 120  | 150  | 150  |
| 4K    | 300  | 350  | 400  | 400  |
| 16K   | 600  | 700  | 800  | 800  |
| 64K   | 1100 | 1300 | 1500 | 1500 |
| 256K  | 1800 | 2200 | 2500 | 2500 |
| 1M    | 2200 | 2700 | 3000 | 3000 |
| 4M    | 2500 | 3200 | 3500 | 3500 |
| 16M   | 2500 | 3200 | 3500 | 3500 |

### random (raw blocks, memcpy)

| size  | E00   | E01   | E05   | E09   |
|-------|-------|-------|-------|-------|
| 1K    | 200   | 200   | 200   | 200   |
| 4K    | 600   | 600   | 600   | 600   |
| 16K   | 1500  | 1500  | 1500  | 1500  |
| 64K   | 3000  | 3000  | 3000  | 3000  |
| 256K  | 6000  | 6000  | 6000  | 6000  |
| 1M    | 9000  | 9000  | 9000  | 9000  |
| 4M    | 12000 | 12000 | 12000 | 12000 |
| 16M   | 12000 | 12000 | 12000 | 12000 |

### mixed (4KB text / 4KB random interleave)

| size  | E00  | E01  | E05  | E09  |
|-------|------|------|------|------|
| 1K    | 80   | 90   | 100  | 100  |
| 4K    | 200  | 230  | 250  | 250  |
| 16K   | 400  | 460  | 500  | 510  |
| 64K   | 650  | 750  | 800  | 820  |
| 256K  | 900  | 1000 | 1100 | 1120 |
| 1M    | 1100 | 1200 | 1300 | 1320 |
| 4M    | 1300 | 1400 | 1500 | 1520 |
| 16M   | 1300 | 1400 | 1500 | 1520 |

## P2. Predicted decode:encode ratios (same-rig, same-run)

Encode medians guessed (MB/s input) for ratio denominators:

- text 1M: E00 400, E01 150, E05 40, E09 10.
- zeros 1M: E00 800, E01 600, E05 500, E09 300.
- random 1M: E00 2000, E01 1500, E05 800, E09 200 (hash-table build cost at E09).
- mixed 1M: E00 600, E01 250, E05 70, E09 20.

Predicted ratios (decode ÷ encode) at 1M:

| corpus | E00  | E01  | E05  | E09   |
|--------|------|------|------|-------|
| text   | 1.1x | 3.5x | 15x  | 60x   |
| zeros  | 2.8x | 4.5x | 6x   | 10x   |
| random | 4.5x | 6x   | 11x  | 45x   |
| mixed  | 1.8x | 4.8x | 19x  | 66x   |

- P2.1 ratio grows with level (encode parse cost, decode flat).
- P2.2 ratio largest on text/mixed at E09 (slowest encode, Huffman decode).
- P2.3 encperf2 join: NOT read (wall). Comparability note only: same rig recorded in rig.txt;
  future join keyed on (level, size, corpus, OS build). If encperf2 rig differs, ratios not portable.

## P3. Predicted scaling shape

- P3.1 1K→64K: steep rise (fixed overhead amortization). 5–10x across range.
- P3.2 256K→16M: flat (±10%). Linear bytes, constant per-byte cost.
- P3.3 no cliffs >30% at any block-count step. Block budget doubles 16K→32K→62K cap;
  raw/block ~9.5K, 22K, 48K, ~53K steady → block counts smooth.
- P3.4 zeros 16M: single/few blocks (RUN-27 analog) → no per-block penalty visible.
- P3.5 HUFFMAN-vs-RAW lane cost: Huffman symbol decode dominates text cells (>70% of time);
  RAW lane cost ~ memcpy; REPEAT ~ memset + token replay.
- P3.6 E00 text shows worst per-byte cost (most symbols/byte); E09 best (fewest symbols/byte).

## P4. Predicted hot-stage attribution (per corpus, large sizes)

| corpus | dominant stage | predicted share | reasoning |
|--------|----------------|-----------------|-----------|
| text   | Huffman symbol decode (8-lane round-robin + table index) | >70% | symbol/byte ~1; bit ops + batch refill |
| text   | match copy | <15% | memmove-cheap, distances vary |
| text   | literal copy | <10% | contiguous copies |
| zeros  | overlap match copy (distance-1 forward bytewise) | >60% | 16M from 1 token |
| zeros  | token/Huffman-table setup | <10% | REPEAT, empty bitstream |
| random | memcpy of raw payloads | >85% | raw blocks, no entropy stage |
| mixed  | Huffman on text runs | ~60% | half bytes via text path |

- P4.1 corpus deltas isolate stages: random − zeros ≈ entropy+token cost; text − mixed ≈ Huffman share.
- P4.2 table-build cost visible only ≤16K (header bits ~100s B vs payload).
- P4.3 lane-refill batching (40/16) keeps refill <5% at all sizes.

## P5. Predicted port PERF MUSTs (decode side)

- PM-P1 batch round-robin lane reads (40 symbols / 16 suffix), all-lanes refill per batch.
- PM-P2 64-bit window + sentinel refill; never per-symbol refill.
- PM-P3 table-index Huffman decode (mask low max_len bits), never tree-walk.
- PM-P4 overlap-safe forward match copy; distance-1 fast path (memset/run).
- PM-P5 block loop sequential; recent[4] + output window carried across blocks.
- PM-P6 scratch reused across blocks; zero table-build allocs in steady state.
- PM-P7 LSB-first bit ops; LUT-indexed lane index decode.
- PM-P8 raw-block fast path = memmove, no entropy setup.
- PM-P9 REPEAT fast path = fill, skip bitstream.
- PM-P10 distance-suffix pass separate, after all four symbol streams (lane-state order).

## P6. Falsification lines

- F1 E00 text faster than E09 text per MB → P0.2/P3.6 wrong (fewer symbols ≠ faster).
- F2 random shows level dependence >20% → raw-fallback assumption wrong.
- F3 cliff >30% anywhere 256K→16M → P3.2 wrong, investigate block/scratch boundary.
- F4 zeros slower than text at 1M+ → overlap-copy cost model wrong.
- F5 decode:encode <1 at E00 text → encode-faster-than-decode surprise, report.
