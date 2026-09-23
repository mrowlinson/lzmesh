# ENCPERF2 PREDICTIONS — committed BEFORE probes run
- date: 2026-09-16T18:38Z (UTC)
- side: SPEC (clean-room, encperf2)
- inputs: KICKOFF-CLEANROOM.md; 03-clean-room-re.md (full); 02-format-spec.md S1-S5 (lines 1-1001); 10 §10.2 (lines 133-298); nothing else
- units: MB/s = MiB/s = 2^20 input bytes / wall sec, median of N reps, user-space clock_gettime only
- host guess: Apple Silicon macOS 27, release libcompression, single thread
- status: PREDICTIONS ONLY — no probe has run at commit time. Verification in ENCPERF2.md.

## P0. Method / falsifiability
- 96 cells = 4 levels x 8 sizes x 3 alphabets. Each cell: predicted encode MB/s + predicted decode MB/s + E/D ratio.
- falsify rule: |measured - predicted| / predicted > 2x on >1/3 cells = model wrong, rewrite.
- fixed-overhead rule: 1KB cell dominated by call + table init, not per-byte work. Predict 3-8x lower MB/s at 1KB vs 256KB same level/alphabet.
- steady-state band: 256KB-4MB flat within ±15% per level/alphabet absent hash-step or block-split cliff.
- transcript rule: every claim gets (predicted, measured, N, IQR) in ENCPERF2.md. No bare booleans.

## P1. Alphabets (synthetic, deterministic)
- Z: zeros. `memset(0)`. Tests REPEAT path, rep0 hits, run expansion. Most compressible.
- T: text-like. 64-symbol alphabet, word/space structure, period ~60-120B + noise. Tests lazy chooser, Huffman, real matches. Seed-fixed PRNG.
- R: random uniform 256. `arc4random`-seeded PRNG, fixed seed. Tests hash-miss path, raw fallback. Incompressible.
- sizes: 1K=1024, 4K=4096, 16K=16384, 64K=65536, 256K=262144, 1M=1048576, 4M=4194304, 16M=16777216.

## P2. Encode throughput predictions (MB/s) — 96 cells
### P2a. Z/zeros
| level | 1K | 4K | 16K | 64K | 256K | 1M | 4M | 16M |
| E00 | 120 | 300 | 500 | 650 | 700 | 750 | 750 | 700 |
| E01 | 100 | 250 | 400 | 500 | 550 | 580 | 580 | 550 |
| E05 | 80 | 180 | 280 | 350 | 380 | 400 | 390 | 360 |
| E09 | 70 | 150 | 220 | 280 | 300 | 310 | 300 | 270 |
### P2b. T/text-like
| level | 1K | 4K | 16K | 64K | 256K | 1M | 4M | 16M |
| E00 | 80 | 180 | 280 | 350 | 380 | 400 | 400 | 380 |
| E01 | 60 | 140 | 200 | 250 | 270 | 280 | 280 | 260 |
| E05 | 15 | 30 | 45 | 55 | 60 | 62 | 60 | 55 |
| E09 | 8 | 15 | 22 | 28 | 30 | 31 | 30 | 27 |
### P2c. R/random
| level | 1K | 4K | 16K | 64K | 256K | 1M | 4M | 16M |
| E00 | 150 | 400 | 700 | 900 | 1000 | 1100 | 1100 | 1050 |
| E01 | 90 | 200 | 300 | 380 | 420 | 440 | 440 | 420 |
| E05 | 50 | 110 | 170 | 220 | 240 | 250 | 250 | 235 |
| E09 | 40 | 90 | 130 | 170 | 185 | 190 | 190 | 175 |

## P3. Decode throughput predictions (MB/s) — level-independent baseline, stream-dependent
- decoder single path (no selector). Decode speed depends on content/stream, not encode level directly. E/D ratio uses this row per alphabet/size.
### P3a. decode MB/s
| alpha | 1K | 4K | 16K | 64K | 256K | 1M | 4M | 16M |
| Z | 200 | 600 | 1200 | 1800 | 2200 | 2500 | 2500 | 2400 |
| T | 100 | 250 | 400 | 500 | 550 | 580 | 580 | 560 |
| R | 180 | 500 | 800 | 1000 | 1100 | 1200 | 1200 | 1150 |
- rationale: Z = 1-token run expansion, near memset speed. R = raw-block memcpy. T = Huffman+LZ replay, slowest.

## P4. Encode-vs-decode ratio predictions (E/D = P2/P3) — 96 cells
### P4a. Z E/D
| level | 1K | 4K | 16K | 64K | 256K | 1M | 4M | 16M |
| E00 | 0.60 | 0.50 | 0.42 | 0.36 | 0.32 | 0.30 | 0.30 | 0.29 |
| E01 | 0.50 | 0.42 | 0.33 | 0.28 | 0.25 | 0.23 | 0.23 | 0.23 |
| E05 | 0.40 | 0.30 | 0.23 | 0.19 | 0.17 | 0.16 | 0.16 | 0.15 |
| E09 | 0.35 | 0.25 | 0.18 | 0.16 | 0.14 | 0.12 | 0.12 | 0.11 |
### P4b. T E/D
| level | 1K | 4K | 16K | 64K | 256K | 1M | 4M | 16M |
| E00 | 0.80 | 0.72 | 0.70 | 0.70 | 0.69 | 0.69 | 0.69 | 0.68 |
| E01 | 0.60 | 0.56 | 0.50 | 0.50 | 0.49 | 0.48 | 0.48 | 0.46 |
| E05 | 0.15 | 0.12 | 0.11 | 0.11 | 0.11 | 0.11 | 0.10 | 0.10 |
| E09 | 0.08 | 0.06 | 0.055 | 0.056 | 0.055 | 0.053 | 0.052 | 0.048 |
### P4c. R E/D
| level | 1K | 4K | 16K | 64K | 256K | 1M | 4M | 16M |
| E00 | 0.83 | 0.80 | 0.88 | 0.90 | 0.91 | 0.92 | 0.92 | 0.91 |
| E01 | 0.50 | 0.40 | 0.38 | 0.38 | 0.38 | 0.37 | 0.37 | 0.37 |
| E05 | 0.28 | 0.22 | 0.21 | 0.22 | 0.22 | 0.21 | 0.21 | 0.20 |
| E09 | 0.22 | 0.18 | 0.16 | 0.17 | 0.17 | 0.16 | 0.16 | 0.15 |
- headline predictions: E00/R ≈ 0.9 (encode ~ decode, both memcpy-ish). E09/T ≈ 0.05 (encode 20x slower than decode). E00/T ≈ 0.7. E05/T ≈ 0.11.

## P5. Scaling shape predictions
- P5.1 linear beyond overhead: time(n) = C0 + n/Rinf. C0 ≈ 2-8us (E00), 3-10us (E01), 5-20us (E05), 8-30us (E09). Rinf = 256K-1M MB/s cell. Falsify: fit C0+Rinf per level/alphabet, report R^2. Predict R^2 > 0.98 for n >= 16KB.
- P5.2 no fixed-block steps: no cliff at 64K/128K/256K/1M. If cliff >20% at exact power-of-two, model wrong, report as block rule.
- P5.3 block-split micro-cliffs (budget doubling): cumulative raw boundaries ≈ 9.5K, 31.5K, 80K, 133K, 186K, ... (from 9503/22028/48503/53K progression). Predict ≤10% dip in MB/s crossing each boundary on T at E05/E09 (new block = new Huffman tables + parse restart). Z/R smaller (≤5%). Test: dense sweep 8K-12K, 28K-36K, 70K-90K step 1K, look for step, not slope.
- P5.4 hash-table steps (E09 strongest): hash_bits = floor(log2(size+1))+5, clamp 18 (E01/E05), 21 (E09). Predict E09 drops 5-12% at each 2^k-1 crossing up to 64K (table 2x, cache footprint 2x): crossings at 1K,2K,4K,8K,16K,32K,64K. E05 drops only up to 8K then flat (clamped 2^18). E00 flat (no table). E01 small drops up to 8K. Falsify: log-linear plot slope change at those points.
- P5.5 large-n droop: 16M 5-15% slower MB/s than 4M same cell (TLB, LLC misses, wider working set, output-buffer window). Largest droop: E09/T (biggest table + most matches). Smallest: E00/R (streaming memcpy).
- P5.6 latency floor: 1KB encode p50 latency predicted: E00/Z 8us, E00/T 12us, E00/R 7us; E01/T 17us; E05/T 66us; E09/T 125us. Derived from MB/s cells (1024B / rate). Report measured p50/p99 + IQR.
- P5.7 decode scaling: decode MB/s rises steeply 1K→64K (table-build amortized), flat 256K-4M, ≤5% droop at 16M. No hash steps (decoder has no hash table).

## P6. Hot-path attribution predictions (encoder stage share, % of encode time)
- stages: F=find (hash insert+lookup, rep checks), L=lazy chooser (+1/+2 probes, cost math, backward ext), H=Huffman (table build, lane write, mode select + speculative rollback), E=emit/copy (byte region, block loop, fallback memcpys).
- P6.1 E00: no find, no lazy. H 55-70% (T) / 10-20% (Z/R, REPEAT/RAW skip), E 30-80%, F 0%, L 0%. Evidence: E00/T vs E00/R delta = H cost. Predict E00/R 2.7x faster than E00/T at 1M (1100 vs 400) → H ≈ 64% of E00/T.
- P6.2 E01: F 40-55% (single hash/probe per pos), H 25-35% (T) / 5-15% (Z/R), E 15-25%, L 0%. Evidence: E01-E00 delta at same alphabet/size = F cost. Predict E01/T 30% slower than E00/T at 1M (280 vs 400) → F ≈ 30% marginal. Z faster (rep0 early-hit skips hash).
- P6.3 E05: L 40-55% (T only), F 25-35%, H 15-25% (T), E 5-10%. Z/R skip lazy via take-as-is (no-match or rep path) → predict E05/T 4-5x slower than E05/R at 1M (62 vs 250) → L+F(match) ≈ 75% of E05/T. Backward-ext + len>39 early-outs cap L on easy data.
- P6.4 E09: L 50-65% (T), F 25-35% (bigger table, +1 full search), H 10-20%, E 5%. Predict E09/T 2x slower than E05/T at 1M (31 vs 62) → +1 full search ≈ 50% of E09/T. Z/R gap smaller (lazy skipped): E09/R only 1.3x slower than E05/R (190 vs 250).
- P6.5 Huffman sub-split (T, E00): table build 30%, lane bit-write 40%, mode-select speculative write+rollback 20%, header/group-bitmap 10%. Evidence: count<=10 RAW rule + rollback path; small blocks avoid H.
- P6.6 finder sub-split (T, E05): hash compute+insert 30%, chain/probe compare 40%, rep-slot checks 15%, 9-byte min-match gate + 8-byte word filter 15%. Evidence: minmatch9 step, MshFilterMatch symbol (name only, no source).
- P6.7 lazy sub-split (T, E05): +1 rep0 probe 25%, +1 hashed probe 30%, +2 rep0 probe 10%, cost arithmetic 15%, backward-ext 10%, len>39 / rep / no-match early-outs save 40-60% of lazy calls (negative cost).
- P6.8 scaling of shares with n: F share rises with n on E09 (table spills L1/L2 past 64K-256K). H share falls with n (header amortized). E share flat. L share flat past 64K (per-position work constant).

## P7. Port PERF MUSTs (predicted — confirm/deny with measurements)
- PM-01 MUST hash 8-byte words, MUST gate min-match at 9 for fresh distances (rep allowed shorter). Skip-ahead on miss MUST advance ≥1 without re-hash of skipped bytes. Predicted cost of 4-byte hash instead: +30-60% F time on T.
- PM-02 MUST check rep0 (2-byte) BEFORE any hash lookup at E01+. Predicted saving: 20-40% F time on Z/T with runs; near-zero on R.
- PM-03 MUST early-out lazy on (no-match) and (rep match): take-as-is, zero +1/+2 work. Predicted saving: 70-80% of L time on Z/R; 10-20% on T.
- PM-04 MUST early-out lazy on len>39: take immediately. Predicted saving: 15-25% L time on highly redundant T/Z.
- PM-05 MUST attempt backward-ext (up to 7B) before cost math, take immediately on success. Predicted cost if skipped: -2-5% ratio, +5-10% L time (more +1/+2 probes).
- PM-06 MUST size hash table as floor(log2(n+1))+5 bits, clamp 18 (fast) / 21 (max). Oversize (fixed 2^21 always): predict -10-25% throughput at n ≤ 64K (cache). Undersize (fixed 2^16): predict -3-8% ratio at n ≥ 1M.
- PM-07 MUST emit lanes round-robin i%8, batch refills (40 sym / 16 dist-suffix), MUST zero pad bits. Per-symbol refill instead: predict -15-30% H time. Wrong lane assignment: not conformant (not just slow).
- PM-08 MUST mode-select per substream: empty→RAW, single-value→REPEAT, count≤10→RAW, speculative Huffman w/ rollback if bits ≥ 8*count. Skipping REPEAT: predict -20-40% H time on Z, +5-15% size. Skipping count≤10 rule: predict +2-5% size on small blocks, -5% time.
- PM-09 MUST cut blocks by encoded-budget (16K start, 2x, cap 62448) + token/len caps 16K + scratch-mirror reject. Fixed 64K raw blocks instead: predict ±10% time, -1-3% ratio, FAIL byte-identity always.
- PM-10 MUST restore recent[4] on raw fallback + MUST carry recent[4] across blocks + MUST init {1,1,1,1}. Not perf: correctness. Perf note: recent array MUST stay in registers/stack, never heap per token.
- PM-11 MUST copy matches byte-forward (overlap-safe). MUST special-case dist==1 runs via memset/repeat (not per-byte loop) in port for speed: predict 3-8x decode speedup on Z. Encoder: MUST NOT memcmp past known match end + MUST cap compare at remaining input.
- PM-12 MUST keep hot loop branch-light: rep checks as 2-byte loads + early-continue; hash insert+lookup fused per position; lazy cost math integer-only (no div in hot path except distance bit-length via clz). Predict div-per-position costs -20-40% F+L time.
- PM-13 MUST allocate encode scratch once (≈1388428B per Apple) and reuse across blocks; MUST NOT malloc per block. Predict per-block malloc: -5-15% throughput + p99 tail 2-5x.
- PM-14 MUST pick E00 for speed tier (no find): predict E00/T ≥ 6x faster than E05/T (400 vs 62 at 1M). Port MUST expose level→parse mapping identical (0/1/5/9) or byte-identity fails.
- PM-15 MUST treat R/incompressible fast path: compressed-attempt then raw fallback + whole-input raw if output>input. MUST NOT Huffman-encode R data that fails test 4 (rollback). Predict skipping fallback: +size, -10% time (wrong tradeoff).

## P8. Explicit falsifiers (kill shots)
- K1: if E00/T ≥ E01/T by <10% at 1M, F-cost model wrong (predicted 30% gap: 400 vs 280).
- K2: if E05/R ≈ E05/T (within 30%), lazy-skip model wrong (predicted 4x: 250 vs 62).
- K3: if E09/T ≈ E05/T (within 20%), +1-search model wrong (predicted 2x: 31 vs 62).
- K4: if 1KB MB/s ≥ 50% of 256KB same cell, fixed-overhead model wrong.
- K5: if cliff >20% at exactly 64K/256K/1M, no-fixed-block model wrong.
- K6: if E00/R < E00/T, raw-fallback model wrong (predicted R 2.7x faster).
- K7: if decode Z ≤ decode T, run-expansion model wrong (predicted Z 4x faster: 2500 vs 580 at 1M).
- K8: if E09 hash-step sweep shows zero drops at 2^k-1 crossings, table-size model wrong.

## P9. Probe plan (what runs AFTER this commit)
- harness: own C, dlopen(/usr/lib/libcompression.dylib), dlsym encode/decode/scratch, clock_gettime(CLOCK_MONOTONIC), pin no threads, single-threaded.
- reps: n<64K: 200 reps; 64K-1M: 50 reps; 4M: 15 reps; 16M: 5 reps. Median + IQR + min. Warmup 3 iters discarded. Verify decode round-trip each cell once.
- order: sizes ascending, alphabets Z,T,R, levels E00,E01,E05,E09. Interleave one A/B repeat to detect thermal drift.
- extra sweeps: block-split dense (8-12K,28-36K,70-90K step 1K, T/E05); hash-step dense (powers around 1K..64K, T/E09); latency p50/p99 at 1K/4K.
- outputs: raw CSV + per-cell stats + ENCPERF2.md + this file untouched.
