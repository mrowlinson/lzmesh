# XBLD3 LEGS — discovery record (checkpoint 1)

## L0 host27
- macOS 27.0 build 26A428, arm64. Xcode 27.0 27A266a.
- /usr/lib/libcompression.dylib absent (shared-cache only, expected per 03§2.3).
- Route: host-built harness, clang -lcompression (SDK stub), run native.
- Status: TO-TEST (functional smoke next).

## L1 sim27 (brief says B270; on-disk is 24A434)
- Runtime: iOS 27.0 (24A434), cryptex mount:
  /private/var/run/com.apple.security.cryptexd/mnt/com.apple.iPhoneOS.SimulatorRuntime-v24.1.434.0.OkI0pG/Library/Developer/CoreSimulator/Profiles/Runtimes/iOS 27.0.simruntime
- NOTE: brief leg name sim27-B270 not matched by any UDID/build on disk. Using iOS27.0-24A434 as L1. Recorded as deviation; verdicts tag holds-host/sim27-24A434.
- NO standalone libcompression.dylib in RuntimeRoot/usr/lib (46 files only, no compress*).
- Cache: RuntimeRoot/System/Library/Caches/com.apple.dyld/dyld_sim_shared_cache_arm64 (2043297792 B) + .01 (1786019840 B) + .atlas + .map.
- Devices 27.0 (all Shutdown): iPhone 18 Pro CE3B62CC-C15E-412F-BD05-8CDF7FAB5FD9; iPhone 18 Pro Max 86666933-EFF0-4EF1-93FD-A81BDD4F1E2A.
- Route primary: sim-built harness + `xcrun simctl spawn` on booted 27.0 device (03 §7.7 approach 2). Device: use existing Shutdown iPhone 18 Pro Max; boot→spawn→shutdown. Never touch Booted 26.5 device (protected).
- Route secondary (static only): ipsw dyld macho --extract libcompression → nm Msh needles + F1/F2 checks. Attempt once; host-side dlopen of extracted sim dylib unlikely (platform LC) — record result either way.

## L2 Pal26.5-sim
- Path: /Library/Developer/CoreSimulator/Volumes/iOS_23F77/.../iOS 26.5.simruntime/Contents/Resources/RuntimeRoot/usr/lib/libcompression.dylib
- file: Mach-O 64-bit dynamically linked shared library arm64. size 961088 B. sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e.
- nm -a | wc -l: 621 (F1 PASS, ~621 expected).
- Pal needles: _PalDecoderFetchStream, _PalEncoderAppendStream, _PalEncoderFlush, _pal_decode_buffer, _pal_decode_scratch_size, _pal_encode_buffer, _pal_encode_scratch_size + mangled __ZL14PalCopyFirst16Phj.rep_distance{,4,8} + __ZL14PalFilterMatchjj.maxDistance. All present.
- Positive control _compression_decode_buffer: 1 (PASS).
- size -m: __text 371132, __const 485569, __cstring 311 — matches 03 appendix exactly.
- Route primary: host-side dlopen absolute path. Fallback: simctl spawn on a Shutdown 26.5 device (never the Booted iPhone 17 Pro 7AF381E4).

## Forbidden-contact log
- Zero. Reads so far: KICKOFF + 03(full) + 02(1-1001) + 10(one window 133-298) + GAPTABLE + own files. No grep/rg/search on LZMESH docs. No 2nd window on docs/10.
