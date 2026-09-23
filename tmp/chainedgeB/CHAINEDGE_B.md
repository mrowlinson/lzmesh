# CHAINEDGE_B — gap-close probe (mid C13 + HUFFMAN chains + budget boundaries)
Style: terse fragments. Depth max. Black-box Apple decoder only.
Workdir: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/chainedgeB/
Harness: decode.c (dlopen $TARGET_DYLIB or linked) + craft_raw.py + run_*.py
Host: macOS 27.0 26A428 arm64, linked libcompression (dyld cache), algo 0xE05
Spec basis: docs/02 S1-S5 lines 1-1001 ONLY. No other LZMESH reads. No commits.

## Harness
- decode.c: CLI ./decode <in> <out> <cap> [--dylib P] [--algo H]. dlopen+ dlsym compression_decode_buffer if TARGET_DYLIB/--dylib else linked. Writes ret bytes. Prints ret/cap/inlen/algo/dylib. Exit 0 always.
- craft_raw.py: RAW/REPEAT blocks, empty bitstream, dist 1..8 only (suffix0, no lanes). Token/len/dist per S3.9-S3.11. C2-C12 prechecks. naive_replay H-after (C13 after current lit_run).
- Smoke: ff->ret0; 00..41 ff->ret1; AB->ret2; run27 (S3.13 27B)->ret16777216 sha e6c907c2d418fa03. All match spec.

## A — mid-chain C13 (8 cells) STATUS: CLOSED 8/8 PASS
Q: C13 token after large lit_run mid-chain — ACCEPT? bytes?
A: ACCEPT iff d <= after-lit written. Check AFTER current literals, not before. Exact boundary ACCEPT. 5B escape OK.

| cell | expect | verdict | ret | bytes | sha16 | naive | dec | note |
|---|---|---|---|---|---|---|---|---|
| A1 | ACCEPT | PASS-ACCEPT | 107 | 107 | 1b2b69fbec485ef3 | ok same | 107 | lit100 d8 before3 invalid after103 valid mid |
| A2 | REJECT | PASS-REJECT | 0 | 0 | e3b0c44298fc1c14 | C13 | 25 | lit0 d8 before3 after3 invalid control |
| A3 | ACCEPT | PASS-ACCEPT | 30 | 30 | 37b9403cf88cc263 | ok same | 30 | lit5 d8 after8 exact |
| A4 | REJECT | PASS-REJECT | 0 | 0 | e3b0c44298fc1c14 | C13 | 27 | lit2 d8 after5 still invalid |
| A5 | ACCEPT | PASS-ACCEPT | 307 | 307 | 2d167ef3dfc6d67b | ok same | 307 | lit300 5B escape d8 after valid |
| A6 | ACCEPT | PASS-ACCEPT | 107 | 107 | 1b2b69fbec485ef3 | ok same | 107 | lit100 d5 before invalid after valid |
| A7 | ACCEPT | PASS-ACCEPT | 25 | 25 | 6724431fc312ba42 | ok same | 25 | lit0 d3 before3 valid control |
| A8 | ACCEPT | PASS-ACCEPT | 114 | 114 | 33555a41335654a2 | ok same | 114 | prefix10 lit100 d8 before+after valid |

Evidence raw: log_A.txt + results_A.json + a_*.bin/out.
- A1 stream: 3tok, lit101 REPEAT 41, len1 (61), dist1 (07), footer15, dec107. Apple ret107 sha full 1b2b69fbec485ef3... matches naive all-41.
- A2 stream dec25, Apple ret0 (C13). Naive C13 d8>5? Actually d8 written3. REJECT.
- A3 dec30 ret30 sha37b9403c... exact d==written ACCEPT.
- A4 dec27 ret0. d8>5 REJECT.
- A5 dec307 ret307 sha2d167ef3... 5B len ff 2b010000? Actually extra297=0x129 -> ff 29010000. ACCEPT.
- A6,A7,A8 similar PASS.

Checkpoint1: 8 cells done. Logs flushed.

## B — HUFFMAN-mode chains (12 cells) STATUS: CLOSED 12/12 PASS-MATCH
Q: 12 back-to-back-match HUFFMAN blocks vs naive — matches?
A: Yes. All ACCEPT, Apple bytes == naive. Rep/new/mix, g0/g1/g4/g0+g4/g4+g7, len escapes, 41tok batch40+1 all OK.
Huff impl: 2-sym 1-bit canonical, meta 1,1, groups from distinct, header lane0 33+32b, lengths+tokens round-robin i%8, flush zero-pad, index_bits=floorlog2max+1, index max(4,(7*ib+12)/8). Naive parses index, builds tables Kraft1024, decodes. Round-trip 12/12.

| cell | verdict | ret | bytes | sha16 | naive16 | huff | dec | note |
|---|---|---|---|---|---|---|---|---|
| B1 | PASS-MATCH | 55 | 55 | 8963cc0afd622cc7 | same | T | 55 | rep02/03 m4/5 g0 |
| B2 | PASS-MATCH | 37 | 37 | 7d24c321bfb2a5b6 | same | T | 37 | rep00/02 m2/4 g0 |
| B3 | PASS-MATCH | 79 | 79 | 1581baebc5f9dcfd | same | T | 79 | rep04/05 m6/7 g0 |
| B4 | PASS-MATCH | 109 | 109 | 6a30ef4094128b6f | same | T | 109 | rep06 m8 +07esc m10 len6B |
| B5 | PASS-MATCH | 55 | 55 | 8963cc0afd622cc7 | same | T | 55 | rep1 0A/0B m4/5 g1 |
| B6 | PASS-MATCH | 55 | 55 | 8963cc0afd622cc7 | same | T | 55 | new22/23 m4/5 dist12x1 g4 |
| B7 | PASS-MATCH | 79 | 79 | 1581baebc5f9dcfd | same | T | 79 | new24/25 m6/7 dist1-8 |
| B8 | PASS-MATCH | 103 | 103 | 3c4f48a886b2de7e | same | T | 103 | new26/27 m8/9 dist1 then8 |
| B9 | PASS-MATCH | 49 | 49 | ff85f0693c8e6bbe | same | T | 49 | mix02+22 m4 g0+g4 dist6 |
| B10 | PASS-MATCH | 55 | 55 | 8963cc0afd622cc7 | same | T | 55 | mix00 m2 +25 m7 dist6 |
| B11 | PASS-MATCH | 253 | 253 | a30cab87c5e92571 | same | T | 253 | new20 m2 +3Fesc m40 len6B dist12 |
| B12 | PASS-MATCH | 185 | 185 | 368c4b26f6197934 | same | T | 185 | 41tok rep02/03 batch40+1 |

Evidence: log_B.txt + results_B.json + b_*.bin/out. All bs 21B (payload16 index5, lanes [9,1,1,1,1,1,1,1]) except B12 same (72b lane0 still 9B). Footer 31-49, dec>footer OK.

Checkpoint2: 20 cells done (8+12). Logs flushed.

## C — budget boundaries 16K/32K/62K cross-boundary (8 cells) STATUS: CLOSED 8/8 PASS
Q: streams at 16K/32K/62K with cross-boundary matches — ACCEPT?
A: Yes. All ACCEPT incl 62449 over-cap. Budget encoder-only, not decoder-enforced. C13 uses total written (raw+comp). Cross via small d8 (source in prev block) works.
Craft: b1 single-token large match (rep0 d1, 5B len escape), b2 2tok lit0 (t0 new d8 m8 cross, t1 rep0 m92). C8 raw5 + b2 d8>5 total REJECT control.

| cell | expect | verdict | ret | bytes | sha16 | naive16 | total | note |
|---|---|---|---|---|---|---|---|---|
| C1 | ACCEPT | PASS-ACCEPT | 16484 | 16484 | 5aa56804a3cd84e1 | same | 16484 | b1 16K exact + cross |
| C2 | ACCEPT | PASS-ACCEPT | 16483 | 16483 | 73030ae353340090 | same | 16483 | b1 16K-1 + cross |
| C3 | ACCEPT | PASS-ACCEPT | 16485 | 16485 | 1012586f48051f23 | same | 16485 | b1 16K+1 + cross |
| C4 | ACCEPT | PASS-ACCEPT | 32868 | 32868 | e400938b8f8a43b0 | same | 32868 | b1 32K exact + cross |
| C5 | ACCEPT | PASS-ACCEPT | 62548 | 62548 | 397c969bc4a00f85 | same | 62548 | b1 62448 cap + cross |
| C6 | ACCEPT | PASS-ACCEPT | 62547 | 62547 | 9c0ac655562d15a3 | same | 62547 | b1 62447 + cross |
| C7 | ACCEPT | PASS-ACCEPT | 62549 | 62549 | 066df619862eb2c1 | same | 62549 | b1 62449 over-cap + cross |
| C8 | REJECT | PASS-REJECT | 0 | 0 | e3b0c44298fc1c14 | C13 | 105 | raw5 + d8>5 REJECT |

Evidence: log_C.txt + results_C.json + c_*.bin/out. b1 footer16 (1tok 5B len), b2 footer13 (lit0 tok2 len1 dist1). All all-41 outputs (sha matches naive).

Checkpoint3: 28 cells done (8+12+8). Logs flushed.

## Totals
- 28/28 PASS. A 8/8, B 12/12, C 8/8.
- Files: decode.c, decode, craft_raw.py, huff_craft.py, run_a.py, run_b.py, run_c.py, smoke_*.py, log_*.txt, results_*.json, a/b/c_*.bin/out, CHAINEDGE_B.md (this).
- Build: xcrun clang -g -O0 -o decode decode.c -lcompression
- No commits. Wall intact: reads ONLY KICKOFF, 03 full, 02 1-1001, 10 133-298, own files. No search/grep LZMESH docs.

## Unresolved (this slice: none; out-of-scope notes)
- Dist>8 suffix-bit lanes not probed (A/C used 1..8 suffix0 only). Large-distance C13 exact (e.g., d103 after103) untested — needs bitstream suffix writer.
- HUFFMAN >2 symbols / multi-substream HUFFMAN / HUFFMAN literals+lengths+distances together untested — B used tokens-only 2-sym 1-bit.
- 3+ block chains beyond C8? C used 2-block (C8 raw+comp). 3-compressed chain implied OK (sequential, recent persist) but not explicitly cell-probed.
- Reserved flags[15:12] / mode3-7 / MAX_SIZE / C6-C12 negative paths out-of-slice (other probes).
- Second Apple build cross-check pending (host only 26A428; no sim/ramdisk dlopen run — harness supports --dylib/TARGET_DYLIB, unused).
