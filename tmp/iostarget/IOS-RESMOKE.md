# IOS-RESMOKE.md — round4 rebuild + re-verify + sim re-smoke

Date: 2026-09-17. Lane: iOS re-smoker (STAGE-6 BUILD).
Prior: `IOS-BUILD.md` (floor 7.0 device + sim x86_64, 4/4 sim smoke).
Code: round4 (MERGE-M14 M1-revert, full-form-only boundary; header + CLI
re-pinned, unit 127/0/4, smoke PASS). No src edits by this lane; build
via `ios/Makefile.ios` only, outputs under `ios/build/`.

## 1. Floor verdict: UNCHANGED — PASS

Device arm64 7.0, sim x86_64 7.0, sim arm64 14.0 (ld-enforced, as before).

`make -f ios/Makefile.ios verify` exit 0. `vtool -show-build`:
device `LC_VERSION_MIN_IPHONEOS 7.0`, sim-x86_64
`LC_VERSION_MIN_IPHONEOS 7.0`, sim-arm64 `LC_BUILD_VERSION
platform IOSSIMULATOR minos 14.0` (same ld floor, no runtime below 14).

## 2. Build

`make -f ios/Makefile.ios clean && make -f ios/Makefile.ios all` exit 0,
zero warnings (`-O2 -std=c11 -Wall -Wextra`), Xcode 27.0 / SDK 27.0.

| Slice | liblzmesh.a (was) | port_cli (was) |
|---|---|---|
| device | 39,800 B (29,744) | 73,560 B (73,120) |
| sim-arm64 | 42,488 B (32,296) | 74,184 B (73,736) |
| sim-x86_64 | 45,328 B (34,976) | 44,768 B (36,152) |

Growth expected: decoder Huffman + suffix/dist/lanes, encoder run/L0
COMP since the prior build.

## 3. Symbols: PASS

- Forbidden grep over `nm -u` of all three CLIs: empty = PASS.
- `otool -L` device CLI: `/usr/lib/libSystem.B.dylib` only.
- 5 public syms (`_lzmesh_encode _lzmesh_decode
  _lzmesh_encode_scratch_size _lzmesh_decode_scratch_size
  _lzmesh_decoded_size`) present in each `.a`.
- Undefined syms device + sim-arm64: identical to prior (16 libc syms
  incl `_bzero` + stack protector + dyld binder, all iOS-2-era).
- DELTA: sim-x86_64 `nm -u` no longer lists `_bzero` (15 entries vs
  prior 16). Still libc-only, still PASS — codegen variance, not new API.

## 4. Smoke: PASS (sim-arm64 CLI on booted iPhone 17 Pro sim 7AF381E4,
iOS 26.5 runtime, ad-hoc-signed copy under `ios/build/resmoke/`,
explicit UDID, shell stdio redirect)

Prior 4/4 reproduced byte-identical:
- 60 B ASCII, e00: ROUNDTRIP-OK (60 -> 66 B, +6 RAW overhead).
- n001000 / n004096 / n032768 vectors, e05: ROUNDTRIP-OK each.
- enc 0 / dec 0, `cmp` identical, stderr silent throughout.

Full-only boundary (round4, M14):
- Valid e00/e01/e05/e09 on 60 B input: enc 0 + dec 0 + ROUNDTRIP-OK
  each (66 B out each).
- Reject matrix, `enc` exit 10 each, zero stdout bytes: bare 0/1/5/9,
  e02, e0f, 100, 1e05, 100e05, ffffffff, -1 (11/11).
- Empty input: e05 enc exit 0; bare 0 enc exit 10.

## 5. Delta vs IOS-BUILD.md

- Floor: none (7.0 / 14.0-ld / 7.0 stamps identical).
- Symbols: PASS both; only change is `_bzero` absent from sim-x86_64
  `nm -u` (libc-only either way).
- Sizes: all artifacts larger (new codec paths); device CLI +440 B.
- Smoke: 4/4 prior cases green plus new full-only boundary matrix
  (4 valid roundtrips, 11 rejects, empty-input pair) — all as specified.
- No physical-device run (none attached); device slice verified
  statically as before.
