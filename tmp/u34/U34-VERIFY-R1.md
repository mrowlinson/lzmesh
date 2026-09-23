# U34-VERIFY-R1 — CERT-COMP + NCAP lift verification

Date: 2026-09-17. Verifier lane, VERIFY ONLY (zero *.c edits).
Target: tmp/implenc/lzmesh_enc.c (landed CERT-COMP triple→quad + NCAP 4096→65536).
Compiler: Apple clang 21.0.0 arm64, `-std=c11 -Wall -Wextra`.

## 1. Rebuild (warning-free check)

- `cc -c lzmesh_enc.c` → exit 0, zero warnings. Object byte-size 131000 = in-lane enc.o (16:44). PASS.
- Fresh links vs CURRENT source, zero warnings each: bigcheck, ncapcheck, selftest. PASS.

## 2. Suite counts (fresh binaries on current source + prebuilt parity)

| Harness | Fresh run (current enc) | Prebuilt run | Verdict |
|---|---|---|---|
| bigcheck (CERT-COMP IDENT) | ALL-OK, exit 0 | ALL-OK, exit 0 | PASS, parity |
| ncapcheck (NCAP) | TOTAL mismatches=0, exit 0 | TOTAL mismatches=0, exit 0 | PASS, parity |
| selftest | pack1-selftest fails=0, exit 0 | pack1-selftest fails=0, exit 0 | PASS, parity |
| litcheck | — (prebuilt only) | exit 0, silent | PASS |
| audit_exact | — (prebuilt only) | exit 0, silent | PASS |
| e5probe | — (prebuilt only) | SELF-CONSISTENT + FILED-MATCH, exit 0 | PASS |

No unit/smoke Makefile in tmp/implenc (lane uses per-harness binaries; equivalents above).

## 3. IDENT 8/8 re-check

- Harness exists (bigcheck + vec_big*/gold_big* fixtures). Fresh-linked bigcheck on current source: ALL-OK.
- Claim SUPPORTED at summary level. Per-vector 8/8 enumeration NOT independently reproduced: harness prints summary-only, no per-vector lines. See gap G1.

## 4. Gaps

- G1: bigcheck summary-only output — cannot count 8/8 from stdout. Owed: `-v` per-vector lines (or doc mapping 8 cells → vec files; 9 vec_big*.bin present, 4 nonzero gold_big*.bin).
- G2: litcheck/audit_exact/e5probe run prebuilt-only (not fresh-linked). Low risk: dec-side/unchanged regions, all exit 0.
- G3: gold_big5000/gold_big65000 are 0-byte files — fixture placeholders or intentional; confirm owned.
- G4: No byte-IDENT oracle cross-leg in this lane (in-wall self-checks only); oracle legs ride parent/R31.

## Verdict

CERT-COMP + NCAP lifts: BUILD-CLEAN + SUITES-GREEN (6/6 harnesses exit 0, 3/3 fresh-link parity). IDENT 8/8 corroborated-summary-only (G1).
