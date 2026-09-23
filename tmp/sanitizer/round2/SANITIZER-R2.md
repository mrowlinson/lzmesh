# SANITIZER-R2 — M35-DUT round (closes R1 M34→M35 staleness)

## Verdict: GO

Zero memory-safety findings in port code on M35 across macOS + Linux
ASan/UBSan (+LSan signal on Linux). Unit 933/0 under sanitizers both
platforms. New-code corpus (TC2 + B2 over-long) 0-crash, 0-hit. R1
findings F1/F2 both carried (lane-owned, neither a port defect).

## DUT identity (black-box metadata, frozen at copy 12:55Z)

- Merge state: M35 (enc-u32 SHAPE-R-TC2 + dec-c19 B2-accept). Log:
  `logs/00-identity.log`.
- enc 5735 lines `c605ad41…278eeaf`, dec 1751 lines `e181dbf0…ba79c96`,
  port_cli 226 `c1d663cb…62236f` (=R1 hash, unchanged),
  lzmesh.h 70 `c5f46459…a4937` (=R1), Makefile 73 `f8d09063…24d5d` (=R1).
- Method: portrepo copied to `build/` (repo untouched); all builds via
  `make` with CLI-passed variables only. No source read (build+run only).

## 1. ASan+UBSan build

- Flags: `CC=cc CFLAGS='-O1 -g -std=c11 -Wall -Wextra -Iinclude
  -fsanitize=address,undefined -fno-omit-frame-pointer'`
- Toolchain: Apple clang 21.0.0, arm64-darwin27. Exit 0, zero warnings.
- Log: `logs/01-asan-build.log`.

## 2. Unit suite under ASan/UBSan (macOS)

- `make unit`: exit 0 — 933 PASS / 0 FAIL over 34 binaries, per-binary
  EXACTLY M33/M34 baseline (m24-u6q-dec 19/0 + m26-shaper12b-veto 24/0
  confirm R19's live test-lane re-pin of the M35-T4 925/8).
- Zero sanitizer hits (0 AddressSanitizer/UBSan/runtime-error lines).
- Strict re-run (strict_string_checks + stack_use_after_return +
  invalid_pointer_pairs, UBSan halt_on_error): 34/34 clean.
- Triage: nothing to triage — no hit, no FAIL. 933/0 expectation met.
- Logs: `logs/02-unit-asan.log`, `logs/02b-strict-rerun.log`.

## 3. Corpus run (NEW-code-focused, ASan+UBSan port_cli)

Script `gen_run_r2.py` (black-box; shapes from allowed descriptions only).
Totals: 2698 ops (enc 496 ok / 0 bad; dec 1341 ok / 861 refuse / 0 bad),
0 crashes, 0 ASan/UBSan hits, 0 roundtrip mismatches. Log: `logs/03-corpus-run.log`.

- Phase A TC2: FLIP [A14,X2,B14,Y1] n31 + D1–D5 proxies at pinned n/R +
  lead-sweep x R1..9 x 2 patterns x e01/e05/e09 + veto shapes. 195 COMP
  collected. FLIP/D1/D2 emit at EXACT lane-pinned sizes (31/31/32B) —
  family reconstruction confirmed. All self-decode byte-exact.
- Phase B B2 over-long: 900 forged from port COMP (bo==fo RAW-len,
  S2.3/S2.5 framing): 540 accept / 540 byte-identical to 1B short form
  (c19 accept path genuinely exercised); 360 no-fixup FF-flips refuse
  fail-closed. Proved black-box: lenc counts BYTES (lenc+4 accepts,
  lenc-same refuses). 0 B2-DIFF.
- Phase C R10-47 proxies (15 sizes x sparse/period/alphabet x 4 sels) +
  E1 zeros-43/runs-24 + edges n=0,1,2,21,22,24,25 + multi-block
  4096/16384/62880/62881/65536. All roundtrips exact.
- Phase D mutants (8 R10 ops + truncations + garbage, 80 sampled COMPs):
  all fail-closed or exact, 0 bad.
- 0-crash bar holds.

## 4. Linux portability re-check (docker debian:bookworm-slim, gcc 12.2.0)

- `make all`: exit 0. `make unit`: exit 0, 933/0 per-binary identical to
  macOS. Pins: enc0=`ff`, enc1('A')=`00 01 00 00 00 41 ff`.
- Sanitized `make unit` (gcc ASan+UBSan, Linux default LSan on): 806
  passes then stops at test_roundtrip = 33/34 clean + roundtrip-only
  trip — the EXACT R1 F2 pattern (933−127=806).
- Symbols/link (macOS ASan artifacts): libSystem only (+ ASan rt);
  undefined = pure libc (fread/fwrite/malloc/realloc/free/getenv/
  strcmp/strtoul/signal/…). Zero Darwin-only symbols.
- `-std=c11 -pedantic` rebuild: zero warnings. Makefile GNU-isms note
  carried from R1 (BSD make incompatible, not a Linux blocker).
- Logs: `logs/04-symbols-pedantic.log`, `logs/04b-linux-build.log`,
  `logs/04c-linux-unit.log`, `logs/04d-linux-san.log`.

### Findings (carried, lane-owned)

- F1 (enc-lane, low) CARRIED: same 2 gcc-only `-Wmaybe-uninitialized`
  (`lenb[1]`, `lenb[2]` in `lzmesh_u16_l0_emit`, now lines 2143–2144,
  −O2 only; clang + ASan-−O1 builds silent). No runtime evidence
  (all suites + 2698-cell corpus green). Repro: `make all` gcc 12.2.0.
- F2 (test-lane, nit) CARRIED-BY-SIGNATURE: Linux sanitized unit trips
  only at test_roundtrip with all 33 predecessors clean — identical to
  R1, where frames were 100% test-lane (`test_roundtrip.c`, zero port
  frames). Frame-level re-capture blocked by ENV-1 (below); signature
  + R1 attribution stand.
- ENV-1 (environment): staging dirs `build/`, `linbuild/`, `pedchk/`
  deleted mid-round by an unknown external actor (between the Linux-san
  run and the LSan follow-up; logs + script survived). No re-run
  possible for M35 afterward (see STALE-1). All verdict evidence was
  already flushed to `logs/`.
- STALE-1 (next round): live portrepo moved during R2 — dec is now
  1879 lines `2724056c…` (was M35 1751 `e181dbf0…`); enc still M35
  (5735 `c605ad41…`). Next sanitizer round re-baselines on the new dec.

### Linux blockers: NONE. Gaps

- LSan frame text not re-captured for M35 (ENV-1); F2 carried by
  signature + R1 frame proof.
- No MSVC / BSD / 32-bit / gcc-13/14 coverage (same as R1).
- No source-level Darwinism scan (wall); symbol/link/pedantic clean.
- Unit blind spots (TC1/TC2/trailing-short pins) still test-lane-owed;
  this round's corpus covers the shapes behaviorally (195 TC2 COMPs).

## Artifacts

`logs/00-identity.log`, `logs/01-asan-build.log`,
`logs/02-unit-asan.log`, `logs/02b-strict-rerun.log`,
`logs/03-corpus-run.log`, `logs/04-symbols-pedantic.log`,
`logs/04b-linux-build.log`, `logs/04c-linux-unit.log`,
`logs/04d-linux-san.log`, `logs/04e-linux-lsan.log` (ENV-1 witness),
`gen_run_r2.py`. (`build/`, `linbuild/`, `pedchk/` deleted externally —
see ENV-1. `corpus/` holds no files: generator drives port_cli
in-process.) No commits. Portrepo untouched.
