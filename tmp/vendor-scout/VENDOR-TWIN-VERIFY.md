# VENDOR-TWIN-VERIFY — independent TWIN-PASS re-verification

Date: 2026-09-17. Role: twin verifier (BIG: VENDOR-TWIN-VERIFY).
Recipe: VENDOR-SCOUT.md §3 candidate A, re-executed end-to-end on the
M39 freeze in FRESH containers/dirs (verify/canon/ + verify/gcc/).
Reads: VENDOR-TWIN.md + VENDOR-SCOUT.md + M39-LOG.md + MAILBOX tail.
No portrepo edits. No commits. No LZMESH/ contact. All writes under
tmp/vendor-scout/verify/ + this file.

Freeze (re-verified pre-run, EXACT):
- enc src/lzmesh_enc.c sha256 0a4122e04d3229afc0cd30ae90c6c779025b6c8a874aa52e56cf1dc18fbd5f59
- dec src/lzmesh_dec.c sha256 549d27abd41caef3932ac9e509e4dd1e9ccc5f0f92be863783d47f7e2dec2cc3
- Both staged trees re-hashed post-stage: identical pins.

Legs (fresh `make clean` + rebuild, CFLAGS identical both sides:
-O2 -std=c11 -Wall -Wextra -Iinclude, LC_ALL=C both sides):
- CANON: Apple clang 21.0.0 (clang-2100.3.34.2),
  arm64-apple-darwin27.0.0, verify/canon/. Python 3.14.6.
  Binary: Mach-O 64-bit arm64.
- GCC: gcc 13.3.0 (13.3.0-6ubuntu2~24.04.1) aarch64 inside
  fresh `docker run --rm ubuntu:24.04` (image ID 33ceb71981b6 =
  scout pin; digest sha256:33ceb71981b6...), verify/gcc/.
  Python 3.12.3. Binary: ELF 64-bit LSB aarch64.

## 1. GCC build + unit (re-run)

- Build: `make port_cli` exit 0; `make unit` exit 0, both legs.
- Unit: canon pass=934 fail=0 xfail=20 xpass=6 (34 bins);
  gcc pass=934 fail=0 xfail=20 xpass=6 (34 bins). Per-binary
  summary lines 34/34 IDENTICAL across legs (cmp clean), not
  just totals.
- Warnings: canon 0; gcc 1 — tests/unit/test_e00_vectors.c:109
  `-Wformat-truncation` (same file:line:flag as twin claim).

## 2. Pin-dump diff (re-run)

Method: verify/dump_pins.py (= twin script, same 194-cell set:
P1/P2 + P3 smoke matrix). Each CLI dumped on native host; cell
bodies diffed (header differs by CLI path only).
- Cells: 194/194 records BYTE-IDENTICAL (cmp clean on cell bodies).
  File sizes 22375 vs 22373 = 2B header CLI-path string only —
  same pair of sizes as twin run.
- self_ok 170 both; SELF_FAIL 0 both.
- Input hashes equal on all 194 lines ⇒ same corpus both hosts
  (Python 3.14 vs 3.12, no divergence).
- No apt-noise line in this run's raw log (apt output captured
  inside container); pins-gcc.log = header-normalized raw.
- Cross-check vs twin evidence: verify canon cells == twin canon
  cells (cmp clean); verify gcc cells == twin gcc cells (cmp clean).

## 3. Per-claim verdicts vs VENDOR-TWIN.md

| # | Twin claim | Re-verification | Verdict |
|---|-----------|-----------------|---------|
| 1 | Freeze enc 0a4122e0 / dec 549d27ab EXACT | Re-hashed portrepo + both staged trees: EXACT | CONFIRM |
| 2 | Build exit-0 both legs | PORTCLI_EXIT=0 + UNIT_EXIT=0 both legs, fresh clean rebuilds | CONFIRM |
| 3 | Unit 934/0/20/6 EXACT both, 34 bins | Same totals both legs + 34/34 per-binary lines identical | CONFIRM |
| 4 | Warnings canon 0 / gcc 1 (e00:109 -Wformat-truncation) | 0 vs 1, same file:line:flag | CONFIRM |
| 5 | 194/194 pin cells byte-identical | cmp clean on fresh dumps | CONFIRM |
| 6 | Sizes 22375 vs 22373, 2B header-only | Same sizes reproduced | CONFIRM |
| 7 | self_ok 170 both, SELF_FAIL 0 | 170 / 0 both legs | CONFIRM |
| 8 | Same corpus both hosts (input hashes) | 194/194 input-hash lines equal | CONFIRM |
| 9 | Image ID 33ceb71981b6, gcc 13.3.0-6ubuntu2~24.04.1 | Same ID + version string re-recorded | CONFIRM |
| 10 | Mach-O vs ELF binaries | `file` confirms both | CONFIRM |
| 11 | TWIN-PASS verdict (zero code changes, zero emission deltas) | All legs re-green independently | CONFIRM |

Overall: TWIN-PASS REPRODUCED. 11/11 claims CONFIRM, 0 REFUTE.

## 4. Gaps (carried, never failures)

- Same ceiling as twin: oracle legs NOT portable (macOS-only
  oracle_probe); verify covers unit + CLI-byte pins only.
- x86_64 leg untested; sanitizer twin not run; full-battery twin
  not run (194 pin cells only).
- Warning-parity disposition still owner-open (scout decision 2).
- apt snapshot can drift gcc minors between runs; this run
  re-pinned image ID + recorded gcc -v (same as twin).

Evidence (all under tmp/vendor-scout/verify/): build-canon.log,
build-gcc.log (clean + build + unit transcripts + toolchain
record), pins-canon.log, pins-gcc.log (+ pins-gcc.raw.log,
pins-*.cells, pins-*.err), dump_pins.py, canon/ + gcc/ (staged
trees + native binaries).

READS: VENDOR-TWIN.md + VENDOR-SCOUT.md + M39-LOG.md + MAILBOX tail
(~20 lines). Writes: VENDOR-TWIN-VERIFY.md + verify/ evidence
above. 1 docker gcc verify build + 1 canon verify build + 2 fresh
pin dumps. No LZMESH/ contact. No commits.
