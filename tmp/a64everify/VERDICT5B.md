# VERDICT5B — arm64e cross-check vs 27.0 sim primary (03 §2.6 + R3.11)

Role: cross-check only. All reading on sim build; arm64e diffed, not analysed.
Part A = UNPROVEN hypotheses. Tags: MEASURED / SYMBOL / INFERRED+chain / APPLE-DOC.
Binaries read in place; no copies out. sha/size recorded only.

Targets:
- A64E: /Users/mrowlinson/Projects/LZMESH/tmp/re/arm64e/libcompression-ios270-a64e.dylib
- SIM27: /Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/libcompression-ios270-sim.dylib
Scratch: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/a64everify/

## 1. arm64e verification (sibling ACQUISITION.txt claims)

| # | Check | Sibling claim | Remeasured | Verdict |
|---|---|---|---|---|
| 1 | file | arm64e | Mach-O 64-bit dynamically linked shared library arm64e [MEASURED] | SAME |
| 2 | lipo | arm64e, no x86_64 | arm64e [MEASURED] | SAME |
| 3 | sha256 | 2067ae85…0d62e | 2067ae854638ffee10f93b43da255836bdf7d3d61af858b2407b2339c750d62e [MEASURED] | SAME |
| 4 | size | 1033296 | 1033296 [MEASURED] | SAME |
| 5 | vtool | IOS minos/sdk 27.0 LD 27037.1 src 212.0.1 | identical [MEASURED] | SAME |
| 6 | NM total | 729 | 729 [MEASURED] | SAME |
| 7 | breakdown | t500 (499+1) s118 T54 d5 U~52 | 500t (499 grep + vec_table) / 118s (0 resid) / 54T / 5d / 52U [MEASURED] | SAME |
| 8 | Msh entries | 7/7 named | 7/7: msh_decode/encode_buffer, msh_decode/encode_scratch_size, MshDecoderFetchStream, MshEncoderAppendStream, MshEncoderFlush, each x1 [SYMBOL] | SAME |
| 9 | Msh tables | 4/4 | rep_distance @0x655bc, rep_distance4 @0x655cc, rep_distance8 @0x655dc (0x10 spacing = 16B), maxDistance @0x65610 [SYMBOL] | SAME |
| 10 | positive control | _compression_decode_buffer x1 | 1 [MEASURED] | SAME |
| 11 | PAC count | 423 nonzero expected | 423 [MEASURED] | SAME |
| 12 | Pal/pal_ | 0 | 0 [MEASURED] | SAME |
| 13 | mesh/lzmesh | 0/0 | 0/0 [MEASURED] | SAME |
| 14 | raven | 1 (_RavEncodeBlock @0x2aeb0) | 1, _RavEncodeBlock @0x2aeb0 [SYMBOL] | SAME |
| 15 | F1 | PASS (729 not 54) | PASS [MEASURED] | SAME |
| 16 | F2 | PASS (__AUTH_CONST 4704; __const 487057; __text 413196; fixups 638) | __AUTH_CONST total 4704 (__const 4256 + __auth_got 392 + __auth_ptr 56); __TEXT.__const 487057; __text 413196; fixups 638 lines, targets in-image (0xDC4xx __cstring, 0x65F48 __const) [MEASURED] | SAME |
| 17 | F3 | N/A standalone | N/A standalone file, no subcache set [MEASURED] | SAME |
| 18 | provenance | IPSW iPhone17,1_27.0_24A437, build 24A437, ver 27.0 exact, ipsw sha 46cbd33a…9941, 12314674355 B, DMG 043-69915-777.dmg, ramdisk path, detached clean | recorded in ACQUISITION.txt; vtool IOS 27.0/27.0 corroborates OS version [MEASURED-sibling + MEASURED-vtool]. IPSW sha NOT re-verified here (WEB:none, no re-download) | RECORDED, ipsw-sha UNREVERIFIED |

F1/F2/F3 adapted for arm64e: F1 threshold ~729 (not ~621 sim) per 03 §4 table; F2 requires __AUTH_CONST PRESENT on PAC build (present, 4704B); F3 N/A (standalone ramdisk file, no subcache set). All adapted gates PASS.

## 2. Diff vs 27.0 sim primary

SIM27 remeasured anchors: arm64, NM 654 (450t+113s+54T+5d+32U), PAC 0, control 1, Msh 7+4, sha 010fdddf…ae3, size 6377472 (LINKEDIT bloat, extraction artifact). All match TARGETS.md. [MEASURED]

### 2a. Symbol-name sets

| Item | a64e | sim27 | Verdict |
|---|---|---|---|
| Msh entries 7/7 names | 7/7 x1 | 7/7 x1, same names [SYMBOL] | SAME (addrs differ: file-native 0x17xxx–0x1bxxx vs cache-slid 0x25d29xxxxx — expected) |
| Msh tables 4/4 names | 4/4 native `__ZL14…` | 4/4 synthesized `_ZL14…` (single-underscore = known extraction artifact, TARGETS.md LIMIT 2) [SYMBOL] | SAME post-normalization |
| Msh family total | 11 | 11 | SAME |
| T exports (54) name set | 54 | diff empty [SYMBOL] | SAME (identical) |
| d globals (5) name set | rav_cost_lut, static_bl/d/l_desc, tc_quant16 | same 5 [SYMBOL] | SAME |
| Defined-name sets (normalized both artifacts) | 668 keys | 614 keys, 612 common | DIFFERS: true-only-a64e 56, true-only-sim27 2 |
| U (imports) | 52 | 32 | DIFFERS (see below) |
| Pal broad / mesh / lzmesh | 0/0/0 | 0/0/0 (+control 1 both) [MEASURED] | SAME |
| raven | _RavEncodeBlock x1 | _RavEncodeBlock x1 [SYMBOL] | SAME |

True-only-a64e (56, zero Msh): Brotli decoder/encoder API (DecoderErrorString, EncoderVersion…), deflate/zlib API (deflateInit_, zlibVersion…), thread_pool_* + create/join_thread + get_default_nthreads, *_stream_get_state_size family, _RavInitCostTable, _OUTLINED_FUNCTION_1, misc tables. [SYMBOL]
True-only-sim27 (2): _BrotliAllocateTyped, _realloc_stream_state_typed. [SYMBOL]
U-diff: a64e-only pthread_* (14), malloc/calloc, read/write, strlen/strtoll, sysctlbyname, gettimeofday, __chkstk_darwin; sim27-only malloc_type_calloc/malloc. [SYMBOL]
INFERRED (chain: thread_pool_* defined + pthread_* U-imports co-occur only on a64e; *_typed alloc + malloc_type_* U-imports co-occur only on sim27): device build links threading + fuller codec API surface; sim build uses typed-allocator variants. No Msh-family member affected either direction.

### 2b. Table bytes

| Table | a64e bytes | sim27 bytes | Verdict |
|---|---|---|---|
| rep_distance 16B | 00 11 12 12 14 14 12 15 18 12 14 16 18 1a 1c 1e [MEASURED] | identical [MEASURED] | SAME |
| rep_distance4 16B | 00 05 06 06 08 05 06 07 08 09 0a 0b 0c 0d 0e 0f [MEASURED] | identical [MEASURED] | SAME |
| rep_distance8 16B | 00 09 0a 09 0c 0a 0c 0e 10 09 0a 0b 0c 0d 0e 0f [MEASURED] | identical [MEASURED] | SAME |
| maxDistance 28B window | 00×12, 00 10 00 00, 00 00 01 00, 00 00 10 00, 00 00 00 80; u32le [0,0,0,4096,65536,1048576,2147483648] [MEASURED] | identical [MEASURED] | SAME |

Sizes: rep_* 16B each both (0x10 successor spacing) [SYMBOL+MEASURED]. maxDistance 28B = UPPER BOUND (successor _kBrotliInsBase 0x1c later both) per R3.21; exact element count NOT settled here — byte-window equality only. File offsets: a64e __const base addr 0x65590/fileoff 415120; sim27 base 0x25d300310/fileoff 398096. [MEASURED]

### 2c. Section sizes (size -m)

| Section | a64e | sim27 | Verdict |
|---|---|---|---|
| __TEXT.__text | 413196 | 396484 | DIFFERS (+16712 a64e; INFERRED chain: extra 56 defined syms incl. threading/API surface) |
| __TEXT.__const | 487057 | 486961 | DIFFERS (+96 a64e) |
| __TEXT.__cstring | 748 | 311 | DIFFERS (+437; a64e matches 03 §6.3 host value 748) |
| __TEXT.__unwind_info / __eh_frame | 1808 / 1104 | 1712 / 1096 | DIFFERS (+96/+8) |
| __TEXT stubs | __auth_stubs 784 | __stubs 360 | DIFFERS (PAC vs non-PAC stub form — expected) |
| __DATA_CONST.__const / __got | 640 / 16 | 4616 / 0 | DIFFERS (INFERRED chain: PAC pointers live in __AUTH_CONST on a64e; sim27 __got 0 = extraction LIMIT 3) |
| __AUTH_CONST total | 4704 (4256+392+56) | absent | DIFFERS — expected arch difference (PAC device vs non-PAC sim, 03 §2.6) |
| __DATA.__data / __common | 1152 / 4608 | 1152 / 4608 | SAME |
| __LINKEDIT / file total | 81920 / 1033296 | 5472256 / 6377472 | DIFFERS (sim bloat = extraction artifact, TARGETS.md LIMIT) |
| LC_BUILD_VERSION | IOS 27.0/27.0, LD 27037.1, src 212.0.1 | IOSSIMULATOR 27.0/27.0, same LD/src [MEASURED] | SAME except platform (expected) |

## 3. Holds-on-both (settled CR-clauses, symbols/sizes only)

Limitation: 02 lines 1005+ FORBIDDEN, so S9-CR body (starts 1003, body ≥1005) unread. List below = every symbol/size item verified in this task; no CR-clause ID beyond line 1004 cited or assumed.

| # | Statement | Verdict |
|---|---|---|
| H1 | Msh 7 entry symbols present, each x1, control _compression_decode_buffer x1 | HOLDS BOTH |
| H2 | Msh 4 named tables present (rep_distance×3 16B + maxDistance) | HOLDS BOTH |
| H3 | rep_distance×3 byte contents | HOLDS BOTH (identical) |
| H4 | maxDistance 28B window byte contents | HOLDS BOTH (identical; exact table size still OPEN per R3.21) |
| H5 | T export name set (54) | HOLDS BOTH (identical) |
| H6 | d-global name set (5) | HOLDS BOTH (identical) |
| H7 | Absence: Pal 0, mesh 0, lzmesh 0 (with passing positive control) | HOLDS BOTH |
| H8 | Sibling codec marker _RavEncodeBlock x1 | HOLDS BOTH |
| H9 | __DATA.__data 1152 + __common 4608 | HOLDS BOTH |
| H10 | Build identity LD 27037.1 + src 212.0.1 + minos/sdk 27.0 | HOLDS BOTH (platform differs IOS vs IOSSIMULATOR, expected) |
| D1 | __text / __const / __cstring sizes equal | DOES NOT HOLD (413196/487057/748 vs 396484/486961/311) |
| D2 | Defined-symbol sets equal | DOES NOT HOLD (56+2 true diffs, all non-Msh; see §2a) |
| D3 | Import sets equal | DOES NOT HOLD (pthread/threading vs typed-alloc split) |
| D4 | __AUTH_CONST present | DOES NOT HOLD — expected: present a64e (PAC), absent sim27 (non-PAC) |
| D5 | PAC count 0 | DOES NOT HOLD — expected: 423 a64e (PAC device build), 0 sim27 |

R3.11/R3.41 statement: Msh codec family (entries, tables, table bytes, exports) identical across simulator + device builds; all observed diffs are platform/API-surface linkage, not codec behaviour. Second-build corroboration for symbol/table clauses: DONE. Bitstream-behaviour cross-validation: NOT in this task's scope (no dynamic runs here).

## 4. Unresolved / open

1. maxDistance exact size/element width/count (28B upper bound only; successor-spacing per R3.21) — needs §5/§6 structure work on sim build.
2. Table semantic meaning (what rep_distance/maxDistance encode) — bytes recorded, interpretation OPEN.
3. IPSW-level provenance (ipsw sha 46cbd33a…9941, 12314674355 B) — sibling-recorded, NOT re-verified (WEB:none).
4. S9-CR per-clause mapping — S9-CR body beyond allowed read window (02 line 1005+); owner must map H1–H10/D1–D5 to clause IDs.
5. __const +96 / __text +16712 / __cstring +437 a64e deltas attributed by correlation only (extra API/threading surface); per-symbol size diff NOT run.

## 5. Evidence files (this dir)

file/lipo/ls/sha-{a64e,sim27}.txt; nm-{a64e,sim27}.txt + counts/breakdowns; msh/mshtable/raven/pos/pal/neg per-target; pac-*.txt; size-*.txt; seg-*.txt; vtool-*.txt; fixups-*.txt; data-syms-*.txt; table-bytes.txt (+dump_tables.py); symdiff.txt; symdiff2.txt; u-names-*.txt + u-diff.txt; T-*.txt; d-*.txt.
