# M39-TWOBUILD — canonical two-build rig on M39 tree

Date: 2026-09-17. Role: twobuild runner. Rig:
tmp/twobuild/rig.sh run as-is (no args; SRC defaults to
tmp/twobuild/../portrepo = M39 merged tree). No source edits.
No commits. No LZMESH/ contact.

Reads: rig.sh (G5-RIG) + tmp/merge/M39-LOG.md (M39 freeze +
B4-proxy basis) + MAILBOX.md tail (#97 latest).

## SRC freeze (pre-run, M39 tree intact)
- tmp/portrepo/src/lzmesh_enc.c 262577B / 7413L
  sha256 0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59
  = M39-LOG FREEZE EXACT.
- tmp/portrepo/src/lzmesh_dec.c
  sha256 549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3
  = M38 freeze EXACT (DEC untouched).
- Toolchain: Apple clang 21.0.0 (clang-2100.3.34.2), one vendor.

## Rig output (exit 0)
- build-A exit: 0; build-B exit: 0.
- unit TC-A(-O2): make_exit=0 pass=934 fail=0 warnings=0
- unit TC-B(-O0): make_exit=0 pass=934 fail=0 warnings=0
- gate (a) unit: PASS
- pins: cells=194 enc_match=194 dec_match=194 self_ok=194 fails=0
- gate (b) cli-bytes: PASS
- hashes: recorded (141 lines, not gated)
- VERDICT: a=PASS b=PASS

## Counts (from evidence logs)
- Unit bins per toolchain: 34 (non-.c test_* binaries, both builds).
- pass=934 fail=0 xfail=20 xpass=6, IDENTICAL A==B
  (xfail legs 0+2+4+7+7=20; single xpass=6 leg; same set both logs).
- Matches M39-LOG C5b/B4-proxy post-merge counts (934/0/20/6)
  EXACT — canonical rig confirms the manual proxy.
- Warnings: 0 in build-A.log, 0 in build-B.log. No error lines.
- Pins: 194/194 cells enc_match + dec_match + self_ok, 0 fails —
  -O2 vs -O0 CLI bytes identical incl. SELF roundtrip both.
- Hashes: 141 lines (1 header + 70 build-A + 70 build-B),
  record-only per rig design, never gated.

## Verdict: PASS (a=PASS b=PASS)
M39 merged tree is two-build clean under the canonical rig:
unit counts equal with zero fails on both -O2/-O0, CLI bytes
byte-identical on all 194 pin cells both directions, zero
warnings on every build leg.

## Gaps (carried, never failures)
- One-vendor only (Apple clang; -O2 vs -O0). Second-vendor twin
  still owed (G5 publish hard-blocker per mailbox #97).
- M39-LOG gaps unchanged and still owed elsewhere: B3 R14-legs,
  B5-full TAIL-REGRIND, B6 sanitizer re-round, decode-side pins
  ENC==16794/COMP==45.2% (fullrun).
- This run CLOSES the M39-LOG gap "rig.sh not run (manual proxy
  green instead)": canonical rig now run where allowed, PASS.

## Evidence
- tmp/merge/twobuild/build-A.log (37690B, -O2 build + unit)
- tmp/merge/twobuild/build-B.log (37690B, -O0 build + unit)
- tmp/merge/twobuild/pins.log (194-cell CLI-byte compare)
- tmp/merge/twobuild/hashes.txt (141 sha256 lines, record-only)
- Rig working copies: tmp/twobuild/build-A/, build-B/ (rig-owned).

READS: 3/3 (rig.sh, M39-LOG, MAILBOX tail). Writes: this file +
4 evidence logs under tmp/merge/twobuild/. Rig's own writes under
tmp/twobuild/ (build-A/B + logs) per run-as-is sanction.
