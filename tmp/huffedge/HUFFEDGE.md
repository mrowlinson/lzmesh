# HUFFEDGE — Huffman-table enforcement probing (clean-room, live host codec)

Target: a4_5000.lzmesh (single COMP, dec=5000, len=1740) + a16_5000.lzmesh (single COMP, dec=5000, len=2905). Host: macOS 27, libcompression, COMPRESSION_LZMESH 0xE05.
Own harness: probe.c (encode/decode via compression_*_buffer), walk.py, huff_walk.py, mut.py + run_*.py. All source in this dir.
Verdict encoding: Apple dec=0 → REJECT, dec=5000 → ACCEPT (content may differ; checked).

## 0. Own framing + lane-index + header walk FIRST (verified before any mutation)

60 HUFFMAN substream headers across 15 Apple files all decode with S3.3+S3.7+S3.8 model. No exceptions.

- 15 files walked exactly: terminator lands final byte, trailing=0, sum(decoded_size)=input len. [MEASURED]
  a4_5000/8000/10000/12000/15000/20000, a16_5000/10000/15000, in_text80k, in_alpha4_60k, in_alpha16_60k, in_alpha256_60k(raw), in_period16_60k, in_text5k.
- Scratch: dec_scratch=65536, enc_scratch=1388428. [MEASURED] (matches APPLE-DOC 64KB [APPLE-DOC])
- a4_5000 blk0: pos0 COMP dec5000 bo14 fo1729 tot1739. flags0x0412 lit2 tok2 len0 dist2. tc957 lc5 litc107 dc933.
  region1715 ib8 isize8 payload1707. lanes[237,215,210,212,208,207,209,209] starts[0,237,452,662,874,1082,1289,1498] lane7_len209. [MEASURED]
- a16_5000 blk0: dec5000 bo9 fo2894 flags0x0492 all-HUFF tc934 lc260 litc2138 dc913. region2885 ib9 isize9 payload2876.
  lanes[390,358,357,353,356,353,356,353] starts[0,390,748,1105,1458,1814,2167,2523] lane7_len353. [MEASURED]
- Header walk a4_5000 (lane0_base14): [MEASURED]
  lit s0=0 meta[1,0,1,0,0,0,0,0,0,0,0] max1 ok kraft1024. bitmap0x100 pop1 used8. lens[0,2,2,2,2,0,0,0] full64-71 same. main nz4 max2 ok kraft1024. 107 syms ok. lane_bp[94,29,29,27,27,27,27,27].
  bytes14-22: 41 00 00 00 00 02 00 00 88.
  tok s0=94 meta[1,0,4,3,0,4,2,0,0,0,0] max4 ok kraft1024 (512+256+128+128). bitmap0x11113116 pop10 used80. lens 0-6 (nz26 max6 ok). 957 syms ok. lane_bp[543,404,363,409,391,386,396,390].
  bytes25-33: 5e c0 81 02 00 8b 98 88 08.
  dist s0=543 meta[4,0,0,0,0,3,1,3,4,3,0] max4 ok kraft1024 (512+384+128). bitmap0x3ff pop10 used80. lens 0,5-9 (nz75 max9 ok). 933 syms ok. lane_bp[1343,1136,1078,1142,1103,1101,1114,1104].
  bytes81-90: 62 02 c0 32 0e ff 03 00 00 d7 (meta starts byte81 bit7).
- a16_5000 lit: meta[1,0,0,0,1,0,0,0,0,0,0] max1 ok. bitmap0x3 pop2 used16. lens 16x4. main nz16 max4 ok. Single distinct value 4 + dummy 0 → S3.8.d degenerate case confirmed. [MEASURED]
- Scan 60 headers: meta_max 1-5 (never 6-7), meta[10] always 0. main_max 2,4,5,6,7,8,9 (never 10). All kraft1024. [MEASURED]
- RAW-only blocks still carry tiny bitstream (text80k region6 ib1 isize4 payload2 lanes[1,1,0,0,0,0,0]; period16/text5k region5 payload1). S3.2.c (HUFFMAN→non-empty) holds; converse not claimed. [MEASURED]

## 1. Kraft enforcement — over / under / empty → all REJECT

### 1a. Meta over (1536) → REJECT x3 [MEASURED]
- lit meta[1] 0->1: s0=0 bits3-5. off14 0x41->0x49 (bit3 set). kraft1024->1536. Apple 0. File mut_mover_lit*. Bytes: (14,65,73).
- tok meta[1] 0->1: s0=94 bits97-99. off26 0xc0->0xc2 (bit1 set). kraft1536. Apple 0. (26,192,194).
- dist meta[1] 0->1: s0=543 bits546-548. off82 0x02->0x06 (bit2 set). kraft1536. Apple 0. (82,2,6).

### 1b. Meta under (512 / 768) → REJECT x6 [MEASURED]
- lit 1->0 idx0: off14 0x41->0x40 (bit0 clear). kraft512. Apple 0. (14,65,64).
- lit 1->2 idx0: off14 0x41->0x42 (bit0 clear bit1 set). kraft768. Apple 0. (14,65,66).
- tok 1->0 idx0: off25 0x5e->0x1e (bit6 clear). kraft512. Apple 0. (25,94,30).
- tok 1->2 idx0: off25 0x5e->0x9e (bit6 clear bit7 set). kraft768. Apple 0. (25,94,158).
- dist 1->0 idx6: off84 0x32->0x30 (bit1 clear). kraft512. Apple 0. (84,50,48).
- dist 1->2 idx6: off84 0x32->0x34 (bit1 clear bit2 set). kraft768. Apple 0. (84,50,52).

### 1c. Meta empty (all-zero, 33b=0) → REJECT x3 (+4 a16 bitmap0 only; meta0 same mechanism) [MEASURED]
- lit meta0: off14 0x41->0x00 (bits0+6 clear, 2b). Apple 0. Diffs [(14,65,0)].
- tok meta0: off25 0x5e->0x1e, off26 0xc0->0x00, off27 0x81->0x00, off28 0x02->0x00. Apple 0.
- dist meta0: off82 0x02->0x00, off83 0xc0->0x00, off84 0x32->0x00, off85 0x0e->0x00. Apple 0.
- Our model: maxlen0 empty. Apple 0.

### 1d. Main over → REJECT x3 [MEASURED]
- lit 0->2 (1b): lane0 start65. off22 0x88->0x8a (bit1 set). lens[0,2,2,2,2,0,0,0]->[2,2,2,2,2,0,0,0] 4x2->5x2 kraft1024->1280. Our main fail. Apple 0.
- tok flip i0 lane0 start159 len1 val0: off33 0x08->0x88 (bit7 set). kraft1296 ham8 (cascade: 1b changes code len, shifts lane0 subsequent). Apple 0.
- dist flip i0 lane0 start608 len4 val0: off90 0xd7->0xd6 (bit0 clear). kraft1042 ham8. Apple 0.

### 1e. Main under → REJECT x3 [MEASURED]
- lit 2->0 (1b): lane1 start0. off251 0x4f->0x4e (bit0 clear). 4x2->3x2 kraft768. Apple 0.
- tok flip i2 lane2 start29 len2 val6: off469 0xa7->0x87 (bit5 clear). kraft1008 (1024-16) ham6. Apple 0. Closest under tested (off by 16 = one len6).
- dist flip i6 lane6 start396 len4 val8: off1352 0xf2->0xe2 (bit4 clear). kraft1020 (1024-4) ham2 (minimal cascade). Apple 0. Closest under overall (off by 4 = one len8).

### 1f. Main empty → REJECT x2 (isolated + via bitmap) [MEASURED]
- lit all-zero (4b, bitmap non-zero 0x100): lanes1-4 first bits clear. off251 0x4f->0x4e, off466 0x13->0x12, off676 0x21->0x20, off888 0x95->0x94. lens 8x0 kraft0 empty. Our main fail empty. Apple 0. Proves empty-main reject independent of S3.8.a.
- lit bitmap0 pop1->0 (1b): off19 0x02->0x00 (bit1 clear). used8->0 main empty (no lengths). Apple 0. Dual cause (empty + S3.8.a); previous line isolates empty.

Verdict 1: S3.7.c Kraft equality enforced for both meta and main, both directions, plus empty. 17/17 reject. [MEASURED]

## 2. Length limit 11+ / max10 boundary

- 11+ unrepresentable on wire. Chain: meta alphabet 11 values 0-10 (11x3b) → decoded lengths ∈0-10 → main max ≤10 by construction. Meta lengths 3b → meta max ≤7. No wire value 11 exists at either level. Header walk with 3b+meta-coded succeeds on 60/60. [INFERRED+chain: S3.8 header walk verified MEASURED → alphabet size 11 MEASURED → 11+ has no codeword]
- max10 never observed: 60 headers main_max ≤9, meta[10] always 0 (length 10 never transmitted because meta symbol 10 never has non-zero length). meta_max ≤5 (never 6-7). [MEASURED]
- Single-field kraft-preserving mutations introducing max≥6: 0/3 substreams have any (88 candidates each, 0 preserve). [MEASURED] Two-field preserving search not run (cascade makes dual meta+main preservation unlikely; see OPEN).
- max10 boundary: OPEN (no Apple example; crafting requires meta[10]≠0 preserving meta kraft + lens including 10 preserving main kraft — 2-level mutation, not attempted).
- 11..15 reject: OPEN/unrepresentable (no wire encoding; cannot test what cannot be written).
- Meta 6-7: representable (3b) but never observed (encoder limit 5 per S3.8.b consistent). Whether decoder accepts 6-7 (limit 7) vs enforces 5: OPEN (requires 2-field meta-preserving + main-preserving; single-field preserving count 0).

Verdict 2: Limit 10/7 consistent with all observations, but boundary accept (10) and over-limit reject (11+) not directly measured — no wire path to 11+. OPEN with data. [MEASURED for ≤9 accept (all 60 Apple tables with max≤9 decode); INFERRED+chain for 11+ unrepresentable; OPEN for =10]

## 3. Meta rules

### 3a. group_bitmap=0 → REJECT x7 [MEASURED]
- a4_5000 lit: off19 0x02->0x00 (1b, pop1->0 used8->0). Apple 0.
- a4_5000 tok: off30 0x8b->0x00, off31 0x98->0x00, off32 0x88->0x00, off33 0x08->0x00 (32b zero, pop10->0). Apple 0.
- a4_5000 dist: off86 0xff->0x00, off87 0x03->0x00 (pop10->0). Apple 0.
- a16_5000 lit/tok/len/dist bitmap0: all Apple 0 (4/4). (Offsets per-file; same 32b zeroing at s0+33.)
- Our model: bitmap0 fail. Apple 0. Supports S3.8.a MUST non-zero.

### 3b. meta lengths >7 → unrepresentable [INFERRED+chain]
- 3b field max 7 by width. 60/60 headers decode with 3b. No wider field exists (33b+32b=65b lane0 header verified by successful decode + lane_bp continuity). >7 has no encoding. [MEASURED walk → INFERRED field width]
- 6-7: see §2 OPEN.

### 3c. used != 8×popcount → REJECT x6 (popcount ±1) [MEASURED]
- used is computed, not transmitted; test by flipping 1 bitmap bit (pop ±1, used ±8), keeping wire lens bits fixed. Decoder reading 8 more/fewer symbols desyncs + breaks main kraft in all cases; Apple rejects all, matching our 8×popcount model.
- lit clear g8 pop1->0 used8->0: off19 0x02->0x00. Our bitmap0. Apple 0. (Same bytes as §3a lit; dual-listed.)
- lit set g0 pop1->2 used8->16: off18 0x00->0x02 (bit1 set). Our main 2048 over (16 lens: 8 true +8 from main-sym region). Apple 0.
- tok clear g1 pop10->9 used80->72: off30 0x8b->0x8a (bit0 clear). Our main 1008 under. Apple 0.
- tok set g0 pop10->11 used80->88: off29 0x00->0x80 (bit7 set). Our main 1680 over. Apple 0.
- dist clear g0 pop10->9 used80->72: off86 0xff->0xfe (bit0 clear). Our main 1016 under. Apple 0.
- dist set g10 pop10->11 used80->88: off87 0x03->0x07 (bit2 set). Our main 1058 over. Apple 0.
- Positive: valid decode with used=8×popcount succeeds 60/60 (if used were popcount or fixed, walk would fail). [MEASURED]
Verdict 3c: used=8×popcount supported by valid decode + all popcount flips reject with predicted kraft-invalid. [MEASURED]

Verdict 3: bitmap0 reject PROVEN (7/7). used=8×popcount SUPPORTED (60 valid +6 flips). >7 unrepresentable (field width). [MEASURED + INFERRED+chain]

## 4. Canonical-ness — swap preserving kraft → ACCEPT (rebuilds)

- Wire carries lengths only; no codes transmitted. Non-canonical code assignment has no wire encoding. Same-length swap of lengths is no-op (identical values). [INFERRED+chain: S3.8 lengths-only verified by 60/60 header walks]
- Different-length swap preserving kraft (same multiset, different assignment) → ACCEPT with corrupt content, proving canonical rebuild (not fixed table, not order enforcement). [MEASURED]
  - lit swap pos0↔1 (sym64 len0 ↔ sym65 len2): off22 0x88->0x8a + off251 0x4f->0x4e (2b). lens[0,2,2,2,2,0,0,0]->[2,0,2,2,2,0,0,0] still 4x2 kraft1024. Our ok. Apple 5000 ACCEPT. first_diff=5. dec[:16]=BDCCC@BDD@DD@@CB vs orig BDCCCABDDADDAACB (@=0x40 vs A=0x41, symbols 64/65 swapped as predicted).
  - lit swap pos1↔5 (sym65 len2 ↔ sym69 len0): off251 0x4f->0x4e + off1096 0x66->0x67 (bit0 set). lens->[0,0,2,2,2,2,0,0] kraft1024. Apple 5000 ACCEPT. first_diff=0.
- Kraft-preserving 1b flips in distances (valid header, different table) → REJECT, but ambiguous (downstream grammar, not header): [MEASURED with caveat]
  - off1352 0xf2->0xb2 (bit6 clear) ham5 kraft1024 valid per our header model. Apple 0. Likely C13/C14/C19 downstream (distance symbols changed → invalid distances), not header reject. Same for off302 0x2f->0x2e ham7 kraft1024 Apple 0.
  - Literals swaps above isolate header (literals have no grammar beyond counts) → clean ACCEPT proves rebuild. Distances/tokens preserving flips cannot isolate (grammar-sensitive).
- Tokens: 0 kraft-preserving 1b flips in 80 lens (all break kraft). [MEASURED]

Verdict 4: Decoder rebuilds canonically from lengths; accepts any kraft-valid lengths (literals swaps 2/2 accept). Non-canonical-but-kraft-valid codes unrepresentable (lengths-only). Same-length code swap N/A (no wire change). [MEASURED for rebuild; INFERRED+chain for unrepresentable]

## Unresolved / OPEN

1. maxlen=10 boundary accept: no Apple table with max10 in 60 headers; meta[10] always 0. Requires 2-level preserving mutation (meta[10]≠0 + len10). OPEN.
2. Length 11..15 reject: no wire encoding (meta symbols 0-10, 3b meta ≤7). Cannot be written without breaking meta alphabet itself. OPEN/unrepresentable.
3. Meta 6-7 accept vs enforce-5: representable (3b) but never observed (max5). Single-field preserving count 0; 2-field preserving + main-preserving not attempted. OPEN.
4. Meta >7: unrepresentable (3b width). No test possible. CLOSED as unrepresentable (not as reject).
5. Distances/tokens kraft-preserving header-valid but Apple-reject cases: attributed to downstream grammar (C13-C21), not header, but full replay not implemented to prove. Literals swaps already prove rebuild; others remain caveated. OPEN (needs S3.9-S4.3 replay to confirm downstream cause).
6. Second Apple build cross-validation (R3.41): all measurements single build (host macOS 27). Not done. OPEN.

## Provenance tags used

- Framing, lane-index, header walks, all mutation accept/reject, byte diffs, counts, kraft sums: [MEASURED] (live host codec via own harness + own Python model; 15 files, 60 headers, 30+ mutations).
- 64KB scratch context: [APPLE-DOC] (documented figure; measured 65536 matches).
- 11+/non-canonical/>7 unrepresentable: [INFERRED+chain] (chain: 60/60 header walks with 11×3b + 32b + meta-coded lengths succeed → alphabet sizes fixed → values outside have no codeword).
- No [SYMBOL] (no binary analysis in this probe; black-box only).
