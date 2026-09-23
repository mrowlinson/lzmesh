# GAP-RUN-4 — second Apple build + platform builds (PORTGAP-4)

Date: 2026-09-18. Lane: PORTGAP-4. Confinement: cleanroom only; zero
main-LZMESH contact. No commits. Adopt-wholesale from PORTGAP-3. Encoder
untouched (encbatt owns lzmesh_enc.c + encoder gaps — DO NOT touch).

## PARTIAL-1 (adopt + recon, 18:4x)

- ADOPTED (zero redo): GAP-RUN-3.md FULL (PARTIAL-1..5 + FINAL: fix #2
  rule lit_used+run <= tokc+round32up(litc)-1, gaps 9->0 over 116,612,
  smoke PASS 1232 cells, unit 35/35 RC=0 950 PASS + 6 XPASS + 13 XFAIL,
  valid 384/384 identical, ENC_DIFF 3,957 not re-run).
- Adopted: battery README (ORACLE_LIB selects Apple build under test,
  default /usr/lib/libcompression.dylib; second-build run = same cmd +
  ORACLE_LIB=<other>, separate --out), portrepo Makefile (all/port_cli/
  selftest/smoke/full/unit/clean; no oracle_probe target by design D13),
  portrepo docs/BUILD.md (stock cc only; smoke/full need oracle_probe +
  ORACLE_LIB on macOS host), ios/NOTES.md + ios/Makefile.ios (IOS_MIN
  default 7.0 floor; device + sim-arm64 + sim-x86_64; verify = minos
  stamp + libc-only undefined-symbol gate; sim run via ad-hoc-signed
  copy + simctl spawn on booted iPhone UDID).
- Host recon: port_cli + liblzmesh.a present (built Sep 18 17:22, fix #2
  landed); oracle_probe present (Sep 17); host oracle check: enc e05 of
  5 bytes -> 15 bytes, rc=0 (default /usr/lib path resolves via dyld
  shared cache; no on-disk /usr/lib/libcompression.dylib on this Mac).
- SDK recon: Xcode CLT path /Applications/Xcode.app/Contents/Developer;
  SDKs iphoneos27.0 + iphonesimulator27.0 + macosx27.0 + appletvos27.0 +
  appletvsimulator27.0 + driverkit27.0. NO older SDK installed (27.0
  only). Simulator devices exist under ~/Library/Developer/
  CoreSimulator/Devices/ (10+ UDIDs); RuntimeMap.plist present.
- Simctl health: FIRST `simctl list runtimes` failed (CoreSimulatorService
  connection invalid). Retry pending — sandbox may block the service.
- Second-Apple-build plan: macOS process cannot dlopen an iOS-sim
  libcompression (platform mismatch), so the second build must run
  INSIDE a booted sim: build oracle_probe for sim-arm64, ad-hoc sign,
  simctl-spawn it; inside the sim, dlopen(/usr/lib/libcompression.dylib)
  resolves to the iOS-sim build = genuine second Apple build. Battery
  Side takes argv, so --oracle can be a simctl-spawn wrapper (env
  DECODE_SIZE passthrough TBD — checking `simctl help spawn`).
- Platform-build plan: (a) oldest-iOS-targeted: IOS_MIN=7.0 floor rebuild
  (only SDK 27.0 available; older target = minos floor, not older SDK);
  (b) second platform: tvOS (appletvos + appletvsimulator SDKs present)
  via Makefile.ios adaptation; plus macOS-x86_64 slice (Rosetta) if time.
  Unit tests: compile tests/unit/test_*.c per target, run via simctl
  spawn where applicable.
- Next flush <=15min.

## PARTIAL-2 (4 Apple builds found, direct-run proven, 19:0x)

- Simctl DEAD in sandbox (CoreSimulatorService connection invalid, all
  calls). Bypassed entirely: sim binaries run DIRECTLY on host via
  DYLD_ROOT_PATH=<RuntimeRoot> — no daemon, no booted device, no sign
  needed (ad-hoc signed anyway). Without the var the sim binary refuses
  ("DYLD_ROOT_PATH not set for simulator program") — no silent host
  fallback possible.
- Runtime roots (all readable on disk, no daemon needed):
  - iOS 26.5 build 23F77 (DMG vol): /Library/Developer/CoreSimulator/
    Volumes/iOS_23F77/.../iOS 26.5.simruntime/.../RuntimeRoot — REAL
    961KB libcompression.dylib, IOSSIMULATOR minos/sdk 26.5.
  - iOS 27.0 build 24A434 (cryptex mnt): .../com.apple.iPhoneOS.
    SimulatorRuntime-v24.1.434.0.OkI0pG/.../iOS 27.0.simruntime/... —
    cache-only lib (no standalone dylib; dlopen resolves via sim cache).
  - tvOS 27.0 build 24J360 (cryptex mnt): same cache-only shape.
  - Host macOS 27.0 build 26A428: /usr/lib (shared cache only).
- FOUR distinct Apple builds by loaded-UUID (DYLD_PRINT_LIBRARIES):
  host C25CA2C2 / ios26-sim FB37CBA8 / ios27-sim C189795A /
  tvos27-sim 61589658. (All agree on enc e05 "hello" -> 15 bytes.)
- Probes: oracle_probe_sim (iphonesimulator, arm64-ios14.0-sim, sdk
  27.0) + oracle_probe_tvos (appletvsimulator, arm64-tvos14.0-sim),
  both built clean rc=0 from portrepo tests/battery/oracle_probe.c,
  living in tmp/portgap/sim/ (NOT portrepo — zero portrepo writes).
- Spawn economics: ios26-root 2.45s/spawn (DMG vol), ios27-root
  0.31s/spawn, host unaffected by DYLD_ROOT_PATH (port_cli fine).
  Direct dlopen of sim dylib in host proc FAILS (platform check,
  rc=2) — sim procs required. ORACLE_LIB cannot select sim builds
  from a host proc, so battery --oracle uses wrapper argv (in-contract:
  Side takes argv; wrapper sets DYLD_ROOT_PATH + execs sim probe).
- Plan locked: (1) battery smoke (unmodified battery.py, 8 shards)
  e05-only vs all 3 sim builds (= run-3 1232-cell gate) + 4-selector
  smoke vs ios27-sim; ios26 smoke first in bg (long pole ~31min).
  (2) gap4scan.py: 4-way mutant scan (host/port/sim26/sim27/tvos ×
  18,750 gap3loc mutants, host-generated blobs) with per-pair
  agree/diverge incl Apple-Apple variance; batch driver if one-shot
  too slow. (3) platform builds: ios/Makefile.ios rebuild+verify;
  tvOS + macOS-x86_64 wiring from tmp/portgap/sim (no portrepo
  edits); unit tests built+run per slice (sim slices via
  DYLD_ROOT_PATH — better than simctl-spawn, which is dead here).
- Next flush <=15min.

## PARTIAL-3 (2 sim smokes PASS, long poles launched, 19:2x)

- Smoke e05-only (= run-3 1232-cell gate, unmodified battery.py, 8
  shards): ios27-sim PASS 1232 cells 0 fail (74s wall); tvos-sim PASS
  1232 cells 0 fail (110s wall). Buckets EMPTY (zero ENC_DIFF too on
  smoke corpus). Port agrees with 2 more Apple builds out of the box.
- In flight: ios26-sim e05 smoke (bg, ~25-30min at 2.45s/spawn);
  ios27-sim 4-selector smoke e00,e01,e05,e09 (bg, ~5min) for
  decoder-fix-domain coverage at battery level.
- PARTIAL-3b (batch validated, Apple quirk found): batch_oracle.c
  (persistent framed driver) built clean sim+tvos, zero warnings.
  First validation DIVERGED 11/3967 (batch-ok vs one-shot-refused) —
  root cause: APPLE slack-sensitive refusal (e01 mutant 000108000075ff:
  dst cap 1 -> ok/75; cap 1025 -> refused, 3x deterministic both
  sides). Methodology fix: batch dec cap = olen+1024 verbatim to
  match battery/DECODE_SIZE semantics. Re-validated: ios27 3967/3967,
  tvos 3967/3967, ios26 991/991 agree-100%. (Quirk flagged for parent:
  decoder accept domain depends on caller buffer size; battery pins
  +1024.) gap4scan.py (5-way × 18,750 mutants, cap olen+1024 all
  sides) launched in bg.
- PARTIAL-4 (platform builds + units, 19:4x):
  - iOS: device+sim-arm64+sim-x86_64 build rc=0 zero warn; verify
    rc=0 (device 7.0, sim-arm64 14.0 ld-bump, sim-x86_64 7.0; no
    forbidden syms); sim-arm64 RUNS under 26.5 root (oldest sim)
    roundtrip OK. IOS_MIN=6.0 accepted+stamped by ld, but 7.0 stays
    honest floor (first arm64 iOS). All outputs to tmp/portgap/sim/
    via BUILD= redirect — ZERO portrepo writes.
  - tvOS (NEW wiring sim/Makefile.tvos): 3 slices rc=0 zero warn;
    device 9.0, sim-arm64 14.0-bump, sim-x86_64 9.0; no forbidden
    syms; sim-arm64 RUNS under tvOS27 root, e09 roundtrip OK.
  - macOS-x86_64: rc=0 zero warn, MACOS minos 13.0, libc-only;
    RUN impossible (Rosetta absent) — build-only.
  - Units: host 35/35 950+6+13+0 (= run-3 exact); ios-sim 34/35
    under BOTH 26.5+27.0 roots 934+6+13+0 each; tvos-sim 34/35
    934+6+13+0; devices link 34/35 (no shell — doctrine);
    macosx64 link 35 (no Rosetta). Single non-build everywhere on
    sim/device = test_m19_cli_cap Part B system() (unavailable on
    iOS/tvOS SDKs; TEST-ONLY, lib unaffected) — document-don't-land.
- In flight: ios26 e05 smoke (bg); gap4scan 5-way (bg). Probing:
  docker/Linux build + watchOS slices (SDKs present).
- Next flush <=15min.

## PARTIAL-5 (all smokes PASS, 18,750 unanimous, 19:3x)

- Smoke e05-only (unmodified battery.py, 8 shards, 1232 cells each):
  ios26-sim PASS 0 fail (1316s); ios27-sim PASS 0 fail (74s);
  tvos-sim PASS 0 fail (110s). Buckets EMPTY all three.
- Smoke 4-selector e00,e01,e05,e09 vs ios27-sim: PASS 4928 cells
  0 fail (438s). Decoder-fix domains covered at battery level.
- gap4scan 5-way × 18,750 gap3loc mutants (host-gen blobs, cap
  olen+1024 all sides, 526s): agree5=18,750/18,750. ALL 8 pairs 0:
  port-host 0 (repro gap3), port-s26 0, port-s27 0, port-stv 0,
  host-s26 0, host-s27 0, host-stv 0, s26-s27 0. Apple-Apple
  variance on decoder mutants: ZERO (4 builds bit-identical incl
  refusals). Port agrees with EVERY Apple build on EVERY mutant.
- watchOS: device arm64 + sim-arm64 + device arm64_32 ALL build
  rc=0 zero warn, libc-only. Stamps: arm64-device minos 26.0
  (ld-enforced bump — new-hardware arch), sim-arm64 9.0,
  arm64_32-device honest 2.0 (LC_VERSION_MIN_WATCHOS). No watch
  sim runtime on disk -> build+verify only.
- Linux via Docker: NOT POSSIBLE from here. Daemon down (no
  socket); Docker.app unlaunchable under sandbox (3 attempts:
  `open -a Docker` not-found, full-path + nested-app both
  kLSNoExecutableErr). Needs owner to start Docker Desktop; then
  expected-trivial (pure C11+libc, zero Apple API — same evidence
  as x86_64+watch slices). No qemu/alt Linux toolchain probed
  (diminishing).
- In flight: gap4full 5-way × ~116k (bg, ~10min). Then FINAL +
  CLEANROOM-LOG.
- Next flush <=15min.

## FINAL (decoder proven across 4 Apple builds + 6 platforms, 20:27)

- SECOND+ APPLE BUILDS (all agree/diverge counts):
  - 4 distinct Apple libcompression builds by loaded UUID: host
    macOS 27.0/26A428 C25CA2C2, ios-sim 26.5/23F77 FB37CBA8, ios-sim
    27.0/24A434 C189795A, tvos-sim 27.0/24J360 61589658. Sim builds
    run direct on host via DYLD_ROOT_PATH (simctl dead in sandbox;
    no daemon/device needed; missing var = hard refusal, no silent
    host fallback — verified).
  - Smoke (unmodified battery.py, 8 shards): e05-only 1232 cells
    PASS 0 fail vs EACH sim build (ios26 1316s, ios27 74s, tvos
    110s; buckets EMPTY); 4-selector e00,e01,e05,e09 4928 cells
    PASS 0 fail vs ios27-sim (438s).
  - gap4scan 5-way × 18,750 gap mutants: agree5 18,750/18,750;
    port-host 0, port-s26 0, port-s27 0, port-stv 0, host-s26 0,
    host-s27 0, host-stv 0, s26-s27 0 (526s).
  - gap4full 5-way × FULL 116,612 neighborhood: agree5
    116,612/116,612; ALL 8 pairs 0 (2158s).
  - Apple-Apple decoder variance: ZERO everywhere (status+bytes
    incl refusals, 4 builds, 116k mutants). Port decoder agrees
    with EVERY Apple build on EVERY mutant probed.
- BATCH DRIVER: batch_oracle.c (persistent framed proc; the only
  way to scan at 0.3-2.45s one-shot launch cost) built clean
  sim+tvos, zero warnings; validated vs one-shot same-root:
  3967/3967 ios27, 3967/3967 tvos, 991/991 ios26 (100%).
  Found Apple slack-sensitive refusal during validation (e01
  000108000075ff: cap 1 -> ok/75, cap 1025 -> refused, 3x
  deterministic) — all scans use cap olen+1024 on ALL sides
  (battery/DECODE_SIZE semantics). Flagged for parent/spec: accept
  domain depends on caller buffer size.
- PLATFORM BUILDS (per-platform build+test status; outputs ALL in
  tmp/portgap/sim/, ZERO portrepo content writes):
  - ios-device: BUILD rc=0 zero warn, minos honest 7.0,
    libc-only; units LINK 34/35; RUN impossible (no shell).
  - ios-sim-arm64: BUILD rc=0, minos 14.0 (ld bump, documented);
    RUNS under 26.5 (oldest sim) + 27.0 roots: roundtrip OK,
    units 34/35 934+6+13+0 under BOTH roots.
  - ios-sim-x86_64: BUILD rc=0, minos 7.0, libc-only; RUN
    impossible (no Rosetta).
  - tvos device/sim-arm64/sim-x86_64 (NEW Makefile.tvos): BUILD
    rc=0 zero warn; 9.0/14.0-bump/9.0; libc-only; sim-arm64 RUNS
    under tvOS27 root (e09 roundtrip OK), units 34/35 934+6+13+0.
  - watchos device arm64 + sim-arm64: BUILD rc=0 zero warn,
    libc-only; 26.0-bump (ld-enforced, new-hardware arch) / 9.0;
    no watch sim runtime -> build+verify only.
  - watchos device arm64_32: BUILD rc=0 zero warn, honest 2.0
    stamp, libc-only (oldest device floor proven).
  - macos-x86_64: BUILD rc=0 zero warn, minos 13.0, libc-only;
    units LINK 35/35; RUN impossible (no Rosetta).
  - host macos-arm64: units re-run 35/35 950+6+13+0 (= run-3
    exact, landed src untouched).
  - Unit gap everywhere on sim/device (34 not 35): ONLY
    test_m19_cli_cap Part B system() (unavailable on iOS/tvOS
    SDKs; TEST-ONLY, lib unaffected) — document-don't-land.
  - Linux: NOT possible from here (Docker daemon down, app
    unlaunchable under sandbox, 3 attempts); needs owner to start
    Docker Desktop. Expected-trivial (pure C11+libc).
  - Older iOS SDK: none installed (27.0 only); oldest-target =
    7.0 floor rebuild (ld also accepts 6.0 stamp, but 7.0 stays
    honest: first arm64 iOS); oldest-simulator = 26.5 runtime run.
- Files: this log + tmp/portgap/sim/ (2 sim probes, 3 wrappers,
  batch driver+client+validator, gap4smoke/scan/full, gap4units.sh,
  Makefile.tvos, ios/tvos/watch/macosx64 builds, units, all
  summaries/logs) + CLEANROOM-LOG entry. NO commits. Encoder
  untouched (encbatt owns it). No portrepo source/build edits
  (results/ mtime touched transiently by unit-test temp dir,
  removed by the tests themselves).
