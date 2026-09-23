# XBUILD3 — cross-build verifier (E00 + tie L1/L5 + E09 bound + scratch)
Style: terse fragments. 11/11 cells SAME across 3 builds. 0 DIFF.
Date: 2026-09-16. Operator: cleanroom-re xbuild3. No commits.

## Builds (own acquisition, no sibling bytes read)
- HOST macOS 27.0 26A428 (arm64e dyld cache). No /usr/lib/libcompression file (cache-only).
  Route: xharness3-host LINKED -lcompression. Cache touched by design (host cells only).
- B265 iOS 26.5 sim 23F77 (Pal generation):
  src /Library/Developer/CoreSimulator/Volumes/iOS_23F77/.../iOS 26.5.simruntime/.../RuntimeRoot/usr/lib/libcompression.dylib
  961088 B, sha256 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e (src = own copy).
  arm64, nm 621, Pal 4/4, Msh 0, control _compression_decode_buffer 1.
  __text 371132 __const 485569 __cstring 311. UUID FB37CBA8-EE5B-3937-91D0-6CB3112F7D7F (DYLD_PRINT_LIBRARIES).
- B270 iOS 27.0 sim 24A434 (Msh generation): NO standalone dylib. Cache only:
  dyld_sim_shared_cache_arm64 2043297792 B sha 261b3c34a02657479cb77e0b87ec4b93dc1c20c4a7325b6ab7b2e8370947a0ef;
  .01 1786019840 B sha b3751143a1b94e2f6798adf77bcd2c7c24755f3e9ef4aa83c2f6ce376f646396.
  ipsw 3.1.666: libcompression in-cache, 658 syms, Msh 7 funcs
  (_msh_decode_scratch_size/_msh_decode_buffer/_MshDecoderFetchStream/_msh_encode_scratch_size/_msh_encode_buffer/_MshEncoderFlush/_MshEncoderAppendStream)
  + 4 tables rep_distance 0x25d30033c /4 34c /8 35c /maxDistance 3a4, control 1, Pal 0.
  UUID C189795A-010B-3A19-A300-E1925AA9F62D. Tested via cache path under root.
- Route: own xharness3-sim (IOSSIMULATOR SDK 27.0, minos 16.0, NO_LINKED, dlopen+dlsym 4 syms)
  + DYLD_ROOT_PATH per root + dlopen explicit /usr/lib/libcompression.dylib.
  DYLD_PRINT_LIBRARIES: all images from sim root each cell. Host cache untouched sim cells.
- xharness3.c own from scratch (no XBUILD sources read; recipe shape only from XBUILD.md).

## Inputs (own, deterministic; vec/MANIFEST.txt)
- a_text100 100B sha 3b12442e5c390ae39ba6aadc77ea9e44c56c9d496a1e9e055bfd5721724a10b9
- a_zeros64k 65536B sha de2f256064a0af797747c2b97505dc0b9f3df0de4f489eac731c23ae9ca9cc31
- a_rand4k 4096B sha 76c97ff8110c3b34a8b91fb5ab86dc9d00bb64b59186b156dd70a9a7bbbdc2ab (Random(1234))
- b_tie 5120B sha f6c891f716c066b1e8154a60805073c1adca30eb0a95a3bb5e0aa1d56b788470
  (0123x256 + 4567x256 + 89ABx256 + CDEFx256 + 0123x256; 4 distinct periods + final repeats first)
- c_L3d4095_WITH 4098B sha 4b70cb70cabbb53868da0bfebb1dd6f8a364fe837208feae9170d30a6b73e5b3 (Random(4095) + pre[0:3])
- c_L3d4095_WITHOUT 4098B sha 0993d047ee18eed9585a6c3b0e19b1a84d34b39e137e634249df025f661b34e3
- c_L3d4096_WITH 4099B sha 72e810b1bc0d48f7b9ff64f827d2a038a3bec5bbf53f5b6ecc4c994d5d3f246c (Random(4096) + pre[0:3])
- c_L3d4096_WITHOUT 4099B sha bb9803b961f401ece101a10b3259f2d8a0e5c4d0c7193d8249ddd359ca2b9981

## Battery (n + full sha identical all 3 builds unless noted; cmp byte-identical; det-ok + rt-ok every cell)
### (a) E00 literals-only x3 — SAME x3
- a_text100_E00: 106B sha e9bb578dbc8b6f4a92ba9e60e7630739b3bf1353fda7a57031d5e4f95656b8ba SAME.
  raw single (00 64..). Matches XBUILD E00/text100 n+sha exactly (independent input rebuild).
- a_zeros64k_E00: 79B sha 8a649a08b4fa1ed299e074b1542f8a3df65d0baadcac0556e43aae13ddbb8eef SAME.
  compressed (head 01 01 40 00 00 10 00 10 00 00 c0 ff fd 3f 00 00). E00 REPEATs zeros.
- a_rand4k_E00: 4102B sha 5f7e117f4bafe865bf3c56da4e4def94b82d1d066d2a299aab8266802ff7cb16 SAME. raw (in+6).

### (b) tie L1 vs L5 — SAME x2 (L1 != L5 by 1B, same split all builds)
- b_tie_E01: 78B sha ccbf3d70517d255909be7e245f57a0bfb38a39d6b838ac3dcaea0ea2cbc0cf4d SAME.
- b_tie_E05: 77B sha c10c4c636623d4a006af5afa0212e9994a482ddaf6a233283184651547e2af3f SAME.
  Lazy saves 1B vs fast on tie input, identically on all 3 builds.

### (c) E09 bound L3/d4095 + L3/d4096 — SAME x6 cells, verdict SKIP x2 distances x3 builds
Rule: SKIP iff E09(WITH) bytes == E00(WITH); TAKE iff len(E09)<len(E00); else PARSE-DIFF.
- d4095: E09_WITH 4104B sha c137a5c6fc87ce1acfd51f22b5d1a48c96ec4700026574b766f0c6a5cf9ccfd7 SAME;
  E09_WITHOUT 4104B sha 08531079dae7ef7cf2857a3335c21dc9c3374065caf25ace78363f1d9e72d271 SAME;
  E00_WITH 4104B sha c137a5c6...ccfd7 SAME (= E09_WITH bytes). Verdict host/265/270: SKIP raw=True.
- d4096: E09_WITH 4105B sha 03243f52d22cb08ebff47ab1186f7d9cda0232240ca1d7d042fe06af2b5e4d5c SAME;
  E09_WITHOUT 4105B sha b8ae1570b14ce20f4f9c225af7ce2c37ba44b49be30e85064879a6af3d74f0e0 SAME;
  E00_WITH 4105B sha 03243f52d22cb08ebff47ab1186f7d9cda0232240ca1d7d042fe06af2b5e4d5c SAME (= E09_WITH). Verdict: SKIP raw=True.
  L3 taken nowhere at E09 (consistent with encoder min-useful 9; S3.9.c). No TAKE/SKIP split at 4095/4096.

### (d) scratch E00/E09 — SAME
- E00: dec 65536 enc 323468 (host = 265 = 270).
- E09: dec 65536 enc 8728460 (host = 265 = 270).
- (smoke E05: dec 65536 enc 1388428 all 3.)

## Files
- XBUILD3.md, CHECKPOINT.md, CHECKPOINT2.md, RESULTS.txt (11 rows), log-host.txt, log-265.txt, log-270.txt (15 RESULT each),
  vec/MANIFEST.txt + vec/*.bin (8), out/{host,sim265,sim270}/*.bin (.det2 + .dec included),
  xharness3.c, xharness3-host, xharness3-sim, run.py, libcompression-sim265-own.dylib (provenance record; route dlopens root path).

## Unresolved
- U1: E09 L3 bound not bracketed: both distances SKIP-raw. TAKE/SKIP edge (if any) needs longer match (L>=9) distance sweep, not L3.
- U2: tie input shows L1/L5 1B split but mechanism not isolated (any-tie construction, not minimal pair; no token-walk attribution).
- U3: E00 zeros79B block structure not walked (multi-block likely; SAME observed, fields unparsed).
- U4: B270 symbol count via ipsw cache view 658 vs XBUILD extracted-image 654; views differ, both Msh-positive. No extracted copy made (route needs none).
- U5: single-input tie + single-seed randoms; broader corpora (E09 table parity incl. Huffman tables) still open.
