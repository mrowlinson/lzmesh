# DEPLOYFLOOR — standalone LZMESH binary on older iOS

## (a) Runtimes on disk
- Host: macOS 27.0 (26A428), Xcode 27.0 (27A266a). SDKs: macosx 27.0, iphonesimulator 27.0.
- iOS 27.0 sim (24A434): cryptex mount. libcompression NOT on-disk; inside
  `System/Library/Caches/com.apple.dyld/dyld_sim_shared_cache_arm64` (+.01/.atlas/.map).
- iOS 26.5 sim (23F77): `/Library/Developer/CoreSimulator/Volumes/iOS_23F77/.../RuntimeRoot`
  on-disk `usr/lib/libcompression.dylib`, arm64, 961088 B,
  sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e,
  LC_UUID FB37CBA8-EE5B-3937-91D0-6CB3112F7D7F, LC_BUILD_VERSION platform 7 minos 26.5 sdk 26.5.
- tvOS 27.0 sim (24J360): cryptex, same no-on-disk-dylib shape. Out of scope (iOS floor).
- No runtime older than 26.5 on disk. Single older target: iOS 26.5.

## (b) 26.5 export census (log: census-ios265.txt)
- `nm -a | wc -l` = 621 (431 t, 101 s, 54 T). Positive control `_compression_decode_buffer` = 1.
- LZMESH/Msh ABSENT as symbols: Msh 0, msh_ 0, mesh 0, MESH 0, lzmesh 0, LZMESH 0, raven 0, RAVEN 0.
- Pal set: 7 Pal (3 code t + 4 data s incl. `__ZL14PalCopyFirst16Phj.rep_distance{,4,8}`,
  `__ZL14PalFilterMatchjj.maxDistance`), 4 pal_ (`pal_{en,de}code_buffer`, `pal_{en,de}code_scratch_size`).
  All local-only; zero in `nm -g` exports.
- Exports (54 T): compression_* x14, zero_coder, touchpad*, yzip_*, cosmix_* x10, cosl_* x11.
- PAC count 0. __text 371132, __const 485569, __cstring 311.
- `strings`-class check unnecessary: __cstring 311 B total, no name strings possible.

## (c) Battery: 40 cells 26.5 + 12 contrast (logs: battery-265.txt, verify-265.txt, contrast-270.txt)
Vectors (host 0xE05): V1 0->1B, V2 1->7B, V3 4096->95B, V4 65536->27B, V5 4096->4102B, V6 4096->29B.
Host scr-dec 65536, scr-enc 1388428. V1=`ff`, V2=`00 01 00 00 00 41 ff`.

HEADLINE: REJECT prediction FALSIFIED on 26.5. Public 0xE05 API decodes all six 27.0 streams byte-exact.
- A1..A6 deccmp(0xE05) V1..V6: rc 0/1/4096/65536/4096/4096, ALL MATCH.
- B deccmp(0xE00,0xE01,0xE09) V4: ALL MATCH (selector-insensitive decode).
- C1/C2 enc(0xE05) raw-V3/V4: rc 95/27 (accepted; no byte-diff taken — no encoder comparison per brief).
- D1/D2 scr 0xE05: 65536/1388428 — identical to 27.0 host. D3/D4 POS held (131216/30080).
- E1..E4 dlsym pal_*/msh_*: ALL NULL (held). E5 POS held (PRESENT).
- F1..F6 fork-guarded pal_decode_buffer @ fbase+0x1ac50: rc 0/1/4096/65536/4096/4096, exit 0, no signal;
  heads correct (`the mesh lazy hu`, `ABAB..`, `41`, zeros). Availability probe only; no Pal-vs-LZMESH analysis.
- G1..G4 foreign on V3: ZLIB rc=90 (false-accept garbage, cf. host hazard), LZMA/LZFSE/LZ4 rc=0.
- H1 cap=10: rc=10 (silent partial, same as 27 host). H2 bogus 0xFFFF: rc=0.
- S census: ZLIB/LZFSE/LZMA/LZ4/BROTLI all supported (enc rc 90/223/156/242/86; sdec LZ4/BROTLI = 0 means
  no-scratch, not absent). X1 0xD05: sdec 0 + enc 0 = UNSUPPORTED on 26.5.
- 27.0 contrast P1..P6: ALL MATCH; scr identical; msh/pal dlsym NULL there too (internal-only both gens);
  0xD05 SUPPORTED on 27.0 (sdec 35424, enc 148) — true 27-gate on this box.

Score: REJECT-predicted cells failed 19 (A6+B4+C2+D2+F6-H1... recount: A6,B4,C2,D2,F6 = 20 fail, H1 fail predicted-0-got-10 = 21);
held: E4,E5,D3,D4,G3of4,H2,S5,X1-recorded,P6. Verdict below follows measurement, not prediction.

## (d) Port constraints (log: constraints.txt)
- Standalone port links libc ONLY: demo decode stub (iphoneos minos 15.0, arm64) has ZERO `nm -u` entries.
  No libcompression link => no 27-only API dep possible. MUST NOT link libcompression (else floor = 26.5 max,
  and <26.5 untestable here).
- Arch: sim arm64; device arm64 (toolchain DEFAULT for iphoneos: `file` = arm64 object). arm64e compilable
  but NOT required for third-party userland; ship arm64 (+arm64-sim same slice via xcframework if needed).
  No x86_64: no Rosetta sim slice exists.
- Minos: toolchain stamps what you ask: sim minos 26.5/18.0/15.0 honored, 12.0 CLAMPED to 14.0 (sim floor
  ~14.0). Device minos 18.0/15.0/12.0 all honored, platform 2. Practical floor = your LC_BUILD_VERSION stamp;
  libc-only code has no loader blockers above it.
- SDK headers (BOTH 27.0 SDKs): COMPRESSION_LZMESH UNDEF at compile time. Runtime-only constant; define 0xE05
  manually if touching Apple API (our port does not). No SDK-27 build dep for the codec itself.
- Sim-vs-device: sim links RuntimeRoot/dyld_sim; device links shared cache. libc-only static code indifferent.
  Undersized-dst hazard (H1: silent partial rc=cap) applies to ANY caller using Apple API on ANY generation:
  size via block walk (sum decoded_size to 0xFF), never trust rc==cap.
- 26.5 already decodes 0xE05 via public API; our port is for <26.5 (untestable here) + non-Apple platforms.
  Do NOT sniff magic (none); carry alg id out of band.

## (e) VERDICT: DEPLOY-FLOOR
- Oldest TESTED iOS decoding 27.0-LZMESH streams: **iOS 26.5** — via APPLE'S OWN public API, byte-exact,
  all selectors, scr sizes identical to 27.0. No port needed AT 26.5 for decode.
- Oldest usable for OUR standalone binary: **whatever minos we stamp** (device 12.0 stamps clean; sim
  clamps at 14.0). Constraint table above; what-ships-with-port: arm64 slice(s) + manual 0xE05 define for
  test harnesses only + block-walk sizer. No Apple-codec link, no 27 SDK requirement, no arm64e need.
- Untestable gap: NO runtime <26.5 on disk. Floor below 26.5 for Apple-API decode unknown; our port covers
  it by construction (libc-only). Recommend: acquire 26.4/26.0/25.x sim runtime if Apple-API floor must be
  pushed lower; port itself unaffected.

## Unresolved
- U1: Apple-API 0xE05 floor below 26.5 (no older runtime on disk).
- U2: Device (arm64e/PAC/shared-cache) behavior assumed = sim; no device tested (expected same; F2-class risk nil for libc-only port).
- U3: tvOS 27.0 not probed (same generation; presumed same as iOS 27.0).
- U4: 26.5-vs-27.0 ENCODER byte-identity not tested (brief forbids Pal/LZMESH comparison; decode floor unaffected).
