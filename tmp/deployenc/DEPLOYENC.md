# DEPLOYENC — 26.5 0xE05 encode side

## (a) Existence: YES, ships on 26.5
- Export? No direct. 26.5 dylib 961088B sha5b66dd28…f7d54e, nm-a 621 (431t 101s 54T), posctrl compression_decode_buffer=1. Pal 7 (3t: PalDecoderFetchStream PalEncoderFlush PalEncoderAppendStream; 4s: rep_distance rep_distance4 rep_distance8 maxDistance) + pal_ 4t (pal_encode/decode_buffer/scratch_size), all local-only, zero in nm-g. Msh/msh_ 0. Exports 54T: compression_* x14 + zero/touchpad/yzip/cosmix/cosl. PAC 0. __text 371132 __const 485569 __cstring 311. LC_BUILD_VERSION IOSSIMULATOR minos 26.5 sdk 26.5. Log: census265.txt + nm265.txt.
- dlsym RTLD_DEFAULT all three runtimes: compression_decode_buffer PRESENT; pal_decode/encode_buffer NULL; msh_decode/encode_buffer NULL. Internal-only both gens. Logs: host-dlsym.txt sim265-dlsym.txt sim270-dlsym.txt.
- Selector scr (sdec/senc). 26.5 sim == 27.0 host == 27.0 sim on EXX, D05 gates 27:
  - 0xE05 65536/1388428 all three. 0xE00 65536/323468 all three. 0xE01 65536/1372044 all three. 0xE09 65536/8728460 all three.
  - 0xD05 26.5 0/0; host 35424/10907568; sim270 35424/10907568. 0xFFFF 0/0 all.
  - Logs: host-scr.txt sim265-scr.txt sim270-scr.txt.
- Attempt encodes 26.5 (rc = bytes, 0 = unsupported): E05 r1 rc7, r0 rc1, r22 rc23, r4k_ab rc29, r1m_mixed rc300495, r1m_rand rc1048582. E00 r4k_ab rc561, r64k_text rc33679. E01/E09 r4k_ab rc29/29, r64k_text rc85/85. D05 r1 rc0. FFFF r1 rc0. Host neg: D05 r1 rc17 (supported), FFFF rc0. Logs: sim265-enc-smoke.txt sim265-enc-all.txt sim265-enc-sel.txt sim265-enc-1m.txt host-enc-neg.txt host-enc-all.txt host-enc-sel.txt.

## (b) Battery 48 cells (PREDICTIONS.md committed pre-run, all held)
- Raws 14 (own): r0 0B, r1 1B, r2 2B, r21 21B, r22 22B, r64 64B, r4k_ab/r4k_zero/r4k_rand 4096B, r64k_a/r64k_text 65536B, r256k_text 262144B, r1m_rand 1048576B urandom, r1m_mixed 780000B mixed. Log: vectors.txt + artifacts.txt.
- E E05-bytes 265-vs-host (12): ALL MATCH. Sizes: 1,7,8,27,23,23,29,27,289,27,85,85. Heads e.g. r1 `00 01 00 00 00 41 ff`, r0 `ff`, r22 `01 16 00 00 00 0c 00 0c 00 41 07 0c…`, r4k_ab 29B `01 00 10 00 00 12 00 12 00…`. Log: battery-E-cmp.txt + host-enc-all.txt + sim265-enc-all.txt.
- S selector-bytes 265-vs-host (6): ALL MATCH. r4k_ab E00 561B, E01 29B, E09 29B; r64k_text E00 33679B, E01 85B, E09 85B. Monotonic E00>E01/E05/E09 both gens. Log: battery-S-cmp.txt + host-enc-sel.txt + sim265-enc-sel.txt.
- Within-host levels (sanity): r64k_text E05-vs-E09 MATCH 85B; E05-vs-E01 DIFF @5 (13 vs 11, bitstream_offset); r4k_ab E05-vs-E01 MATCH 29B. Levels differ as designed; per-level cross-gen identical. Log: battery-host-sel-cmp.txt.
- X cross-decode + MOK (24): ALL MATCH. X-HD host-dec(265) 11 MATCH + r0 vacuous rc0; X-SD 265-dec(host) 11 MATCH + r0 vacuous rc0. rc == raw len every cell (1,2,21,22,64,4096×3,65536×2,262144). Heads e.g. `41`, `41 42`, `the mesh lazy…`. Log: battery-XHD.txt battery-XSD-raw.txt battery-XSD-cmp.txt.
- N negatives (6): N01 265-D05-enc rc0 held. N02 host-D05-enc rc17 held. N03 265-FFFF rc0 held. N04 host-FFFF rc0 held. N05 265-D05-scr 0/0 held. N06 host-D05-scr 35424/10907568 held. Logs: sim265-enc-smoke.txt host-enc-neg.txt sim265-scr.txt host-scr.txt.
- Depth (beyond 48): 1M E 2/2 MATCH (r1m_rand 1048582B whole-input-raw +6; r1m_mixed 300495B 7-block mixed comp116378/raw32768/raw62448/raw62448/comp442037/raw62448/raw1473, walk identical both gens). 1M X 4/4 MATCH/MOK both directions. 270-triple 12/12 MATCH (6 vs host + 6 vs 265: r1 r22 r4k_ab r4k_rand r64k_text r1m_mixed). Determinism host-2x MATCH 85B, 265-2x MATCH 85B. Walks 28/28 valid (total_dec == input, trailing 0). Logs: host-enc-1m.txt sim265-enc-1m.txt battery-XHD-1m.txt battery-XSD-1m.txt sim270-scr.txt sim270-enc.txt sim270-cmp.txt determinism.txt battery-walk.txt.
- Score: 48/48 + depth 30/30. Zero DIFF cross-gen. Zero X FAIL.

## (c) Absence? None. Encode-needs-port? No.
- No missing export blocks encode (generic compression_encode_buffer dispatches 0xE05 on 26.5). No selector gap (all four EXX scr+enc identical to 27.0). No API error beyond rc0 for truly-unsupported (D05/FFFF). Encode port unnecessary at 26.5.

## (d) VERDICT: ENCODE-FLOOR
- 26.5 0xE05 ENCODES, byte-identical to 27.0 on all 20 encode-compare cells (12 E + 6 S + 2 1M) + triple-confirmed (host/macOS27 + sim/iOS27 + sim/iOS26.5) on 6. Cross-decodes both directions 28/28 MOK (24 + 4 1M). No port needed AT 26.5 for encode. Floor = 26.5 for Apple-API encode, same as decode.
- Constraint deltas vs DEPLOYFLOOR:
  - U4 CLOSED: encoder byte-identity now tested — identical, not open.
  - SDK headers: COMPRESSION_LZMESH #ifdef-UNDEF but enum-USABLE (3589) in macosx27.0 + iphonesimulator27.0 (t26.5/t27.0) + iphoneos27.0 (compile-ok). DEPLOYFLOOR "UNDEF" holds for #ifdef only. Manual 0xE05 define unnecessary with 27.0 SDK; needed only with <27 SDK. Port unaffected (libc-only, no Apple API). Log: sdkcheck.txt. Note: encprobe selftest "defined" = own fallback #define, not SDK — sdkcheck.c (no fallback) is the clean test.
  - D05 true 27-gate for encode too (265 scr 0/0 + enc rc0; 27 scr 35424/10907568 + enc rc17). EXX all ship on 265.
  - Block-splitting + raw-fallbacks identical: 7-block mixed + whole-input-raw + single-run-27B all byte-exact cross-gen. Byte-identity achievable at 265 with Apple API.
  - Determinism holds both gens (2x MATCH). Undersized-dst hazard (DEPLOYFLOOR H1) applies to encode callers too via block-walk sizer — unchanged.
  - Below-26.5 Apple-API encode unknown (no older runtime); port covers by construction (libc-only).

## Unresolved
- U1: Apple-API 0xE05 encode floor below 26.5 (no older runtime on disk). Same gap as decode.
- U2: Device (arm64e/PAC/shared-cache) encode assumed = sim; no device tested. Triple-sim/host agreement lowers risk; device still untested.
- U3: tvOS 27.0 encode not probed (same generation; presumed same).
- U4: r4k_rand (period-256) highly compressible (289B), not incompressible — true-random covered by r1m_rand (1048582B raw-fallback) instead. No gap, note for vector reuse.
- U5: enc dst-too-small behavior not probed (harness fixed cap = in+1040). rc0 expected; unmeasured.
