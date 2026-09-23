# TARGETS — gapfollowup arm64e cross-check (target 2, IPSW RestoreRamDisk)

Date: 2026-09-16. Host: macOS 27.0 26A428 arm64. Xcode 27.0 27A266a.
Tools: ipsw 3.1.666 fc3a83c6 (/opt/homebrew/Cellar/ipsw/3.1.666, on PATH via Homebrew symlink — NOT absent) [MEASURED]; Ghidra 12.0.4 present in Cellar, unused this gap.
Scope: this dir ONLY. No writes outside. No simctl devices created. No lldb/DTrace/Frida/boot-args.

## T-1b — iOS 26.5 sim libcompression (baseline, Pal generation) — ACQUIRED PASS

- src: /Library/Developer/CoreSimulator/Volumes/iOS_23F77/.../iOS 26.5.simruntime/Contents/Resources/RuntimeRoot/usr/lib/libcompression.dylib [MEASURED]
- 961088 B. sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e [MEASURED]
- file: Mach-O 64-bit dynamically linked shared library arm64. lipo: arm64 [MEASURED]
- nm -a: 621. types: 431 t (430 `t _` + `vec_table`), 101 s, 54 T, 4 d [MEASURED]
- Pal exact set, 7/7: pal_decode/encode_buffer, pal_decode/encode_scratch_size, PalDecoderFetchStream, PalEncoderAppendStream, PalEncoderFlush [SYMBOL]
- Pal tables, 4/4: rep_distance @0x7b46c sz16; rep_distance4 @0x7b47c sz16; rep_distance8 @0x7b48c sz52; maxDistance @0x7b4c0 sz72(upper) [SYMBOL]
- positive control _compression_decode_buffer: 1 [SYMBOL]
- Msh needle: 0. mesh needle: 0. cosmix_: 10. cosl_: 11 [SYMBOL]
- PAC insns: 0 [MEASURED]
- size -m: __text 371132, __const 485569, __cstring 311. No __AUTH_CONST (sim). F1 PASS, F2 N/A-sim shape [MEASURED]
- copy: libcompression-ios265-sim.dylib (hash matches src) [MEASURED]

## T-2 — iOS 27.0 arm64e libcompression via RestoreRamDisk (Erase) — ACQUIRED PASS

- IPSW: iPhone17,1_27.0_24A437_Restore.ipsw. URL https://updates.cdn-apple.com/2026FallFCS/16584c22-bd85-424c-a45d-5aa78098db98/iPhone17,1_27.0_24A437_Restore.ipsw [MEASURED]
- IPSW HEAD: 200, 12314674355 B (~11.5 GiB), Last-Modified 2026-09-10, x-amz-meta-digest-sha256 46cbd33a031baf4ec184d56384d92c3cc57740e5a90706090cf5fdea2999f941 [MEASURED]
- latest remote: version 27.0, build 24A9437. This IPSW build 24A437 (device d93ap) [MEASURED]
- method: remote range-extract (NOT full 12 GB download). BuildManifest+Restore plists, then rdisk Erase DMG, then IM4P payload strip, then raw-APFS mount [MEASURED]
- BuildManifest: 3 identities. RestoreRamDisk Erase->043-69915-777.dmg; Upgrade->043-69093-771.dmg; Cryptex1,AppOS->043-69297-786.dmg [MEASURED]
- DMG file: 043-69915-777.dmg, 243269659 B, sha256 ca699f3dff75c0e7e0917abe477774a15bbe252a6c74d37106d8c669f24bbcb7 [MEASURED]
- DMG is IM4P (Tag IM4P, Type rdsk, V0, Data 243269632 B), NOT UDIF — direct hdiutil attach FAILS "image not recognized" (2 attempts: IM4P + raw APFS) [MEASURED]
- payload: 043-69915-777.rdsk.bin, 243269632 B, sha256 54250def83e624d3da7a04bd1ea37cedd9236a4b7c75a2e3abd8dc0ef048c069, APFS blocksize 4096, NXSB @0x20 [MEASURED]
- mount: hdiutil CRawDiskImage nomount -> /dev/disk10 + /dev/disk11(s1 APFS); diskutil mount -readonly ok, vol "ramdisk"; /usr/lib/libcompression.dylib present [MEASURED]
- unmount: disk11s1 unmounted, disk10 ejected (disk11 went with it), mountpoint removed, diskutil clean (0) [MEASURED]
- src: <ramdisk>/usr/lib/libcompression.dylib
- 1033296 B — EXACT match to 03 §2.6 LZRAVEN precedent size (different build) [MEASURED]
- sha256 2067ae854638ffee10f93b43da255836bdf7d3d61af858b2407b2339c750d62e (differs from precedent 1bc1e8a0… — different build, expected) [MEASURED]
- file: Mach-O 64-bit dynamically linked shared library arm64e. lipo: arm64e [MEASURED]
- nm -a: 729. types: 500 t, 118 s, 54 T, 5 d [MEASURED]
- Msh exact set, 7/7: msh_decode/encode_buffer, msh_decode/encode_scratch_size, MshDecoderFetchStream, MshEncoderAppendStream, MshEncoderFlush [SYMBOL]
- Msh tables, 4/4: rep_distance @0x655bc sz16; rep_distance4 @0x655cc sz16; rep_distance8 @0x655dc sz52; maxDistance @0x65610 sz28(upper) [SYMBOL]
- positive control: 1. Pal needle: 0 (clean rename, no survivors). mesh needle: 0. cosmix_: 10. cosl_: 11 (same counts as 26.5) [SYMBOL]
- PAC insns: 423 (nonzero expected here) [MEASURED]
- size -m: __text 413196, __const 487057, __cstring 748, __AUTH_CONST 4704 present, __auth_stubs 784 [MEASURED]
- dyld_info fixups: 638 lines, rebases to plausible in-image addrs. F1 PASS, F2 PASS [MEASURED]
- vtool: platform IOS, minos 27.0, sdk 27.0, LD 27037.1, source 212.0.1 [MEASURED]
- copy: libcompression-ios270-a64e.dylib (hash matches src) [MEASURED]
- §2.5 gate adapted for arm64e: 1 arch arm64e PASS, 2 syms 729 PASS, 3 Msh 7/7 PASS, 4 tables 4/4 PASS, 5 posctl 1 PASS, 6 PAC 423 nonzero PASS, 7 provenance recorded PASS. R3.9 satisfied.

## NEGATIVES (non-fires with values)

- N1 iOS 27.0 sim standalone libcompression: ABSENT. find -L over 27.0.simruntime -name 'libcompression*' = 0 hits. /usr/lib = 46 entries, 38 .dylib, has dyld_sim, no libcompression. Codec lives in dyld_sim_shared_cache_arm64 (+.01/.atlas/.map) under System/Library/Caches/com.apple.dyld. 26.5 /usr/lib = 156 entries, 149 .dylib WITH standalone. Layout changed 26.5->27.0 sim [MEASURED]. Consequence [INFERRED strong]: target-1-standalone route does not exist on this box; T-2 ramdisk is the only standalone 27.0 file.
- N2 27.0 simruntime installed: YES, iOS 27.0 (24A434) Ready, cryptex-mounted + iOS 26.5 (23F77) Ready. 03 §2.5 assumed 27.0 runtime missing — stale, no download needed/possible for standalone [MEASURED]
- N3 full IPSW download: NOT performed (12.3 GB unnecessary; range-extract yielded identical DMG bytes path) [MEASURED]
- N4 Upgrade-variant ramdisk 043-69093-771.dmg (245 MB): NOT fetched. Erase only [MEASURED]
- N5 host cache as target: NOT used (R3.7). F3 values: 82 entries, 81 prefix matches, 7 new-suffix files, 0 symbols files, 2.3G [MEASURED]
- N6 ipsw extract --dmg value: help lists (app,sys,fs,exc,rdisk) — 03's "ramdisk" literal untested; "rdisk"+--ident Erase WORKS [MEASURED]
- N7 hdiutil plain attach of IM4P-wrapped DMG: FAILS. CRawDiskImage+diskutil mount: WORKS [MEASURED]
- N8 dynamic two-build validation (R3.41 encode/decode probes): NOT run — static cross-check only, follow-on [MEASURED]

## Files in this dir

- libcompression-ios265-sim.dylib, libcompression-ios270-a64e.dylib (Apple bytes, DO NOT commit per R3.50)
- data-syms-265.txt (105), data-syms-270a64e.txt (123), table-inventory-*.txt, table_sizes.py
- ipsw-manifest/24A437__iPhone17,1/{BuildManifest.plist,Restore.plist,RestoreVersion.plist}
- ipsw-rd/24A437__iPhone17,1/{043-69915-777.dmg,Firmware/043-69915-777.dmg.trustcache,043-69915-777.rdsk.bin}
- TARGETS.md (this), CROSSCHECK-ARM64E.md
