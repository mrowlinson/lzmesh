# IOS-BUILD.md — older-iOS target build + verify + smoke

Date: 2026-09-17. Builder lane: iOS-target (STAGE-6 BUILD).
Inputs: `tmp/portrepo/` build files only (Makefile, BUILD.md,
DECISIONS.md, include/, src/, tests/) + SPECFINAL-v2.md deployment
reference. No port-source contact beyond the port repo, no src edits.

## 1. Floor

**Device arm64: iOS 7.0. Sim x86_64: iOS 7.0. Sim arm64: iOS 14.0
(linker-enforced, see below).**

Why 7.0 is the floor and nothing lower is possible:

- The code is pure C11 + libc. Include scan over `src/*.c` +
  `include/*.h`: `stddef, stdint, stdio, stdlib, string, signal` only.
  Apple-API scan (compression_/dispatch_/CommonCrypto/Security/UIKit/
  Foundation/os_/pthread/mach/sys/availability): zero code hits — the
  only matches are the words `compression_encode_buffer` etc. in a
  `lzmesh.h` doc comment describing the API's inspiration. Zero Apple
  frameworks, zero availability-gated calls, so no API raises the
  floor above the toolchain minimum.
- arm64 iOS starts at 7.0 (first 64-bit iPhone OS, iPhone 5s). A lower
  arm64 floor is meaningless — no such runtime ever shipped.
- Empirical probe with Xcode 27.0 / SDK 27.0: full port sources
  (`lzmesh_enc.c`, `lzmesh_dec.c`, `port_cli.c`) compile AND link
  warning-free at `-target arm64-apple-ios` 12.0, 9.0, 8.0, 7.0, and
  `vtool -show-build` shows ld stamps the requested version honestly
  (`LC_VERSION_MIN_IPHONEOS 7.0`, no silent bump).

Spec check: SPECFINAL-v2.md (1145 lines) has **no deployment-target /
minimum-OS section**. Every "floor" hit is a codec-algorithm floor
(S7 encoder floors, S3.9.c economic floors, log2 floors) — nothing
about OS version. The spec imposes no floor above the code's own 7.0.

Sim-arm64 exception: `-target arm64-apple-ios7.0-simulator` builds
clean, but ld stamps `LC_BUILD_VERSION platform IOSSIMULATOR minos
14.0`. That is a platform floor, not a code defect: Apple Silicon
sims (and hence arm64 sim binaries) only exist on iOS 14+ runtimes.
Overriding it would produce a binary with no runtime to run on.
Device and Intel-sim slices stamp honest 7.0.

## 2. Build

Recipe: `tmp/portrepo/ios/Makefile.ios` (default `IOS_MIN=7.0`, flags
mirror host: `-O2 -std=c11 -Wall -Wextra`, zero warnings on all
slices). Toolchain: Xcode 27.0, `xcrun clang`, SDK 27.0.

| Slice | Target | liblzmesh.a | port_cli | minos stamp |
|---|---|---|---|---|
| device | arm64-apple-ios7.0 | 29,744 B | 73,120 B | 7.0 LC_VERSION_MIN_IPHONEOS |
| sim-arm64 | arm64-apple-ios7.0-simulator | 32,296 B | 73,736 B | 14.0 LC_BUILD_VERSION IOSSIMULATOR (ld floor) |
| sim-x86_64 | x86_64-apple-ios7.0-simulator | 34,976 B | 36,152 B | 7.0 LC_VERSION_MIN_IPHONEOS |

Artifacts: `tmp/portrepo/ios/build/{device,sim-arm64,sim-x86_64}/{liblzmesh.a,port_cli}`.
Build log: `make -f ios/Makefile.ios all` exit 0, no warnings.
`src/` untouched (all objects via explicit `-o` under `ios/build/`).

## 3. Symbol verdict: PASS

`make -f ios/Makefile.ios verify` exit 0 on all three slices.

- Undefined symbols (identical across slices, `nm -u`, sorted):
  `___stack_chk_fail ___stack_chk_guard ___stdinp ___stdoutp _bzero
  _ferror _fread _free _fwrite _getenv _malloc _memmove _memset
  _realloc _signal _strcmp _strtoul dyld_stub_binder` — 16 libc
  symbols + stack protector + dyld binder. All present since iOS 2.
- Linked libraries (`otool -L` device slice): `/usr/lib/libSystem.B.dylib`
  only. No frameworks.
- Forbidden grep (`compression|dispatch_|CommonCrypto|_os_|UIKit|
  Foundation|Security|swift|objc|CF[A-Z]` over `nm -u` of all three
  CLIs): empty = PASS. No new APIs.
- Public API present in each `.a`: `_lzmesh_encode _lzmesh_decode
  _lzmesh_encode_scratch_size _lzmesh_decode_scratch_size
  _lzmesh_decoded_size`.

Observation (not a defect, no action taken — src is lane-owned):
the static libs also export ~110 non-static lane helpers
(`_lz_*`, `_lzmesh_u2/u3/u4/u7/u9_*`). Harmless in a `.a` (linker
pulls only referenced objects); a shared-framework pack step could
add an export list keeping only the 5 public symbols.

## 4. Smoke: PASS

Sim slice executed for real on a booted iPhone 17 Pro sim (iOS 26.5
runtime, host Apple Silicon). Ad-hoc-signed copy
(`codesign -s -`), spawned with explicit UDID (several sims booted;
bare `booted` is ambiguous and once resolved to a tvOS sim, which
correctly refused the binary). This simctl has no `--stdin/--stdout`
spawn flags — shell redirection used.

Results (exit `enc 0 / dec 0`, `cmp` byte-identical, silent stderr):

- 60 B ASCII string, `e00`: ROUNDTRIP-OK (60 → 66 B = +6 RAW overhead,
  matches `LZMESH_U1_RAW_OVERHEAD`).
- `tests/unit/vectors/n001000.bin`, `e05`: ROUNDTRIP-OK.
- `tests/unit/vectors/n004096.bin`, `e05`: ROUNDTRIP-OK.
- `tests/unit/vectors/n032768.bin`, `e05`: ROUNDTRIP-OK.

Host cross-check (same sources/flags, macOS `cc`, binary under
`ios/build/host-smoke/`): all 10/10 `tests/unit/vectors/*.bin`
roundtrip at `e00` + 4 KiB synthetic 0x00–0xFF×16 at `e05`.

Not run on a physical old device (none attached) — device slice is
verified statically (minos 7.0 + libc-only symbols + libSystem-only
link). Install steps below.

## 5. Device install (physical iPhone, incl. old floor)

Caveat: iOS has no CLI shell, so `port_cli` cannot run standalone on
a device. Ship the static lib inside a test-host app; use `port_cli`
on-device only over a debug bridge.

1. In Xcode, new iOS app (test host), deployment target 7.0 if the
   Xcode still allows it (Xcode 27 may floor new projects higher —
   the *library* stays 7.0-clean regardless; set the app to the
   lowest the IDE accepts).
2. Add `ios/build/device/liblzmesh.a` + `include/lzmesh.h` to the
   target (link library, header search path).
3. Call the 5 public functions (encode → decode → `memcmp`) from a
   button/test; read `lzmesh_decoded_size()` for dest sizing.
4. Sign with a dev profile, run on the device (down to iPhone 5s /
   iOS 7 for the arm64 slice), read back PASS/FAIL + byte counts.
5. Diagnostics alternative: embed `port_cli` in the app bundle's
   resources, launch it via `NSTask`-equivalent debug tooling or
   `idevicedebug`, pipe stdio the same way as §4.

## 6. Repro

```
make -f tmp/portrepo/ios/Makefile.ios all     # build, exit 0
make -f tmp/portrepo/ios/Makefile.ios verify  # minos + symbols, exit 0
```

Sim smoke needs a booted iPhone sim + ad-hoc-signed copy; exact
commands in `tmp/portrepo/ios/NOTES.md`.
