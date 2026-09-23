# Stage 5 Pal-vs-Msh differential — 26.5 Pal vs 27.0 Msh

Workdir: /Users/mrowlinson/Projects/LZMESH/tmp/re/stage5diff/
Date: 2026-09-16. Host: macOS 27.0.
Targets (per ../stage0/TARGETS.md, re-measured here):
- 265: /Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios265-sim.dylib [MEASURED]
  sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e, 961088 B [MEASURED]
- 270: /Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios270-sim.dylib [MEASURED]
  sha256 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3, 6377472 B [MEASURED]
Tags: MEASURED / SYMBOL / INFERRED+chain / APPLE-DOC. INFERRED = UNPROVEN (Part A).

## 1. Symbol-set diff — rename map

Counts [SYMBOL + MEASURED]:
- 265: Pal broad 7 + Pal tables 4 = 11. Msh/Msh_ 0. Palette noise 0.
- 270: Msh broad 7 + Msh tables 4 = 11. Pal/pal_ 0.
- Positive control _compression_decode_buffer: 1 / 1 [MEASURED].
- Substring (case-sensitive): 265 Pal 7, pal_ 4, Msh 0, msh_ 0. 270 Msh 7, msh_ 4, Pal 0, pal_ 0 [SYMBOL].
- mesh (case-insens): 0 / 0 (forbidden as evidence per R3.4, control passes) [MEASURED].

Verdict: RENAMED_1TO1=yes, 11->11, zero remnants either direction, zero stragglers [SYMBOL].

Rename map (t=code, s=data) [SYMBOL]:
- t _pal_decode_buffer @0x1ac50 -> t _msh_decode_buffer @0x25d29ffac
- t _pal_encode_buffer @0x1bb68 -> t _msh_encode_buffer @0x25d2a0edc
- t _pal_decode_scratch_size @0x1ac48 -> t _msh_decode_scratch_size @0x25d29ffa4
- t _pal_encode_scratch_size @0x1bb30 -> t _msh_encode_scratch_size @0x25d2a0ea8
- t _PalDecoderFetchStream @0x1ba50 -> t _MshDecoderFetchStream @0x25d2a0dc8
- t _PalEncoderAppendStream @0x1e2cc -> t _MshEncoderAppendStream @0x25d2a36e8
- t _PalEncoderFlush @0x1da44 -> t _MshEncoderFlush @0x25d2a2dc0
- s __ZL14PalCopyFirst16Phj.rep_distance @0x7b46c 16 -> s _ZL14MshCopyFirst16Phj.rep_distance @0x25d30033c 16
- s __ZL14PalCopyFirst16Phj.rep_distance4 @0x7b47c 16 -> s _ZL14MshCopyFirst16Phj.rep_distance4 @0x25d30034c 16
- s __ZL14PalCopyFirst16Phj.rep_distance8 @0x7b48c 52upper -> s _ZL14MshCopyFirst16Phj.rep_distance8 @0x25d30035c 72upper
- s __ZL14PalFilterMatchjj.maxDistance @0x7b4c0 72upper -> s _ZL14MshFilterMatchjj.maxDistance @0x25d3003a4 28upper

Exceptions / notes:
- __ZL vs _ZL (double vs single leading _): extraction artifact, TARGETS LIMIT 2, not real rename [SYMBOL + INFERRED: ipsw synthesis strips one _].
- No other Pal/Msh-owned tables. Total 11 exact mirror [SYMBOL].
- Outside family (for context, not Pal/Msh): t +19 = 19 new Rav + 1 Brotli rename. BrotliAllocate (265x1) -> BrotliAllocateTyped (270x1) suspected 1-to-1, UNPROVEN [INFERRED: count 1->1, name similarity, needs size/behavior check].

## 2. Table-bytes diff

Fileoffs: 265 __TEXT fileoff==vm. 270 __const vm 0x25d300310 off 398096, fo=vm-0x25d300310+398096 [MEASURED: otool -l].

### rep_distance 16 — SAME [MEASURED]
- 265 @0x7b46c fo 0x7b46c. 270 @0x25d30033c fo 0x6133c.
- hex: 00 11 12 12 14 14 12 15 18 12 14 16 18 1a 1c 1e
- u8: [0,17,18,18,20,20,18,21,24,18,20,22,24,26,28,30]
- hits: 265x1 @0x7b46c. 270x2 @0x6133c (Msh) + @0x80180 (Rav, see sibling) [MEASURED].
- verdict: byte-identical across rename [MEASURED].

### rep_distance4 16 — SAME [MEASURED]
- 265 @0x7b47c. 270 @0x25d30034c.
- hex: 00 05 06 06 08 05 06 07 08 09 0a 0b 0c 0d 0e 0f
- u8: [0,5,6,6,8,5,6,7,8,9,10,11,12,13,14,15]
- hits: 1 / 1, unique each [MEASURED].
- verdict: identical [MEASURED].

### rep_distance8 16 core SAME, tails DIFFER — SPLIT [MEASURED]
- 265 @0x7b48c upper 52. 270 @0x25d30035c upper 72.
- core 16 hex: 00 09 0a 09 0c 0a 0c 0e 10 09 0a 0b 0c 0d 0e 0f [MEASURED]
- core u8: [0,9,10,9,12,10,12,14,16,9,10,11,12,13,14,15]. Hits 1 / 1 [MEASURED].
- 265 tail36 (+16, 36B): 01 00 00 00 x9 (9x u32=1) [MEASURED]. hex: 01000000*9.
- 270 tail56 (+16, 56B): 00 00 00 00 00 00 00 00 01 00 00 00 02 00 00 00 03 00 00 00 + 01 00 00 00 x9 [MEASURED].
  u32: [0,0,1,2,3,1,1,1,1,1,1,1,1,1].
- first diff at +16: 265=01 270=00 [MEASURED].
- full 56B tail: 270x1 @0x6136c only, 265x0 [MEASURED].
- extra20 [0,0,1,2,3] (first 20 of 270 tail): 265x1 @0xb82fc (in _base_length +112, spans _base_length tail 4B + _base_dist head 16B) [SYMBOL+MEASURED]. 270x2 @0x6136c (Msh gap, duplicate) + @0xbea1c (in _base_length +112, same context as 265: before 80..e0.., after 04..20..) [SYMBOL+MEASURED].
- nine-1s (36B): 74 hits each, generic, not diagnostic [MEASURED].
- true size INFERRED 16 [INFERRED+chain: 0x10 spacing for first two, u8 small-ints vs u32 tail width change, R3.21 upper-bound rule]. UNPROVEN until §6/§7 confirms element width.
- verdict: core 16 SAME, tails DIFFER (270 inserts 20B duplicate, source = _base_length/_base_dist boundary) [MEASURED]. Tables_changed includes rep_distance8-tail (upper-bound), tables_same includes rep_distance8-core.

### maxDistance 28 core SAME, upper-bound differs — SAME-CORE [MEASURED]
- 265 @0x7b4c0 upper 72. 270 @0x25d3003a4 upper 28.
- core 28 hex: 00 00 00 00 00 00 00 00 00 00 00 00 00 10 00 00 00 00 01 00 00 00 10 00 00 00 00 80
- core u32le[7]: [0,0,0,4096,65536,1048576,2147483648] = [0,0,0,0x1000,0x10000,0x100000,0x80000000] [MEASURED].
- hits: 1 / 1 (@0x7b4c0 / @0x613a4), identical 28B [MEASURED].
- 265 tail44 (+28, 44B): 00 00 00 00 + 3a 92 cb 7f 48 bf 9d 3f 00 00 00 00 00 40 9f c0 66 66 66 66 66 66 e6 3f 66 66 66 66 66 66 d6 3f 19 04 56 0e 2d b2 9d 3f [MEASURED].
- tail44 in 270: 1 hit @0x81bb4, owned by _kCmdLut +6452 (last 44B of _kCmdLut, size 6496) [SYMBOL+MEASURED]. In 265 owned by maxDistance +28 (within 72 upper) [SYMBOL].
- 270 max upper 28 exact, next _kBrotliInsBase @+28 starts [0,1,2,3,4,5,6,8,10,14,18...] [MEASURED].
- true size INFERRED 28 (7xu32, powers-of-two + sentinel, width change to doubles after) [INFERRED+chain: u32 magnitudes 0x1000/0x10000/0x100000 vs float-like tail, R3.21]. UNPROVEN until §6.5 window cross-check (≥16MiB vs maxDistance).
- verdict: core 28 SAME [MEASURED]. Upper-bound diff (72 vs 28) = layout artifact (Msh moved to front, next-sym closer), not table change [INFERRED+chain: layout §2, next-sym _kBrotliInsBase vs _kLSymbolVBits].

### Sibling: Rav rep_distance 16 — SAME as Msh rep [SYMBOL+MEASURED]
- 270 only: _ZL18RavCopyMatchUnsafePhS_j.rep_distance @0x25d31f180 16, fo 0x80180 [SYMBOL].
- bytes: 00 11 12 12 14 14 12 15 18 12 14 16 18 1a 1c 1e, identical to Msh rep16 [MEASURED].
- 265: 0 Rav symbols, rep16 hits 1 total (no second copy) [MEASURED+SYMBOL].
- verdict: shared table, identical across Msh/Rav in 27.0, absent in 26.5 [MEASURED]. Corroborates 03 §5 shared-design note, KICKOFF repeat-distance-shared note.

### No other Msh siblings [SYMBOL]
- Msh/msh_ total 11 = 7 entry + 4 tables. No 5th table [SYMBOL].

## 3. Section-size + nm-class comparison

size -m [MEASURED]:
- __text: 371132 -> 396484 (+25352)
- __const (__TEXT): 485569 -> 486961 (+1392)
- __cstring: 311 -> 311 (0)
- __unwind_info: 1640 -> 1712 (+72)
- __eh_frame: 1096 -> 1096 (0)
- __stubs: 348 -> 360 (+12)
- Segment __TEXT: 868352 -> 888832 (+20480). Sum sections: 860096 -> 886924 (+26828).
- __DATA_CONST __got: 248 -> 0 (-248, extraction LIMIT 3, not real) [MEASURED+INFERRED].
- __DATA_CONST __const: 4616 -> 4616 (0)
- __DATA_CONST total: 4864 -> 4616 (-248). Segment: 16384 -> 8192 (-8192).
- __DATA __data: 128 -> 1152 (+1024, owned by _rav_cost_lut 1024) [SYMBOL].
- __DATA __common (zerofill): 4608 -> 4608 (0)
- __DATA total: 4736 -> 5760 (+1024). Segment: 16384 -> 8192 (-8192).
- __LINKEDIT: 65536 -> 5472256 (+5406720, extraction bloat) [MEASURED]. File: 961088 -> 6377472.
- otool -l: __TEXT vm 0x0 vs 0x25d29f000 (cache-slid) [MEASURED]. NO __AUTH_CONST both (correct non-PAC arm64) [MEASURED]. PAC insn 0 / 0 (Gate 6 re-measured? 0 per TARGETS, not re-run here — see unresolved).

nm -a [MEASURED+SYMBOL]:
- t: 431 -> 450 (+19). = +19 Rav, +1 BrotliAllocateTyped -1 BrotliAllocate (net +19). T-identical 54.
- s: 101 -> 113 (+12). = +12 Rav (6 norms, 12 syms, see §4). 0 deletions.
- T: 54 -> 54 (0). Names identical (diff empty) [SYMBOL].
- d: 4 -> 5 (+1). +_rav_cost_lut 1024B [SYMBOL].
- U: 31 -> 32 (+1). +_memcmp only [SYMBOL].
- total: 621 -> 654 (+33). Check: 431+101+54+4+31=621, 450+113+54+5+32=654 [MEASURED].

t new norms (20) vs old (1) [SYMBOL]:
- only270 (20): RavDecodeBlock, RavEncodeBlock, RavGetOptimal, RavInitOptimal, RavMatchFinderCreateTree/Destroy/Search/SearchTree, RavRefreshCostCache/MatchLengthCache/RecentLengthCache, RavSelectParser, ZL16RavCreateParsing..., ZL22RavMatchFinderSkipTree..., rav_decode_buffer/encode_buffer/decode_scratch_size/encode_scratch_size/stream_identify_algorithm (19 Rav) + BrotliAllocateTyped (1).
- only265 (1): BrotliAllocate.
- Net +19 matches t delta [MEASURED].

## 4. __const delta attribution (+1392)

Section +1392 = head +36 + attributed +1356 [MEASURED].
- Head gap (anonymous, before first named): 8 -> 44 (+36) [MEASURED].
  265 @0x5b160: 01 02 04 08 10 20 40 80 (8B powers-of-two).
  270 @fo398096: 01 02 04 08 10 20 40 80 + 01 00 00 00 x9 (44B = 8 + 36 nine-1s).
  Owner: none (padding/anonymous). INFERRED padding, UNPROVEN [INFERRED+chain: no symbol, power-of-two bitmask shape + generic 0x01 fill].

- Attributed +1356 = Rav new +1478 + common -122 [MEASURED+SYMBOL].
  Rav new 1478 (12 s, 6 norms, all in __const) [SYMBOL]:
  - ZL14RavUpdateStatehh.lut x3: 238+238+242=718
  - ZL19RavGetLitLamContexth.lut x3: 234+14+14=262
  - ZL20RavModelInitCommandsP8RavModel.mat_state_count x2: 20+174=194
  - ZL18RavCopyMatchUnsafePhS_j.repeat_perm x1: 256
  - ZL20RavModelInitCommandsP8RavModel.lit_state_count x2: 16+16=32
  - ZL18RavCopyMatchUnsafePhS_j.rep_distance x1: 16
  Sum 1478. 0 deletions (all 265 __const norms present in 270) [SYMBOL].
  265 __const data 89, 270 101 (+12). Unique norms 88->94 (+6 Rav norms). FSE duplicate (x2) both builds [SYMBOL].

  Common __const -122 (9 norms change, 81 same-size-same-bytes) [MEASURED]:
  - FSE_mask_lsb64.mtable#0 (first of 2): 784->840 (+56). Bytes DIFF at +705 (265=03 270=00). #1 (592) SAME [MEASURED].
  - kBrotliContextLookupTable: 2060->2084 (+24). DIFF at +2049 (265=36 270=00) [MEASURED].
  - rep_distance8: 52->72 (+20). DIFF at +16. True 16 SAME, tail differs (see §2) [MEASURED].
  - lut_rle: 68->76 (+8). SAME prefix 68 [MEASURED].
  - kCmdLut: 6492->6496 (+4). DIFF at +6456 (265=01 270=3a, tail44). Last 44B in 270 = 265 max-tail44 (moved) [MEASURED].
  - ChooseContextMap.kStaticContextMapSimpleUTF8: 388->380 (-8). DIFF at +340 (265=00 270=40) [MEASURED].
  - kDistanceCacheOffset: 260->244 (-16). DIFF at +132. 265 inserts 16B [0,1,2,3] (4xu32) before powers-of-two, 270 lacks it. Rest SAME [MEASURED].
  - maxDistance: 72->28 (-44). SAME prefix 28. Upper-bound artifact, true SAME (see §2) [MEASURED].
  - kBrotliDictionaryData: 122950->122784 (-166). SAME prefix 122784. Extra166 in 265 @0x79a38 unique (0 hits in 270, even 64B halves) [MEASURED]. Deleted/no-counterpart in 270 (Rav inserted after dict in 270, kCodeLength after dict in 265) [SYMBOL].

  Check: +56+24+20+8+4=112. -8-16-44-166=-234. 112-234=-122. -122+1478=1356. 1356+36=1392 [MEASURED].

- Other segments (not __const, for completeness):
  - __DATA __data +1024 = _rav_cost_lut 1024 (d, @0x268961920, 0x400) [SYMBOL].
  - __DATA_CONST __got 248->0 = extraction LIMIT 3 (binds resolved), not real delta [INFERRED+chain: TARGETS LIMIT 3].
  - Pointer tables in __DATA_CONST/__DATA (opc_tbl x2, static_*_desc x3, z_errmsg, kBrotliDictionary/Transforms, block_descriptor_tmp): same sizes, bytes differ at pointer words (slid addrs 0x.. vs 0x25d../0x264../0x268..) [MEASURED]. Expected rebase, not content change [INFERRED+chain: diff offsets align to 8B pointers, values = image addrs].

## 5. Unresolved / OPEN (Stage 5 exit: per-clause both-build statement needs Stage 2+4)

- True element widths/counts: rep 16B = 16xu8? max 28B = 7xu32? INFERRED, UNPROVEN. Needs §6 sweeps (bucket, Kraft) + §7 scratch (R3.28) [OPEN].
- maxDistance vs window: which of [0,0,0,0x1000,0x10000,0x100000,0x80000000] bounds ≥16MiB (KICKOFF black-box 16,777,216)? 0x100000=1048576 ≠16MiB. 0x80000000 sentinel? Needs §6.5 cross-check [OPEN].
- rep8 tail56: 0,0,1,2,3 + nine-1s. Separate anonymous tables or padding? Why duplicate _base_length boundary? Needs §6 width-1/2/4 sweep (R3.27) [OPEN].
- 265 max tail44 doubles: which table? Moved to _kCmdLut tail in 270, or two independent tables with same bytes (1 hit each)? Coincidence unlikely (44B). Layout move INFERRED, UNPROVEN [OPEN].
- kBrotliDictionaryData extra166: dict shrink or anonymous deletion? 0 hits in 270. Needs dict hash/len check (§6, Brotli house-style) [OPEN].
- FSE#0 +56, kBrotliContext +24, kDistance -16, Choose -8, kCmdLut +4, lut_rle +8: true vs padding? First-diffs near ends except kDistance (+132 mid). Needs §6 signature runs (R3.25-3.27) [OPEN].
- Head +36 nine-1s: padding vs table? Generic fill (74 hits) [OPEN].
- BrotliAllocate->BrotliAllocateTyped: rename vs new? Needs size/behavior (Stage 3 dispatch/cursor, R3.35) [OPEN].
- __text +25352: Rav code? Needs t-size attribution (nm -an t gaps, 11% anonymous per 03 §2.3 caveat) [OPEN].
- PAC 0 / __AUTH absent re-measured? TARGETS Gate 6 PAC 0 relied upon, not re-run here. Re-run otool -tv PAC grep before Stage 6 [OPEN].
- Arm64e cross-check (R3.11/R3.41): this diff is sim-vs-sim (26.5 arm64 vs 27.0 arm64). Second build must be arm64e ramdisk/device, not second sim. Target 2 still open per TARGETS [OPEN].
- R3.6: 26.5 = structure/names only, never bitstream truth. All SAME verdicts above are byte-equality, not bitstream conformance. Bitstream truth = 27.0 + live host encoder [APPLE-DOC+MEASURED].

## 6. Provenance / artifacts

- Inputs (read-only): KICKOFF-CLEANROOM.md, 03-clean-room-re.md (full), 10 §10.2 (133-298), TARGETS.md, table-inventory.txt (27.0), two sim dylibs (nm/otool/size/python reads, no copy-out) [SYMBOL+MEASURED].
- Outputs (this dir only): DIFF.md (this file), nm-265.txt/270.txt (621/654), class-*.txt, pal/msh broad/tables, data-syms-*.txt (105/118), table-inv-*.txt, size-*.txt, otool-l-*.txt, dump4*.py/txt, search*.py/txt, compare_const.py/txt, const_detail.py/txt, T/d/U lists [MEASURED].
- No decompiler output in repo (R3.45). No Apple bytes redistributed (R3.50, hashes only). No 02 Part B, no 00/01/04-09/11, no research/core/vendor/vectors/tools/scripts/tests/android/tmp2, no git history (wall intact).
- Methods: python3 for hex arithmetic (R3.22), positive control per zero (R3.5/R3.17), needles Pal/pal_/Msh/msh_ only (R3.4).
