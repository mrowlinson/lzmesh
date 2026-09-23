# Stage-5 build census — BUILDS.md

4 distinct Apple builds on disk. Zero downloads needed. R3.41 gate (≥2) SATISFIED.
Census date: 2026-09-16. Host: macOS 27.0 26A428 arm64e. Methods: find -L, file, lipo, nm -a, otool, ipsw 3.1.666 (info/macho only, no extraction), ls/shasum. No web. No writes outside this dir.

## Ranked candidates

| Rank | Build | OS build | Arch | Codec gen | Syms | Form | Stage-5 role |
|---|---|---|---|---|---|---|---|
| 1 | iOS 27.0 sim cache | 24A434 | arm64 | Msh 11/11 | 656-line symtab, in-cache | dyld_sim_shared_cache (2 files, 3.8 GB) | 27.0 bitstream truth #2 |
| 1b | macOS 27.0 host cache | 26A428 | arm64e | Msh 11/11 | 735-line symtab, in-cache | dyld_shared_cache (82 files, 2.3 GB) | live oracle + second 27.0 |
| 2 | iPhone18,2 26.5.1 device dylib | 23F81 | arm64e | Pal 11/11 | nm -a 693 | standalone Mach-O 913,408 B | cross-arch Pal differential |
| 3 | iOS 26.5 sim dylib | 23F77 | arm64 | Pal 11/11 | nm -a 621 | standalone Mach-O 961,088 B | Pal-side anchor (03 primary) |

2 Msh builds (24A434 + 26A428). 2 Pal builds (23F77 + 23F81). Both gens × both archs.

## #1 — iOS 27.0 sim cache (24A434), arm64, Msh

- Path: /private/var/run/com.apple.security.cryptexd/mnt/com.apple.iPhoneOS.SimulatorRuntime-v24.1.434.0.OkI0pG/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 27.0.simruntime/Contents/Resources/RuntimeRoot/System/Library/Caches/com.apple.dyld/dyld_sim_shared_cache_arm64 (+ .01, .atlas, .map)
- NOTE: mount suffix OkI0pG unstable across reboots. Stable re-derivation: xcrun simctl runtime list -v → Mount Path. Backing image: /System/Library/AssetsV2/com_apple_MobileAsset_iOSSimulatorRuntime/3e800c38767f9f2c5fc86acdad7adf44565e051a.asset/AssetData/Restore/043-70362-657.dmg (7.5 GB asset dir).
- file: Dyld shared cache version 1 arm64. Sizes: primary 2,043,297,792; .01 1,786,019,840; .atlas 625,262; .map 458,923.
- Cache UUID 5827BB56-52E1-3D0B-AC02-7A3201246563. Platform iOsSimulator, OS 27, 1826 images, 1 subcache.
- libcompression entry 1722, version 212.0.1.0.0.
- ipsw symtab: 656 lines total. control _compression_decode_buffer = 1. Msh = 11, Pal = 0.
- Msh addrs: _msh_decode_scratch_size 0x25d29ffa4; _msh_decode_buffer 0x25d29ffac; _MshDecoderFetchStream 0x25d2a0dc8; _msh_encode_scratch_size 0x25d2a0ea8; _msh_encode_buffer 0x25d2a0edc; _MshEncoderFlush 0x25d2a2dc0; _MshEncoderAppendStream 0x25d2a36e8; rep_distance 0x25d30033c; rep_distance4 0x25d30034c; rep_distance8 0x25d30035c; maxDistance 0x25d3003a4.
- Table spacing: rep_distance* 16 B apart (16-byte tables); maxDistance 72 B after rep_distance8.
- No standalone dylib in this runtime. Whole-bundle find *libcompression* = 0 hits. /usr/lib has ~40 dylibs only, no libSystem/libcompression. Cache-only layout (differs from 26.5).
- No host-rebuilt copy: /Library/Developer/CoreSimulator/Caches/dyld/26A428/ holds iOS-26-5 only, no iOS-27 dir.

## #1b — macOS 27.0 host cache (26A428), arm64e, Msh

- Path: /System/Volumes/Preboot/Cryptexes/OS/System/Library/dyld/dyld_shared_cache_arm64e (+ 79 subcaches, .map, .atlas = 82 entries, 2.3 GB, 0 *symbols* files).
- file: Dyld shared cache version 1 arm64e. Platform macOS (+macCatalyst alt), 4088 images, 79 subcaches. Cache UUID EA2C265E-297C-39C2-8646-7D8A2DFF648A.
- libcompression entry 188, version 212.0.1.0.0 (same version string as #1; arch differs so bytes differ; table-identity OPEN for Stage 5).
- ipsw symtab: 735 lines total. control = 1. Msh = 11, Pal = 0.
- Msh addrs: _msh_decode_scratch_size 0x191751bd8; _msh_decode_buffer 0x191751be0; _MshDecoderFetchStream 0x191752a28; _msh_encode_scratch_size 0x191752b0c; _msh_encode_buffer 0x191752b40; _MshEncoderFlush 0x191754a9c; _MshEncoderAppendStream 0x191755440; rep_distance 0x1917acbbc; rep_distance4 0x1917acbcc; rep_distance8 0x1917acbdc; maxDistance 0x1917acc24.
- Same 16 B table spacing as #1.
- CORRECTION to 03 §2.3: in-cache symtab DOES carry locals here (735 lines). The ~54-exports limit applies to EXTRACTION (unverified in this census — no extraction run), not to in-cache inspection. Do not cite host cache as symbol-free.
- No /usr/lib/libcompression.* on host. ls = No such file. Cache-only, as expected.

## #2 — iPhone 26.5.1 device dylib (23F81), arm64e, Pal

- Path: /Users/mrowlinson/Library/Developer/Xcode/iOS DeviceSupport/iPhone18,2 26.5.1 (23F81)/Symbols/usr/lib/libcompression.dylib (5.7 GB Symbols dir; DSC Extractor 1378.0.0.0.0; collected 2026-06-10).
- 913,408 B. sha256 d87c77a060a03c9aa79e4d09751450419ea822f99988f603d50cc77d4945dcaa.
- file: Mach-O 64-bit dynamically linked shared library arm64e. lipo: arm64e.
- size -m: __text 379,696; __const 485,713; __cstring 748; __AUTH_CONST 4,696 present; __common 4,608.
- nm -a: 693 lines. t 478, s 106, T 54, d 4. control = 1. Pal = 11, Msh = 0. PAC instrs = 340.
- Pal addrs: _pal_decode_scratch_size 0x2a2d59054; _pal_decode_buffer 0x2a2d5905c; _PalDecoderFetchStream 0x2a2d59e60; _pal_encode_scratch_size 0x2a2d59f44; _pal_encode_buffer 0x2a2d59f7c; _PalEncoderFlush 0x2a2d5be10; _PalEncoderAppendStream 0x2a2d5c69c; rep_distance 0x2a2db090c; rep_distance4 0x2a2db091c; rep_distance8 0x2a2db092c; maxDistance 0x2a2db0960.
- Same 16 B table spacing. Same 11-symbol family shape as Msh sets (rename differential intact).
- LC_ID current version 1.0.0 (uninformative; all builds report this).

## #3 — iOS 26.5 sim dylib (23F77), arm64, Pal

- Path: /Library/Developer/CoreSimulator/Volumes/iOS_23F77/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 26.5.simruntime/Contents/Resources/RuntimeRoot/usr/lib/libcompression.dylib
- 961,088 B. sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e. SYMLINK=no, real file.
- file: Mach-O 64-bit dynamically linked shared library arm64. lipo: arm64.
- size -m: __text 371,132; __const 485,569; __cstring 311; NO __AUTH_CONST (plain arm64); __common 4,608. Matches 03 Appendix exactly.
- nm -a: 621 lines. t 431, s 101, T 54, d 4. control = 1. Pal = 11, Msh = 0. PAC instrs = 0.
- Pal addrs: _pal_decode_scratch_size 0x1ac48; _pal_decode_buffer 0x1ac50; _PalDecoderFetchStream 0x1ba50; _pal_encode_scratch_size 0x1bb30; _pal_encode_buffer 0x1bb68; _PalEncoderFlush 0x1da44; _PalEncoderAppendStream 0x1e2cc; rep_distance 0x7b46c; rep_distance4 0x7b47c; rep_distance8 0x7b48c; maxDistance 0x7b4c0.
- Same 16 B table spacing. No Palette-substring noise (capital-Pal lines = 7 = 3 helpers + 4 tables, zero extras).
- grep -ciE 'mesh|lzmsh|raven' = 0 (R3.4 demo: wrong needle, zero hits, codec present).
- cosmix_/cosl_ count = 21 (present pre-LZMESH per 03 §6.2; not LZMESH).
- Backing image: /System/Library/AssetsV2/com_apple_MobileAsset_iOSSimulatorRuntime/26c9174130fa5962f3e60f2a49963194dadbae4c.asset/AssetData/Restore/094-56039-099.dmg (7.9 GB asset dir).

## Non-candidates (recorded, rejected)

- 24 SDK .tbd paths → 10 distinct contents (11 shas incl. #3 dylib). ASCII text link stubs, no code. All SYMLINK=no as files; duplicates come from symlinked parent SDK dirs (e.g. MacOSX27.0.sdk → MacOSX.sdk, or reverse in CLT). Per-platform contents differ (sizes 2109–2499 B). No current-version field (install-name only). Not builds.
- Host-rebuilt 26.5 sim cache: /Library/Developer/CoreSimulator/Caches/dyld/26A428/com.apple.CoreSimulator.SimRuntime.iOS-26-5.23F77/ (primary 2.8 GB + .01 443 MB). Same OS build 23F77 as #3 → NOT distinct. Personalized rebuild, no new information.
- MobileAsset DMGs 094-56039-099.dmg (26.5) + 043-70362-657.dmg (27.0): containers of #3/#1, not additional builds. Sizes via asset dirs (7.9 G / 7.5 G); no shasum (multi-GB, low value; record paths only).
- No Rosetta x86_64 slice sought (03 R3.12 already excludes; not re-verified here).

## IPSW / ramdisk / dyld-cache hunt

- Full sweep (*.ipsw + *RestoreRamDisk*, no -L) COMPLETE, exit 0, all 9 roots 0 hits: /Library, /Applications, ~/Library, /opt, /private/var/db, /private/var/mobile, /private/var/containers, /Volumes/Media, /Volumes/Macintosh HD/Users/Shared. Cryptex mounts + Projects excluded by design.
- Fast targeted pass (complete): ~/Library/Caches 0, ~/Downloads 0, /Library/Caches 0, /opt 0, /Volumes/Media 0, /Users/Shared 0, ~/Library/Application Support 0, no ~/Library/Caches/ipsw cache dir, find / -maxdepth 2 -iname *.ipsw 0.
- Verdict: 0 IPSWs, 0 ramdisks on disk. None needed: 4 builds already present. Ramdisk route (03 target 2) unnecessary unless arm64e-27.0-standalone wanted; #1b covers arm64e-27.0 in-cache.

## Tool notes (corrections to 03 recipes)

- `ipsw dyld image` on dyld_sim cache prints 0 lines (format gap). On host cache prints 6304 lines but misses /usr/lib entries (only wordexp-helper matched). Use `ipsw dyld info --dylibs` instead: works on both (1878 / 4935 lines, libcompression found).
- `ipsw dyld macho --symbols --starts --strings --stubs` PANICS (nil deref) on sim cache. `--symbols` ALONE works (rc 0, 656 lines).
- `ipsw dyld search --load-dylib` flag does not exist in 3.1.666 (usage error). Dead recipe step.
- objc opt header v4 warning on all cache reads; parsing still succeeded for symtab purposes.
- find -L over the 4 mandated roots took 59 s, 25 hits, 1 real dylib. iOS27 runtime invisible to that search (lives under /private/var/run cryptex mnt, not /Library/Developer/Volumes).

## Unresolved

- U1: byte-identity of libcompression 212.0.1.0.0 across #1 (arm64) vs #1b (arm64e): tables may match, __text cannot (PAC/auth). Needs Stage-5 extraction+diff. No conclusion drawn.
- U2: host-cache EXTRACTION symbol survival re-check (03 claims ~54). Untouched: census ran inspect-only, no --extract. In-cache symtab full (735). Whoever extracts first must run F1 gate before trusting output.
- U3: CLOSED. Full sweep complete: 0 IPSWs, 0 ramdisks across all 9 roots.
- U4: c27 binary-grep full-count pass superseded by ipsw symtab; terminated-or-stale, do not cite counts from c27-grep.txt beyond presence of _msh_* in .01 subcache.
