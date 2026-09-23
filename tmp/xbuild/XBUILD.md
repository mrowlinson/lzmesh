# XBUILD — cross-build verifier (2nd/3rd Apple builds)
Style: terse fragments. 68/68 SAME. 0 DIFF.
Date: 2026-09-16. Operator: cleanroom-re xbuild. No commits.

## Builds (own acquisition)
- B265 iOS 26.5 sim (23F77, Pal generation):
  src `/Library/Developer/CoreSimulator/Volumes/iOS_23F77/.../iOS 26.5.simruntime/Contents/Resources/RuntimeRoot/usr/lib/libcompression.dylib`
  bytes 961088, sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e,
  arm64, nm 621, pal_decode/encode YES, Msh 0, control _compression_decode_buffer 1.
  Tested file: tmp copy, sha identical, UUID FB37CBA8-EE5B-3937-91D0-6CB3112F7D7F.
- B270 iOS 27.0 sim (24A434, Msh generation):
  NO standalone dylib in 27.0 RuntimeRoot (only dyld_sim_shared_cache).
  src cache `.../iOS 27.0.simruntime/.../RuntimeRoot/System/Library/Caches/com.apple.dyld/dyld_sim_shared_cache_arm64`
  cache sha256 261b3c34a02657479cb77e0b87ec4b93dc1c20c4a7325b6ab7b2e8370947a0ef (2043297792 B)
  `.01` sha256 b3751143a1b94e2f6798adf77bcd2c7c24755f3e9ef4aa83c2f6ce376f646396 (1786019840 B).
  ipsw 3.1.666 extracted image: 6377472 B, sha256 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3,
  arm64, nm 654, msh_decode/encode YES, Msh tables 0x25d30033c/34c/35c/3a4, control 1.
  Tested bytes: sim-cache image via explicit path /usr/lib/libcompression.dylib under 27.0 root,
  UUID C189795A-010B-3A19-A300-E1925AA9F62D. Extracted file NOT loadable (__DATA_CONST SG_READ_ONLY).
- Route: own sim-platform harness (xharness-sim, IOSSIMULATOR SDK 27.0) + DYLD_ROOT_PATH per build
  + dlopen explicit path + dlsym 4 entry points. Deps resolve inside each root (DYLD_PRINT_LIBRARIES).
  Host cache never touched. Own sha256 validated vs shasum (exact).
- Host baseline: CONSISTENCY heads only (no host-cache execution per brief).

## Smoke (pre-battery)
- A*100 E05: B265 23B sha 6f123198315fb3fe3e5ed8e04b06f0c21437d9c098a29bd1bbeba19028575fea;
  B270 same 23B same sha; bytes `01 64000000 0c00 0c00 41 07 5a 4900 0100 0100 0100 0000 ff`
  = host baseline vector byte-identical.

## Battery verdicts (SAME = matches prior-art host verdict)
### (a) Kraft-1024 gate — SAME both builds
- a_k2_11 (main lens {41:1,42:1} Kraft 1024): 265 ret34 sha32c6f861 exact+big; 270 ret34 same. ACCEPT.
- a_k2_12 (main {41:1,42:2} Kraft 768, meta Kraft 1024 valid): 265 ret0; 270 ret0. REJECT.
- a_k1_1 (main {41:1} Kraft 512): 265 ret0; 270 ret0. REJECT.
- Geometry (own forge): bo11 fo32 ib4 lanes [9,1,1,1,1,1,1,1], blk 43B.

### (b) copy semantics — SAME both builds
- b_d1l64 (rep0 d1 L64 overlap): 265 ret65 sha83620394 exact+big; 270 same. ACCEPT.
- b_d8l16 (new d8 L16, sym 0x07): 265 ret24 sha209e5777; 270 same. ACCEPT.
- b_d103 (new d103, sym 0x1e sb3 suf5 from lanes, RAW mode): 265 ret135 sha6c39d4a8; 270 same. ACCEPT.

### (c) encoder cliff text100 E05 — SAME both builds
- Input c_text100 100B sha 3b12442e5c390ae39ba6aadc77ea9e44c56c9d496a1e9e055bfd5721724a10b9
  ("Pack my box with five dozen liquor jugs! " x3 [:100]).
- 265: ample need=70 sha8bcb6e95; cap70 -> 70; cap69 -> 0.
- 270: ample need=70 sha8bcb6e95; cap70 -> 70; cap69 -> 0.

### (d) bothesc order — SAME both builds
- d_050c ([05,0c] lit-first): 265 ret30 sha27053a17 exact+big; 270 same. ACCEPT.
- d_0c05 ([0c,05] swapped, run 15 > avail): 265 ret0; 270 ret0. REJECT.

### (e) lit_run nogate — SAME both builds
- e_r2 (run 2 short): 265 ret22 sha5db55c1c; 270 same. ACCEPT.
- e_r40 (run 40 escape): 265 ret60 sha9c0ff58f; 270 same. ACCEPT.

### (f) level census text100 — SAME both builds, IDENTICAL across builds
- 265: E00 n=106 sha e9bb578dbc8b6f4a92ba9e60e7630739b3bf1353fda7a57031d5e4f95656b8ba rt-ok det-ok;
  E01/E05/E09 n=70 sha 8bcb6e95b5cea48ce24c14ea59070311288ec74b11c2cade8beb8f32b167d8c4 rt-ok det-ok.
- 270: identical n + sha all 4 selectors, rt-ok det-ok.
- 265v270 byte-compare: E00 SAME (106B), E01 SAME (70B), E05 SAME (70B), E09 SAME (70B).
- All of E00/E01/E05 valid on BOTH builds (encode>0 + E05-decode roundtrip + determinism).

### (g) scratch sizes — SAME both builds (= host values)
- 265: dec E00/E01/E05/E09 65536 x4; enc 323468/1372044/1388428/8728460.
- 270: dec 65536 x4; enc 323468/1372044/1388428/8728460.

## Files
- log-265.txt (40 RESULT), log-270.txt (40 RESULT), RESULTS.txt (68 rows), vec/MANIFEST.txt,
  vec/*.bin (11) + vec/*.expected (7), xharness.c, xharness-sim, forge.py, run.py,
  libcompression-sim265.dylib, libcompression-sim270.dylib (record only, unloadable), CHECKPOINT.md.

## Unresolved
- U1: B270 tested via sim-cache bytes (no standalone exists); extracted copy unloadable (ipsw
  __DATA_CONST SG_READ_ONLY artifact). Cache-file + extracted-image shas recorded. No evidence of
  cache-vs-standalone divergence; route limitation noted.
- U2: host build never directly executed (brief forbade host cache); host baseline = CONSISTENCY heads.
- U3: reject cells return 0 without reason; Kraft attribution rests on geometry-valid + meta-valid +
  single-field-difference design (strong but indirect).
- U4: E00 text100 -> 106B single raw both builds (level-0 coded nothing here); observed, same, unexplained.
- U5: E01=E05=E09 byte-identical (70B) on text100 both builds; level split needs larger/match-rich input.
- U6: single-build caveat now closed for THESE 7 cells on 3 builds (host baseline + 2 sims); other
  verdicts (ib tails, batch, table-max-10, caps, hash, window>16M) still single-build.
