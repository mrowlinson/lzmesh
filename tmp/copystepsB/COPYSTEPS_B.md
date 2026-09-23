# COPYSTEPS_B — distance sweep + window-end + periodic fingerprint

Style: terse fragments. Numbers first.
Scope: narrowed probe ONLY. No other claims.
Wall: local tmp/copystepsB/ ONLY. No commits. Sibling heads: consistencyB/CONSISTENCY_B.md L1-20 ONLY. Mechanics local.

## Build/host
- host macOS 27.0 26A428 arm64 Darwin 27.0.0 T6000
- clang 21.0.0 xcode target arm64-apple-darwin27.0.0
- harness mesh_b_probe.c sha256 aebe57d4528b6bb2c0297b7650d3e71f7c6d8c76302c1edbb19b90b402daf703
- binary mesh_b_probe sha256 313b38bc29cc496709421be502c6863b77954769c7002871816dc540d15cbdd0
- build: xcrun clang -g -O0 -o mesh_b_probe mesh_b_probe.c -lcompression
- decoder: system compression_decode_buffer ALG 0xE05 NULL scratch OUT_CAP 4194304
- craft craft_b.py cd51cb7d9706b48aedbf7fd3a5e2ec6d1671f039d90acd66c21190ec6de25702
- runner run_b.py 1a6ea7e8467de61723b064b2b54d6458ead79ae9956f385a998049593646e646
- construction: raw(N) + compressed(1tok new_dist L32) + FF. lit0 tok1 len0 dist1. flags 0.
- tok L32=0x3E. empty bitstream d1-8 foot11. 1B lane0+4B index d9+ foot16. C6 11/16<32. C7 21<22 / 26<27.
- ground truth: byte-by-byte forward memmove (S4.4.a). distinct raw 0..N-1. periodic raw (i%p)+0x41.
- cells 131. ckpt every 16. 9 ckpts. 0 flush lost.

## (a) distance sweep d=1..40 L=32 N=64 — ACCEPT? exact vs memmove?
- total 40/40 ACCEPT dec=96 exact=True. differing d cells: NONE.
- raw 0..63. expected total 96.

| d | sym | sb | suf | dec | exact |
|---|-----|----|-----|-----|-------|
| 1 | 0x00 | 0 | 0 | 96 | T |
| 2 | 0x01 | 0 | 0 | 96 | T |
| 3 | 0x02 | 0 | 0 | 96 | T |
| 4 | 0x03 | 0 | 0 | 96 | T |
| 5 | 0x04 | 0 | 0 | 96 | T |
| 6 | 0x05 | 0 | 0 | 96 | T |
| 7 | 0x06 | 0 | 0 | 96 | T |
| 8 | 0x07 | 0 | 0 | 96 | T |
| 9 | 0x08 | 1 | 0 | 96 | T |
| 10 | 0x09 | 1 | 0 | 96 | T |
| 11 | 0x0a | 1 | 0 | 96 | T |
| 12 | 0x0b | 1 | 0 | 96 | T |
| 13 | 0x0c | 1 | 0 | 96 | T |
| 14 | 0x0d | 1 | 0 | 96 | T |
| 15 | 0x0e | 1 | 0 | 96 | T |
| 16 | 0x0f | 1 | 0 | 96 | T |
| 17 | 0x08 | 1 | 1 | 96 | T |
| 18 | 0x09 | 1 | 1 | 96 | T |
| 19 | 0x0a | 1 | 1 | 96 | T |
| 20 | 0x0b | 1 | 1 | 96 | T |
| 21 | 0x0c | 1 | 1 | 96 | T |
| 22 | 0x0d | 1 | 1 | 96 | T |
| 23 | 0x0e | 1 | 1 | 96 | T |
| 24 | 0x0f | 1 | 1 | 96 | T |
| 25 | 0x10 | 2 | 0 | 96 | T |
| 26 | 0x11 | 2 | 0 | 96 | T |
| 27 | 0x12 | 2 | 0 | 96 | T |
| 28 | 0x13 | 2 | 0 | 96 | T |
| 29 | 0x14 | 2 | 0 | 96 | T |
| 30 | 0x15 | 2 | 0 | 96 | T |
| 31 | 0x16 | 2 | 0 | 96 | T |
| 32 | 0x17 | 2 | 0 | 96 | T |
| 33 | 0x10 | 2 | 1 | 96 | T |
| 34 | 0x11 | 2 | 1 | 96 | T |
| 35 | 0x12 | 2 | 1 | 96 | T |
| 36 | 0x13 | 2 | 1 | 96 | T |
| 37 | 0x14 | 2 | 1 | 96 | T |
| 38 | 0x15 | 2 | 1 | 96 | T |
| 39 | 0x16 | 2 | 1 | 96 | T |
| 40 | 0x17 | 2 | 1 | 96 | T |

- overlapping d1-31 all byte-exact. non-overlap d32-40 byte-exact. no step artifact.
- evidence: MATRIX_B.tsv idx0-39. RAWLOG_B.txt [0]-[39].

## (b) near-window-end — distance reaching within 8B of start — ACCEPT?
- rule observed: ACCEPT iff d<=N. REJECT dec=0 iff d=N+1. exact True all ACCEPT.
- B1 N=64 L=32 total96. src=64-d.

| d | src | dec | exact |
|---|-----|-----|-------|
| 57 | 7 | 96 | T |
| 58 | 6 | 96 | T |
| 59 | 5 | 96 | T |
| 60 | 4 | 96 | T |
| 61 | 3 | 96 | T |
| 62 | 2 | 96 | T |
| 63 | 1 | 96 | T |
| 64 | 0 | 96 | T |
| 65 | -1 | 0 | - |

- B1 sym/sb/suf: 57 0x18/3/0, 58 0x19/3/0, 59 0x1a/3/0, 60 0x1b/3/0, 61 0x1c/3/0, 62 0x1d/3/0, 63 0x1e/3/0, 64 0x1f/3/0, 65 0x18/3/1(reject).
- B2 N=16 L=32 total48. src=16-d.

| d | src | dec | exact |
|---|-----|-----|-------|
| 9 | 7 | 48 | T |
| 10 | 6 | 48 | T |
| 11 | 5 | 48 | T |
| 12 | 4 | 48 | T |
| 13 | 3 | 48 | T |
| 14 | 2 | 48 | T |
| 15 | 1 | 48 | T |
| 16 | 0 | 48 | T |
| 17 | -1 | 0 | - |

- B3 N=8 L=32 total40. src=8-d.

| d | src | dec | exact |
|---|-----|-----|-------|
| 1 | 7 | 40 | T |
| 2 | 6 | 40 | T |
| 3 | 5 | 40 | T |
| 4 | 4 | 40 | T |
| 5 | 3 | 40 | T |
| 6 | 2 | 40 | T |
| 7 | 1 | 40 | T |
| 8 | 0 | 40 | T |
| 9 | -1 | 0 | - |

- src0 ACCEPT all 3 N. src-1 REJECT all 3 N. no off-by-one.
- evidence: MATRIX_B.tsv idx40-66. RAWLOG_B.txt [40]-[66].

## (c) micro-step fingerprint p=1..8 L=32 d=1..8 — Apple==memmove?
- total 64/64 ACCEPT dec=96 exact=True. mismatching (p,L,d): NONE.
- N=64 periodic (i%p)+0x41. L fixed 32 (C6 forces L>16, see unresolved).

| p\d | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| 1 | T96 | T96 | T96 | T96 | T96 | T96 | T96 | T96 |
| 2 | T96 | T96 | T96 | T96 | T96 | T96 | T96 | T96 |
| 3 | T96 | T96 | T96 | T96 | T96 | T96 | T96 | T96 |
| 4 | T96 | T96 | T96 | T96 | T96 | T96 | T96 | T96 |
| 5 | T96 | T96 | T96 | T96 | T96 | T96 | T96 | T96 |
| 6 | T96 | T96 | T96 | T96 | T96 | T96 | T96 | T96 |
| 7 | T96 | T96 | T96 | T96 | T96 | T96 | T96 | T96 |
| 8 | T96 | T96 | T96 | T96 | T96 | T96 | T96 | T96 |

- T96 = ACCEPT dec=96 bytes exact True.
- all d sb=0 (sym 0x00-0x07). overlapping all (d<L). no period/step interaction.
- evidence: MATRIX_B.tsv idx67-130. RAWLOG_B.txt [67]-[130].

## Verdict
- copy semantics = byte-by-byte forward. 128/128 ACCEPT-exact (40+24+64). 3/3 correct REJECT.
- differing d (a): none.
- window-end: src>=0 ACCEPT, src<0 REJECT. sharp C13 boundary.
- mismatching triples (c): none.
- suffix bitstream minimal 1B lane0 works d9-65. Apple parses it.

## Unresolved
- L sweep NOT done. L fixed 32 (C6 foot11/16<L). L 2..16, L>32, L escape path (len_short 31 + length_bytes) untested.
- sb>3 untested. d max tested 65. large d / window 16M NOT probed here.
- rep path new_dist=0 untested. all cells new_dist=1. recent[4] / rep_index 0-3 NOT covered.
- HUFFMAN-mode substreams NOT used. all RAW. bit lanes only for suffix. header/index edge NOT probed.
- lit_run>0 NOT tested. all lit0. first-byte rule path (global off0 compressed) NOT tested here (all N>0 raw-first).
- second Apple build NOT tested. single-build host 26A428 ONLY. TARGET_DYLIB dlopen code present, NOT exercised.
- OUT_CAP fixed 4194304. undersized-dest truncation NOT probed.
- encoder direction NOT probed. decoder ONLY.

## Files (all local)
- mesh_b_probe.c / mesh_b_probe — CLI harness
- craft_b.py — stream builder
- run_b.py — grid runner
- MATRIX_B.tsv sha256 16711d979e533b5d7b4360c27c441c3e6c14f71de950a877358492cfcc4a4885
- RAWLOG_B.txt sha256 ea8d0c0604b869611386d9709caf3f0a80f5fd93710d39f2d86142dc009477e5
- CHECKPOINT_B.txt — 9 ckpts
- smoke_raw1/d1/d9.bin+out — pre-grid smoke
- _cell_in/out.bin — last cell residue
