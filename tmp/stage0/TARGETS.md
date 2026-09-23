# Stage 0 — Target acquisition (COMPLETE: 26.5 + 27.0 gated PASS)

Workdir: /Users/mrowlinson/Projects/LZMESH/tmp/re/stage0/
Date: 2026-09-16. Host: macOS 27.0 (build 26A428 assumed per 03; NOT verified here).
Xcode: 27.0 (27A266a). xcode-select: /Applications/Xcode.app/Contents/Developer.
Provenance tags per finding: MEASURED / SYMBOL / INFERRED / APPLE-DOC.

R3.6: 26.x = structure/function/table NAMES only. NEVER bitstream truth.

---

## Target 1b: iOS 26.5 simulator libcompression (ON DISK, GATED PASS)

- Source (abs): /Library/Developer/CoreSimulator/Volumes/iOS_23F77/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 26.5.simruntime/Contents/Resources/RuntimeRoot/usr/lib/libcompression.dylib [MEASURED: find -L *RuntimeRoot* hit, only hit]
- Runtime: iOS 26.5 (23F77), Ready, arm64, cryptex DMG 7.9G [MEASURED: simctl runtime list -v; sole installed runtime]
- Local copy: tmp/re/stage0/libcompression-ios265-sim.dylib
- sha256: 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e [MEASURED]
- size: 961088 bytes [MEASURED: ls -l; cp preserves bytes]
- file: Mach-O 64-bit dynamically linked shared library arm64 [MEASURED]
- lipo -archs: arm64 [MEASURED]
- vtool: platform IOSSIMULATOR, minos 26.5, sdk 26.5, LD 1267.0, source 193.120.2 [MEASURED]

### F1 (symbol survival): PASS
- nm -a | wc -l: 621 [MEASURED; dump: nm-265.txt]
- breakdown: 431 t + 101 s + 54 T + 4 d + 31 U = 621 [MEASURED]
- grep -cE ' t _': 430; residual 1 = `0000000000055f20 t vec_table` (no-underscore local) [SYMBOL]
- grep -cE ' s _': 101 [MEASURED]
- §4.1 expects ~431 t / ~101 s / 54 T: MATCH.

### F2 (segments + fixups): PASS (no AUTH by design on non-PAC arm64)
- size -m: __text 371132, __const 485569, __cstring 311, __stubs 348, __unwind 1640, __eh 1096; __DATA_CONST 4864 (__got 248 + __const 4616); __DATA 4736 [MEASURED; matches §6.3 iOS-26.5-sim row exactly]
- otool -l segments: __TEXT + __DATA_CONST + __DATA + __LINKEDIT. NO __AUTH_CONST [MEASURED]
- INFERRED (strong): absent AUTH is correct for arm64 non-PAC sim build; dispatch pointers are plain rebases in __DATA_CONST/__const, not PAC-signed. PAC insn count 0 corroborates.
- dyld_info -fixups: 576 lines total = 573 entries (31 __got binds incl 6 liblzma + 25 libSystem; rest __DATA_CONST/__const rebases to plausible in-image addrs 0xD1Axx __cstring / 0x10B8 __text) [MEASURED, head-50 sampled]
- otool -tv PAC grep (braa|blraa|blrab|autda|autia|pacia|paciza|retab): 0 [MEASURED]

### F3 (cache completeness): PASS, N/A to sim route (recorded for context)
- Host dyld dir /System/Volumes/Preboot/Cryptexes/OS/System/Library/dyld: 82 entries = primary + .01-.79 (79, incl 7 new-suffix: .25.dylddata .26.dyldreadonly .56.dylddata .57.dyldreadonly .77.dylddata .78.dyldreadonly .79.dyldlinkedit) + .map + .atlas [MEASURED]
- NOTE: §4.3 grep `dyld_shared_cache_arm64e\.` returns 81 here, not 79, because .map + .atlas also match. Numbered .01-.79 all present: TRUE 79. [MEASURED; §4.3 expectation text imprecise]
- `ls | grep -i symbols`: NOTHING [MEASURED; confirms §2.3: no .symbols on macOS host -> host is bad route, R3.7/R3.8 hold]
- du -sh: 2.3G [MEASURED]

### Needles (§2.1/R3.4; NEVER mesh/lzmesh/raven)
- Positive control `_compression_decode_buffer`: 1 [MEASURED]
- Pal broad `(^| )_?(Pal|pal_)`: 7 [SYMBOL]: _pal_decode_buffer, _pal_encode_buffer, _pal_decode_scratch_size, _pal_encode_scratch_size, _PalDecoderFetchStream, _PalEncoderAppendStream, _PalEncoderFlush (each exact-name count 1)
- Pal mangled tables (broad needle misses `__ZL14` prefix): PalCopyFirst16 x3 [SYMBOL: __ZL14PalCopyFirst16Phj.rep_distance @0x7b46c, .rep_distance4 @0x7b47c, .rep_distance8 @0x7b48c — 0x10 spacing => 16B each], PalFilterMatch x1 [SYMBOL: __ZL14PalFilterMatchjj.maxDistance @0x7b4c0]
- Pal family TOTAL: 11. Palette noise: 0 [MEASURED]
- Msh broad `(^| )_?(Msh|msh_)`: 0 [MEASURED; expect 0 on 26.5]
- MshCopyFirst16: 0. MshFilterMatch: 0 [MEASURED; expect 0]
- VERDICT: 26.5 carries predecessor codec under Pal/pal_ names. Structure-only per R3.6.

---

## Target 1: iOS 27.0 simulator libcompression (ACQUIRED via sim-cache extract, GATE PASS)

- Download: `xcodebuild -downloadPlatform iOS` foreground, exit 0. Artifact iOS 27.0 Simulator (24A434) arm64, 8.05 GB [MEASURED]
- Runtime: iOS 27.0 (24A434) - 41D21872-B3FC-43EA-81E8-072C88ECAAE6, Ready, arm64, 7.5G, cryptex-mounted [MEASURED: simctl]
- §2.5 PREDICTION FALSIFIED: NO standalone RuntimeRoot/usr/lib/libcompression.dylib on 27.0. /usr/lib has 46 entries (26.5: 156). Apple moved sim libs into dyld cache [MEASURED]
- Actual source (abs): /private/var/run/com.apple.security.cryptexd/mnt/com.apple.iPhoneOS.SimulatorRuntime-v24.1.434.0.OkI0pG/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 27.0.simruntime/Contents/Resources/RuntimeRoot/System/Library/Caches/com.apple.dyld/dyld_sim_shared_cache_arm64 [MEASURED]
- NOTE: cryptex mnt suffix OkI0pG is boot-randomized; stable identity = runtime UUID 41D21872… + cache UUID below. DMG backup: /System/Library/AssetsV2/com_apple_MobileAsset_iOSSimulatorRuntime/3e800c38767f9f2c5fc86acdad7adf44565e051a.asset/AssetData/Restore/043-70362-657.dmg (8067000161 B) [MEASURED]
- Cache: primary 2043297792 B + .01 1786019840 B + .atlas 625262 + .map 458923. ipsw info: magic "dyld_v1 arm64" (NOT arm64e), platform iOsSimulator, OS 27, format Simulator|NewFormatTLVs, 1826 images, Num SubCaches 1. Cache UUID 5827BB56-52E1-3D0B-AC02-7A3201246563 [MEASURED]
- No .symbols file; locals live in cache nlist (Brotli/FSE/zlib/LZFSE/LZVN named locals visible) [MEASURED: ipsw inspect]
- Tooling notes (03 §3.1 stale for ipsw 3.1.666): `dyld image` prints EMPTY (0 lines) on this cache; `dyld search --load-dylib` flag GONE (only objc/swift/import/load-command); `macho --stubs` PANICS (ParseStubs nil deref, image.go:824); objc opt header v4 > supported v2 (warning only). `macho --symbols --starts --strings` exits 0 [MEASURED]
- Extraction: `ipsw dyld macho <DSC> /usr/lib/libcompression.dylib --extract --output out27 --force`, exit 0 -> out27/libcompression.dylib, cp to tmp/re/stage0/libcompression-ios270-sim.dylib [MEASURED]

### Gate 1 (arch): PASS
- file: Mach-O 64-bit dynamically linked shared library arm64. lipo: arm64 (NOT arm64e) [MEASURED]

### Gate 2 (symbol survival) + F1: PASS
- nm -a | wc -l: 654 [MEASURED; dump: nm-270.txt]
- breakdown: 450 t + 113 s + 54 T + 5 d + 32 U = 654 [MEASURED]
- t residuals (3, all legit): vec_table (same as 26.5) + 2 Brotli…cold.N (cold-split, new) [SYMBOL]
- s residuals (24, all legit): bare `Func.static` C++ locals (Brotli/FSE/zlib/LZFSE/LZVN tables); 26.5 had 0 bare-s [SYMBOL]
- Function starts in-cache: 495 vs 504 named code (450 t + 54 T); delta = shared/alias addrs, no truncation signal [MEASURED]
- U delta vs 26.5: +_memcmp only [MEASURED: diff u265.txt u270.txt]

### Gate 3 (CONTENT) + Gate 4 (tables): PASS
- Msh entry 7/7, each x1 [SYMBOL]: _msh_decode_buffer @0x25d29ffac, _msh_encode_buffer @0x25d2a0edc, _msh_decode_scratch_size @0x25d29ffa4, _msh_encode_scratch_size @0x25d2a0ea8, _MshDecoderFetchStream @0x25d2a0dc8, _MshEncoderAppendStream @0x25d2a36e8, _MshEncoderFlush @0x25d2a2dc0 (cache-slid addrs)
- Msh tables 4/4 [SYMBOL]: _ZL14MshCopyFirst16Phj.rep_distance @0x25d30033c, .rep_distance4 @0x25d30034c, .rep_distance8 @0x25d30035c (0x10 spacing = 16B), _ZL14MshFilterMatchjj.maxDistance @0x25d3003a4
- Msh family TOTAL 11 = exact mirror of 26.5 Pal-11. Pal broad: 0. Palette noise: 0 [MEASURED]
- R3.9 (1,2,3,5): ALL PASS.

### Gate 5 (control): PASS — _compression_decode_buffer: 1 [MEASURED]

### Gate 6 (PAC): PASS — otool -tv PAC grep: 0 [MEASURED]

### Gate 7 (provenance): RECORDED
- sha256 (of EXTRACTION; authoritative anchor = cache UUID + this): 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3 [MEASURED]
- size 6377472 (bloat = __LINKEDIT 5472256 from extraction; native file would be ~1MB) [MEASURED]
- vtool: IOSSIMULATOR minos/sdk 27.0, LD 27037.1, source 212.0.1 [MEASURED]
- size -m: __text 396484 (+25352 vs 26.5), __const 486961 (+1392), __cstring 311 (same) [MEASURED]

### F2 (segments + fixups): PASS WITH NOTED EXTRACTION LIMITS
- Segments __TEXT + __DATA_CONST + __DATA + __LINKEDIT; NO __AUTH_CONST (0) — correct for non-PAC arm64 [MEASURED]
- __TEXT vmaddr 0x25d29f000 (cache-slid; subtract slide for file work); __text @0x25d29f640 = first function start [MEASURED]
- LIMIT 1: dyld_info -fixups unusable on extraction (only "__DATA_CONST segment missing SG_READ_ONLY flag" warning, 0 entries). In-cache pointers authoritative. Code/tables in __TEXT unaffected [MEASURED]
- LIMIT 2: mangled names synthesized single-underscore (_ZL14…) vs native double (__ZL14…) [MEASURED]
- LIMIT 3: __got section size 0 in extraction (binds resolved at extract) [MEASURED]

### F3 (cache completeness): PASS — primary + .01 + .atlas + .map; Num SubCaches 1 => set complete [MEASURED]

### 26.5 -> 27.0 differential (structure level)
- Pal-11 -> Msh-11, one-for-one, zero remnants either direction [SYMBOL; confirms 03 §2.1 rename hypothesis at symbol level]
- nm 621 -> 654 (+19 t, +12 s, T 54->54 same, d 4->5, U 31->32). __text +25K, __const +1.4K [MEASURED]
- Per R3.6/R3.11: 27.0 extraction is PRIMARY; 26.5 is structure reference; arm64e cross-check (target 2) still open.
