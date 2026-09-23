# IOS-RESMOKE14.md — post-M39 rebuild + resmoke (IOS-R7)

Date: 2026-09-17. Lane: iOS builder round14 (BIG IOS-R7,
post-M39 rebuild + resmoke).
Priors: `IOS-RESMOKE13.md` (round13 R6, record-only post-R31)
+ `IOS-BUILD.md` (floor/build recipe) + `M39-LOG.md` (M39
merged tree: enc `0a4122e0` / dec `549d27ab`).
Reads: RESMOKE13 + IOS-BUILD + M39-LOG + MAILBOX tail (#97
rows, file ends L4504) + portrepo ios build files as executed
(Makefile.ios, NOTES.md). No main LZMESH, no evidence, no
commits. NO src edits (build + verify only).

## 1. Tree basis: M39 pins confirmed pre + post

Pre-build AND post-build (build writes `ios/build/` only):
- `src/lzmesh_enc.c` 262577 B / 7413 L sha256
  `0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59`
  = M39-LOG FREEZE EXACT.
- `src/lzmesh_dec.c` 70901 B / 1928 L sha256
  `549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3`
  = M38 freeze EXACT (M39 C5f holds).
Toolchain: Xcode 27.0 (27A266a), SDK 27.0, clang 21.0.0.
Verdict-grade / pin / CAVEAT items from RESMOKE13 §1-4, §6:
CARRIED unchanged (out-of-wall, never re-graded here).

## 2. Build: 3 slices, exit 0, zero warnings

`make -f ios/Makefile.ios all` exit 0, `grep -ci warning`
build.log = 0 (flags `-O2 -std=c11 -Wall -Wextra`,
`IOS_MIN=7.0` default). Log: `r7logs/build.log`.

| Slice | liblzmesh.a | port_cli | minos stamp |
|---|---|---|---|---|
| device arm64 | 111,136 B | 143,552 B | 7.0 LC_VERSION_MIN_IPHONEOS |
| sim arm64 | 116,952 B | 144,744 B | 14.0 LC_BUILD_VERSION IOSSIMULATOR (ld floor) |
| sim x86_64 | 124,096 B | 118,920 B | 7.0 LC_VERSION_MIN_IPHONEOS |

Sizes up vs IOS-BUILD §2 (enc 5735L→7413L post-M39);
stamps identical to floor proof (sim-arm64 14.0 is the
linker-enforced platform floor, not a code defect).

## 3. Verify: PASS (exit 0 + libSystem-only + 5 API)

`make -f ios/Makefile.ios verify` exit 0. Log:
`r7logs/verify.log`. Plus `r7logs/symbols.log` (this round):
- `otool -L`: `/usr/lib/libSystem.B.dylib` ONLY, all 3 slices.
- Public API in each `.a`: `_lzmesh_encode _lzmesh_decode
  _lzmesh_encode_scratch_size _lzmesh_decode_scratch_size
  _lzmesh_decoded_size` (5/5, `nm -g`).
- Forbidden grep: `PASS-no-forbidden-symbols`.
- Undefined symbols, libc-only on all slices. Deltas vs
  IOS-BUILD §3 baseline (grown M39 enc): `+_memcpy` (all 3
  slices), `-_bzero` (sim-x86_64 only; device + sim-arm64
  keep it). `_memcpy` present since iOS 2 like the rest —
  floor unaffected, verdict PASS.

## 4. Smoke: 27/27 sim roundtrip + 27/27 sim-host-ident

Lane sim: iPhone 17, iOS 26.5 runtime, UDID
`386C76BE-7E61-4CD6-AFEB-7713672E29CF`, booted this round,
explicit UDID every spawn. The two pre-booted sims
(17 Pro `7AF381E4`, 17 Pro Max `BE1547E8`) untouched.
Ad-hoc-signed copy staged at `r7logs/p-sim` (NOT /tmp/p —
write-allow; NOTES.md path adapted), sha256
`38eca337c8bc93fedd54386d32fce39247bb557718945a6c60c29b908d60103d`.
Host cross-check binary `r7logs/work/port_cli_host` (same
sources/flags, macOS `cc`). Shell redirection (no
simctl stdio flags), per IOS-BUILD §4.

Set A (`r7logs/smoke.log`, 21 cells): 60 B ASCII @e00 +
10/10 `tests/unit/vectors/n*.bin` @e00 + @e05.
Set B (`r7logs/smoke-m39arms.log`, 6 cells, new-arm shapes):
synth4k (0x00-0xFF x16) @e05, per40/n69 @e05/@e01,
text1800 @e01/@e05, zeros4k @e05.

Results: **27/27 ROUNDTRIP-OK** (enc 0 / dec 0 / `cmp`
byte-identical / silent stderr both legs) **+ 27/27
SIM-HOST-IDENT** (sim `enc` bytes == host `enc` bytes).
- ascii60: 60 → 66 B (+6 RAW overhead, matches
  `LZMESH_U1_RAW_OVERHEAD` + IOS-BUILD §4).
- COMP tag (01) observed on-device: per40n69@e01 (69→68B),
  text@e01/e05 (1800→78B), zeros4k@e05 (4096→27B).
- RAW tag (00): synth4k (4102B), per40n69@e05 (75B),
  all 21 set-A cells. Tags reported as observed; arm-firing
  census is NOT this lane's claim (M39-LOG sweep owns it).

## 5. Gaps (owed, not closable in this round)

1. RESMOKE13 §6.1-3 carried verbatim: IOS-R4 verdict-grade
   DIRECT owed; u32-fire-ENC + u18-cap pin-batch; CAVEAT-A/B
   text + closure (all out-of-wall).
2. Physical-device leg still absent (sim-only posture, per
   priors; device + sim-x86_64 slices statically verified:
   minos + libc-only + libSystem-only).
3. Sim proof is sim-arm64 only (host arm64 runs that slice;
   sim-x86_64 never executed — same as IOS-BUILD §4).
4. per40n69@e05 stays RAW while M39 sweep fires new arms on
   per33..56 @e01/e05/e09 — pattern-shape difference, not a
   contradiction (this lane smokes roundtrip + sim/host
   parity, never arm census). No action.

READS: 4/4 basis (RESMOKE13, IOS-BUILD, M39-LOG, MAILBOX
tail #97) + ios build files as executed. Writes: this file
+ `tmp/iostarget/r7logs/` (build.log, verify.log,
symbols.log, smoke.log, smoke-m39arms.log, p-sim, work/
with host binary + vectors + intermediates) + ordered
`ios/build/` artifacts. No LZMESH/ contact. No commits.
