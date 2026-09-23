# SANITIZER-R1 — first ASan/UBSan + Linux-portability round (M34 DUT)

## Verdict: GO

Zero memory-safety findings in port code across macOS + Linux ASan/UBSan (+LSan
on Linux). Unit suite green under sanitizers both platforms. Linux gcc build +
unit green. Two lane-owned nits, neither a port memory-safety defect.

## DUT identity (black-box metadata, no source read)

- Merge state: M34 (Round-22 enc-u30; dec M33-u6w; c19 held). Log:
  `logs/00-identity.log`.
- sha256: enc `f3b2fbd1…f36c78` (5158 lines), dec `f1997067…998fb8`
  (1751 lines), port_cli `c1d663cb…62236f` (226), lzmesh.h `c5f46459…a4937`,
  Makefile `f8d09063…24d5d`.
- Method: portrepo copied to `round1/build/` (repo untouched, Makefile
  unmodified); all builds via `make` with CLI-passed variables only.

## 1. ASan build

- Flags: `CC=cc CFLAGS='-O1 -g -std=c11 -Wall -Wextra -Iinclude
  -fsanitize=address,undefined -fno-omit-frame-pointer'`
- Toolchain: Apple clang 21.0.0, arm64-darwin27. Exit 0, **zero warnings**.
- Log: `logs/01-asan-build.log`.

## 2. Unit suite under ASan/UBSan (macOS)

- `make unit`: exit 0 — **933 PASS / 0 FAIL over 34 binaries**, per-binary
  counts identical to the M34 baseline. Zero sanitizer hits.
- Strict re-run (`strict_string_checks=1:detect_stack_use_after_return=1:
  detect_invalid_pointer_pairs=1`, UBSan `halt_on_error=1`): 34/34 clean.
- Logs: `logs/02-unit-build.log`, `logs/02-unit-perbinary.txt`,
  `logs/02b-strict-rerun.log`.

## 3. Corpus run (synthesized R10-class + R6-E1 + valids + edges)

Seeds generated from allowed shape descriptions only (no repro/corpus reads):
R10 sizes x sparse/period/alphabet textures x 4 selectors; R6 floors
(zeros-43, runs-24); edges (n=0,1,2,21,22,24,25); multi-block
(4096/16384/62880/62881/65536); 768 mutants over the 8 R10 ops
(append_garbage/dup_concat/byte1/swap2/bit1/bit3/byte4/splice_ins);
truncations; garbage; plus 80 no-env walk-path mutant decodes (Phase D,
file-capped). Script: `gen_run.py`, `phase_d.py`. Corpus: `corpus/` (320 raw,
320 streams, 768 mutants).

- Totals: **2082 cells, 0 crashes, 0 ASan/UBSan hits, 0 roundtrip
  mismatches** (enc 320 ok / 0 bad; dec 860 ok / 902 refuse / 0 bad).
- Refusals are fail-closed exit-10 with no output corruption signal. 0-crash
  bar holds.
- Logs: `logs/03-corpus-run.log`, `logs/03b-phaseD.log`.

## 4. Linux portability (black-box + real Linux build)

Real build in docker `debian:bookworm-slim` (this lane's `linbuild/` copy):
gcc 12.2.0 + GNU Make 4.3.

- `make all`: exit 0. `make unit`: exit 0, 933 PASS lines. Spec pins hold:
  enc0 = `ff`, enc1('A') = `00 01 00 00 00 41 ff`.
- ASan+UBSan+LSan unit on Linux: 33/34 binaries exit-0-clean; test_roundtrip
  trips LSan only (see finding F2).
- Symbols/link (macOS artifacts): links libSystem only (+ ASan rt when
  sanitized); undefined symbols are pure libc (stdio/stdlib/string/signal:
  fread/fwrite/malloc/realloc/free/getenv/strcmp/strtoul/signal/…); zero
  Darwin-only symbols. `-std=c11 -pedantic` rebuild: zero warnings.
- Makefile uses GNU-isms (`$(wildcard)`, `$(filter-out)`, `?=`, pattern
  rules, `.PHONY`): fine on Linux + macOS (both ship GNU make 4.3 / 3.81);
  BSD make incompatible — noted, not a Linux blocker.

### Findings

- F1 (enc-lane, low): 2 gcc-only `-Wmaybe-uninitialized` warnings,
  `lzmesh_enc.c:2132-2133` (`lenb[1]`, `lenb[2]`). Clang silent. No runtime
  evidence (ASan/UBSan + both unit suites green). Needs lane-side triage
  (real init gap vs -Wmaybe FP); this lane cannot read source to decide.
  Repro: `make all` with gcc 12.2.0 (log `linbuild/LINUX-BUILD-LOG.txt`).
- F2 (test-lane, nit): LSan reports 20 leaks / 55,372 B, **all allocated
  from `tests/unit/test_roundtrip.c`** (`shape_fib:402`, `shape_skew:380`,
  `shape_uniform:364` x7, `main` x11). Zero port-lib frames in any stack.
  Harness artifact (test vectors never freed, one-shot process). Functional
  result unaffected: roundtrip 127/0/4 with `detect_leaks=0`. Repro:
  Linux `make unit` with `-fsanitize=address,undefined` +
  `ASAN_OPTIONS=detect_leaks=1` (log `linbuild/LINUX-SAN-UNIT-LOG.txt`).

### Linux blockers: NONE. Gaps

- No MSVC / BSD / 32-bit coverage; gcc-12 only (no gcc-13/14 skew check —
  no newer toolchain available in-window).
- Source-level `_DARWINism`/extension scan not permitted under this lane's
  wall; substituted symbol/link/pedantic evidence (all clean).
- F1/F2 need lane-owned follow-up (enc lane / test lane).

## Artifacts

`logs/00-identity.log`, `logs/01-asan-build.log`, `logs/02-unit-build.log`,
`logs/02-unit-perbinary.txt`, `logs/02b-strict-rerun.log`,
`logs/03-corpus-run.log`, `logs/03b-phaseD.log`, `logs/04-linux-build.log`,
`logs/04b-linux-unit.log`, `logs/04c-linux-san.log`, `gen_run.py`,
`phase_d.py`, `corpus/`, `build/` (macOS ASan artifacts),
`linbuild/` (Linux artifacts + LINUX-*.txt), `pedchk/`.
No commits. Portrepo untouched (verified: all work under `tmp/sanitizer/round1/`).
