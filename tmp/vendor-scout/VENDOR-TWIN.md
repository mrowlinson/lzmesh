# VENDOR-TWIN — second-vendor twin run for G5 (verdict-grade)

Date: 2026-09-17. Role: twin runner (BIG: VENDOR-TWIN). Recipe: scout
§3 candidate A (Docker ubuntu:24.04 + apt gcc) executed end-to-end on
the M39 freeze. Reads: VENDOR-SCOUT.md + M39-LOG.md + MAILBOX tail
(#99 + §3-pins carry). No portrepo edits. No commits. No LZMESH/
contact. All writes under tmp/vendor-scout/twin/ + this file.

Freeze (re-verified pre-run, EXACT):
- enc src/lzmesh_enc.c sha256 0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59
- dec src/lzmesh_dec.c sha256 549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3

Legs (rig-style stage of portrepo, CFLAGS identical both sides:
-O2 -std=c11 -Wall -Wextra -Iinclude, LC_ALL=C both sides):
- CANON: Apple clang 21.0.0 (clang-2100.3.34.2), macOS arm64,
  twin/canon/. Python 3.14.6 (corpus gen).
- GCC: gcc 13.3.0 (13.3.0-6ubuntu2~24.04.1) aarch64 inside
  docker ubuntu:24.04 image ID 33ceb71981b6 (= scout pin),
  twin/gcc/. Python 3.12.3 (corpus gen). Binaries: Mach-O vs ELF
  confirmed via `file`.

## 1. GCC build + unit

- Build: `make port_cli` exit 0; `make unit` exit 0 (TWIN-GCC-EXIT: 0).
- Unit: pass=934 fail=0 xfail=20 xpass=6, 34 bins — EXACT vs
  canonical twin/canon run (934/0/20/6, 34 bins, exit 0).
- Warnings: canon 0; gcc 1 — tests/unit/test_e00_vectors.c:109
  `-Wformat-truncation` (snprintf path into err buf; test harness,
  not codec). Same single warning as the scout trial; Apple clang
  silent. Only twin-parity gap observed.

## 2. Pin-dump diff (canon macOS vs gcc Linux)

Method: twin/dump_pins.py (copy of scout script, same 194-cell set
as rig pin.py: P1/P2 + P3 smoke matrix, per-cell input/enc/dec
status+len+sha + SELF flag). Each CLI dumped on its native host;
cell bodies diffed (header line differs by CLI path only).
- Cells: 194/194 records BYTE-IDENTICAL (cmp clean on cell bodies).
  File sizes 22375 vs 22373 = 2B header CLI-path string only
  ("canon/port_cli" vs "gcc/port_cli").
- self_ok 170 both; SELF_FAIL 0 both.
- Input hashes equal on all 194 lines ⇒ same corpus both hosts
  (Python 3.14 vs 3.12, no corpus divergence).
- Note: pins-gcc.raw.log line 1 is apt noise ("done.") from the
  dump container's stdout; pins-gcc.log = raw minus that line.

## 3. Verdict — TWIN-PASS

Second-vendor twin (compiler + libc + OS all differ) green with
zero code changes and zero emission deltas: build exit-0 both,
unit 934/0/20/6 EXACT both, 194/194 pin cells byte-identical,
SELF roundtrip 170/170 both. The 1-vs-0 warning delta is the
known harness-hygiene item (scout §3 finding, unchanged); it is
recorded, not gated — owner decision 2 in VENDOR-SCOUT.md still
open (fix the snprintf line vs. accept documented 1-vs-0 delta).

Evidence (all under tmp/vendor-scout/twin/): build-canon.log
(37.7 KB), build-gcc.log (39.1 KB, build + unit transcript +
toolchain record), pins-canon.log, pins-gcc.log (+ pins-gcc.raw.log,
pins-*.cells, pins-*.err), dump_pins.py, canon/ + gcc/ (staged
trees + native binaries).

## 4. Gaps (owed, never failures)

- Oracle legs (smoke/full tiers) NOT portable: oracle_probe is a
  macOS binary, unrunnable on Linux — twin covers unit + CLI-byte
  pins only (same ceiling as scout trial).
- x86_64 leg untested (no Rosetta; compile-only possible, unrunnable).
- Sanitizer twin (ASan/UBSan under gcc) not run.
- Full-battery twin not run — 194 pin cells only.
- Image/apt reproducibility: reruns must re-pin image digest +
  record gcc -v; apt snapshot can drift gcc minors between runs.
- Warning-parity disposition still owner-open (see verdict above).

READS: VENDOR-SCOUT.md + M39-LOG.md + MAILBOX tail (~20 lines).
Writes: VENDOR-TWIN.md + twin/ evidence above. 1 docker gcc twin
build + 1 canon build. No LZMESH/ contact. No commits.
