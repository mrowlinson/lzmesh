# VENDOR-SCOUT — second-vendor options survey for G5

Date: 2026-09-17. Role: scout (BIG: VENDOR-SCOUT). Reads: VERDICT-R32
(G5 second-vendor twin = publish hard-blocker) + M39-TWOBUILD (one-vendor
rig PASS basis) + MAILBOX tail (#98/#99 + §3-pins carry). No portrepo
source edits. No commits. No LZMESH/ contact. All writes under
tmp/vendor-scout/.

Canonical basis (from TWOBUILD): Apple clang 21.0.0 (clang-2100.3.34.2),
-O2 vs -O0, unit 934/0/20/6 both legs, 194/194 pin cells byte-identical,
0 warnings. Freeze: enc 0a4122e0 / dec 549d27ab (re-verified pre-trial,
EXACT).

## 1. Candidate inventory (surveyed on box)

On-box toolchains:
- Xcode 16.x toolchain: Apple clang 21.0.0 (clang-2100.3.34.2),
  arm64-apple-darwin27.0.0. Only Xcode installed; no older/newer Xcode.
- CLT toolchain (/Library/Developer/CommandLineTools): Apple clang
  21.0.0, byte-same version string as Xcode. Zero diversity.
- `cc`/`gcc`/`c++` in PATH all resolve to the Apple clang above.
  No GNU gcc, no upstream clang, no zig on box; brew Cellar has none.
- SDKs: Xcode MacOSX27.0.sdk; CLT MacOSX26.5.sdk + MacOSX27.0.sdk.
  Same-vendor, minor-version only.
- Arch: arm64 host, NO Rosetta (`arch -x86_64` fails). x86_64 binaries
  compile-only, unrunnable.
- Docker 29.7.2 daemon UP. Local images include ubuntu:24.04
  (ID 33ceb71981b6) and debian:bookworm-slim. No prebuilt gcc image,
  but apt works inside containers (network verified).
- Homebrew 7.0.3 present; `brew install gcc` / `brew install llvm`
  feasible (not attempted — environment change, owner call).

Candidates ranked by vendor-distance:
A. GCC on Linux via Docker (ubuntu:24.04 + apt gcc) — TRUE second
   vendor (compiler + libc + OS all differ). Local image, no host install.
B. brew gcc (native macOS GCC 15) — true second vendor, native runs,
   needs `brew install gcc` (~0.5–1 GB, bottle fast).
C. brew llvm (upstream clang) — half-vendor: same family as canonical,
   different frontend/optimizer version. Needs install.
D. Same-clang option twins (-O3/-Oz/-Os/-O1, -flto,
   -fno-strict-aliasing, -arch x86_64) — same vendor; cheap UB/aliasing
   probes only. x86_64 leg compile-only (no Rosetta).
E. CLT clang / other SDK / other Xcode — REJECTED: CLT is version-
   identical to Xcode; no second Xcode installed; same vendor regardless.

## 2. Feasibility per candidate

A. Docker GCC: recipe PROVEN by trial (§3). Twin-build = rig-style copy
   of portrepo + `make port_cli` + `make unit` with CC=gcc inside
   container, then cross-host pin-dump diff (Linux binary cannot run on
   macOS, so each CLI dumps cell hashes on its native host; dumps
   diffed). Determinism risks: glibc-vs-libSystem libc behavior (no
   divergence observed on 194 cells); Python corpus-gen across versions
   (3.14 mac vs 3.12 container produced identical inputs — verified via
   input hashes); image/apt drift (pin image ID + record gcc version per
   run); locale (LC_ALL=C both sides). Oracle legs (smoke/full tiers)
   NOT portable: oracle_probe is a macOS binary, unrunnable on Linux —
   twin covers unit + CLI-byte pins only.
B. brew gcc: same recipe as canonical rig, CC=gcc-15, single host, no
   dump-split needed. Risks: install size; gcc-15 `-Wformat-truncation`
   style warnings may differ (see §3 finding); Apple-SDK headers under
   GNU gcc generally fine for freestanding-ish C11. Feasible, untrialed.
C. brew llvm: weakest true-diversity; same recipe as B. Adds little over
   A+B. Only if owner wants a third leg without Docker.
D. Option twins: trivially feasible today (`make ... CFLAGS=...` in
   scratch). Catches UB/opt-sensitive emission but does NOT satisfy a
   second-vendor clause — same frontend, same optimizer family, same
   libc. Recommend as supplement, never as the twin.

## 3. Trial twin-build (ONE trial, record-only) — candidate A

What: portrepo (M39 freeze, verified) copied to
tmp/vendor-scout/trial-gcc/ (rig-style excludes). Built + tested inside
`docker run --rm -v .../tmp/vendor-scout:/work ubuntu:24.04` with
`apt-get install gcc make python3` → gcc 13.3.0
(13.3.0-6ubuntu2~24.04.1), aarch64, CFLAGS identical to rig build-A
(-O2 -std=c11 -Wall -Wextra -Iinclude). Canonical side: rig build-A
binary (tmp/twobuild/build-A/port_cli) dumped on macOS. Pin dumps via
tmp/vendor-scout/dump_pins.py (same 194-cell set as rig pin.py; per-cell
input/enc/dec status+len+sha + SELF flag).

Results:
- Build: port_cli exit 0; unit exit 0.
- Unit: pass=934 fail=0 xfail=20 xpass=6, 34 bins — EXACT vs canonical
  934/0/20/6.
- Pins: 194/194 cell records IDENTICAL (cmp clean on cell bodies; the
  19B file-size delta is the header CLI-path string only). self_ok 170
  both, SELF_FAIL 0 both. Input hashes equal ⇒ same corpus both hosts.
- Warnings: 1 gcc-only warning, tests/unit/test_e00_vectors.c:109
  `-Wformat-truncation` (snprintf path into err buf — test harness, not
  codec; Apple clang silent). Canonical legs have 0 warnings.

Verdict of trial: TRUE second-vendor twin-build is feasible TODAY with
zero code changes and zero emission deltas on unit + 194 pin cells. The
1-warning delta is harness hygiene, the only twin-parity gap observed.

Evidence (all under tmp/vendor-scout/): build-gcc.log (38.9 KB, build +
unit transcript), pins-canon.log, pins-gcc.log, dump_pins.py,
trial-gcc/ (scratch tree + Linux binaries).

## 4. Recommendation + owner-decision framing

Recommend: adopt candidate A (Docker ubuntu:24.04 + apt gcc, pinned
image ID 33ceb71981b6 + recorded gcc version) as the G5 second-vendor
twin. Basis: proven recipe, true vendor+libc+OS distance, no host
toolchain install, byte-identical trial on unit + pins.

Owner decisions (3):
1. Bless the twin recipe: docker-ubuntu-gcc with pinned image + version
   record as canonical second-vendor leg (vs. native brew-gcc leg, which
   needs a host install but runs all legs on one host). Either closes the
   G5 clause; scout favors A (zero host footprint, stronger distance).
2. Warning-parity disposition: fix the 1 gcc-only snprintf warning in
   test_e00_vectors.c (test-lane, 1-line class) vs. accept a documented
   1-vs-0 warning delta in twin runs. Needed only if the twin rig gates
   warnings at 0 like the canonical rig.
3. Scope of twin legs: unit + CLI-byte pins (proven, no oracle needed)
   vs. extended twin (sanitizer run, wider corpora) — cost/benefit call;
   oracle-dependent tiers cannot twin on Linux regardless.

What this does NOT close: G5 still needs a verdict-grade twin-rig PASS
run blessed by the lanes (this scout trial is record-only, scout-owned
evidence, not a lane battery); oracle tiers stay single-vendor by
construction.

## 5. Gaps

- x86_64 leg untested (no Rosetta; compile-only possible, unrunnable).
- Sanitizer twin (ASan/UBSan under gcc) not run — owed if twin scope
  extends beyond unit+pins.
- Full-battery twin not run — 194 pin cells only; oracle tiers
  Linux-blocked (macOS oracle_probe).
- Image/apt reproducibility: reruns must re-pin image digest + record
  gcc -v; apt snapshot can drift gcc minors between runs.
- brew-gcc native leg untrialed (one-trial budget spent on A); recipe
  straightforward if owner picks B instead/additionally.
- Trial evidence is scout-owned (tmp/vendor-scout/), not a lane battery
  file — a blessed twin-rig run + verdict grade still owe.

READS: R32 + TWOBUILD + MAILBOX-tail (~20 lines) + rig.sh/pin.py/Makefile
(build scripts only, no .c). Writes: VENDOR-SCOUT.md + scratch noted
above. 1 trial build (gcc/Linux). No LZMESH/ contact.
