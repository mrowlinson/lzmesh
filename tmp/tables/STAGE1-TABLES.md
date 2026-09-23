# Stage 1 — Table inventory (COMPLETE, 27.0 Msh target)

Workdir: /Users/mrowlinson/Projects/LZMESH/tmp/re/tables/
Date: 2026-09-16. Tags: MEASURED / SYMBOL / INFERRED / APPLE-DOC per finding.

## Provenance (MEASURED + SYMBOL)
- Source: /private/var/run/com.apple.security.cryptexd/mnt/com.apple.iPhoneOS.SimulatorRuntime-v24.1.434.0.OkI0pG/.../iOS 27.0.simruntime/Contents/Resources/RuntimeRoot/System/Library/Caches/com.apple.dyld/dyld_sim_shared_cache_arm64
- Cache UUID 5827BB56-52E1-3D0B-AC02-7A3201246563, .01 UUID D944612D-F32D-3C56-A003-D678EE4F6076, 1826 images, arm64 non-PAC
- Extraction: ipsw 3.1.666 (Cellar) dyld macho --extract -> libcompression-ios270-sim.dylib
- sha256 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3, 6377472 B (LINKEDIT bloat from extract)
- file arm64, lipo arm64, vtool IOSSIMULATOR minos/sdk 27.0 LD 27037.1, PAC insns 0

## Gates (MEASURED)
- nm -a: 654 = 450 t + 113 s + 54 T + 5 d + 32 U. PASS (not ~54).
- size -m: __text 396484, __const 486961, __cstring 311. PASS.
- Control _compression_decode_buffer: 1. PASS.
- Msh entry 7/7 x1 each; Msh tables 4/4; family total 11. Pal broad 0. Palette 0.
- mesh trap 0 (R3.4 confirmed on full-codec binary); raven 1 = _RavEncodeBlock (t, sibling codec, not data).
- Extraction artifacts (MEASURED): single-underscore _ZL14 names; __got size 0; addrs cache-slid (subtract slide for file work via otool -l).

## Inventory (SYMBOL + MEASURED)
- data-syms.txt: 118 lines = 113 s + 5 d. table_sizes.py = python3 only (R3.22).
- table-inventory.txt: naive sizes; table-inventory-clamped.txt: section-clamped (5 rows clamped).
- Clamps: cosl.lut 188->65 (__const end), kDefaultCommandCode 119308676->188 (__cstring resident), _configuration_table 71439448->160, _static_bl_desc 160->32 (__data end), _zero_coder_lut_write 0->2048 (__common end).
- Attributed (clamped) vs section: __TEXT.__const 486917/486961 (+44 head gap = 100%); __TEXT.__cstring 188/311 (+123 head = 100%); __DATA_CONST.__const 4616/4616; __DATA.__data 1152/1152; __DATA.__common 4608/4608. Total 497481/497648, fully reconciled.
- Head-gap 44B @0x25d300310 (MEASURED, anonymous): 0102040810204080 + 9x u32 1. Structured, unattributed.
- Clamped top40: _kStaticDictionaryWords 126820, _kBrotliDictionaryData 122784, HashWords 65536, Buckets 65536, HashLengths 32784, _crc_table 16404, _kCmdLut 6496, ... (full list in table-inventory-clamped.txt).

## Msh-owned tables: 4 (TABLES_MSH=4). All __TEXT.__const. Sizes = UPPER BOUNDS (R3.21).
1. _ZL14MshCopyFirst16Phj.rep_distance @0x25d30033c, 16B, fileoff 398140
   hex: 001112121414121518121416181a1c1e
   u8: 0,17,18,18,20,20,18,21,24,18,20,22,24,26,28,30
   INFERRED (medium): 16x u8 shuffle/permute control. Chain: all values <32 fit u8; u16/u32 decodings non-round; name MshCopyFirst16 implies 16B copy; byte-identical to Rav rep_distance (MEASURED below). Strength medium: static shape only, needs dynamic (§7) + structure (§6).
2. _ZL14MshCopyFirst16Phj.rep_distance4 @0x25d30034c, 16B, fileoff 398156
   hex: 000506060805060708090a0b0c0d0e0f
   u8: 0,5,6,6,8,5,6,7,8,9,10,11,12,13,14,15 (tail 8..15 identity)
   INFERRED (medium): 16x u8, same chain as (1).
3. _ZL14MshCopyFirst16Phj.rep_distance8 @0x25d30035c, 72B upper bound, fileoff 398172
   hex: 00090a090c0a0c0e10090a0b0c0d0e0f [16B] + 0000000000000000 [8B zero] + 01000000 02000000 03000000 + 9x 01000000 [48B = 12x u32: 1,2,3,1,1,1,1,1,1,1,1,1]
   u8 head: 0,9,10,9,12,10,12,14,16,9,10,11,12,13,14,15 (tail 8..15 identity, same shape as siblings)
   INFERRED (weak): first 16B = shuffle vector matching sibling pattern; bytes 16..72 decomposition OPEN (struct vs adjacent anonymous table vs padding). Chain: head matches (1)(2) shape exactly; remainder (zeros + small u32s) is data not padding. True element count OPEN.
4. _ZL14MshFilterMatchjj.maxDistance @0x25d3003a4, 28B upper bound, fileoff 398244
   hex: 00000000000000000000000000100000000001000000100000000080
   u32le x7: 0, 0, 0, 4096, 65536, 1048576, 2147483648 (0,0,0,2^12,2^16,2^20,2^31)
   u16le x14: 0,0,0,0,0,0,4096,0,0,1,0,16,0,32768
   MAXDIST scalar value: OPEN. No 2^24 (16777216) present; contradicts naive "scalar = window" reading. Width/count OPEN pending §6/§7.
   INFERRED (weak, noted not claimed): 7x u32 thresholds + 0x80000000 sentinel resembles per-class limits; needs dynamic read-width observation.

## Cross-checks (MEASURED)
- Rav rep_distance @0x25d31f180 (16B): 001112121414121518121416181a1c1e — byte-identical to Msh rep_distance.
- Triple-method hex agreement: python dump = xxd = otool -s __TEXT __const.
- No other Msh/msh_ data syms exist (grep over nm): 4 data + 7 code = 11, zero remainder.

## Stage exit (R3.19)
- table-inventory.txt + clamped + dumps produced BEFORE any disassembly. No disassembler run in this stage. 4 >= 3 Msh tables: PASS, proceed to §6.
- R3.20 fields recorded above per table (name/addr/size/width/count/hex; width/count OPEN where stated).
- R3.21 sizes upper bounds until structure confirms. R3.22 python3 only for hex arithmetic.

## Unresolved
- rep_distance8 true element count/width (bytes 16..72).
- maxDistance scalar-vs-table, read width, relation to ≥16MiB window measurement.
- Both need §6 structure + §7 dynamic; not Stage 1 blockers.
