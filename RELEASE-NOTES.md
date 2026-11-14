# RELEASE-NOTES.md — lzmesh 1.0.0 production cut (2026-11-14)

Production cut of the clean-room LZMESH port for ArticleKit on Apple
(iOS/macOS below 27), Android (NDK) and Web (wasm). Fixes all five
consumer-review ship blockers (B1–B5) with output bytes unchanged.

- Gated code HEAD: `965bab709` (B5 version commit).
- Docs HEAD (this tree): `6a2f9230b` (port README gate section;
  docs-only, no code delta past the gated HEAD).
- Release export: `port/release/export.sh 6a2f9230b <outdir>` →
  1986 files, tree-sha256
  `85dab160565eeddb7ac59b5d2332a7df85e1b1eae18f25ce43d60526f58211d2`,
  0BSD LICENSE included, `make unit` exit 0 with zero warnings in
  the exported tree.

## What changed (vs 10e4ee30d)

- B1 (`7e7920c80`): all `LZMESH_*` research knobs (~37 env names incl.
  `LZMESH_SCALAR`, plus the 6 `LZMESH_I5_*`/`LZMESH_U9_SKIP` per-encode
  knobs) and all 22 `fprintf(stderr)` traces compile out of the
  default build via `LZMESH_RESEARCH` (`-DLZMESH_ENABLE_RESEARCH`
  restores every body verbatim). Release objects import neither
  `getenv` nor `fprintf`/`stderr`. Release bytes == research build
  with clean env (160/160 differential cells identical).
- B2 (`8c1c756d2`): release build holds no mutable process-global
  state: zero bss/data symbols, zero cached statics, no
  non-reentrant libc calls (audit + ThreadSanitizer clean). Three
  175KB stack buffers (run-scan fuse + two rep-floor blocks) moved
  to the heap — the encoder previously overflowed stock 512KB
  pthread stacks. Worst static nesting is now ~400KB (`lzmesh.h`
  documents 512KB minimum / 1MB+ recommended). New
  `tests/unit/test_concurrency.c`: 8 threads x E00/E01/E05/E09,
  1184 checks, byte-identical to single-threaded.
- B3 (`1f95a1856`): 201 internal symbols file-static; `nm -g`
  reports exactly the 5 public API symbols (list below). 56
  newly-exposed dead helpers kept with `__attribute__((unused))`;
  3 extern-style unit tests converted to TU-include style.
- B4 (`59847e86d`): `-DLZMESH_API_PREFIX=<pfx>` renames the 5
  public symbols (verified `ak_lzmesh_*`, prefixed smoke PASS).
- 32-bit fix (`f3c43f784`, found via wasm32): the decoder's
  lit-bound check `(size_t)lit_used + (size_t)run` wrapped on
  32-bit `size_t` and fail-opened on forged giant lit runs; all 11
  replay copies now compare in 64-bit. 64-bit behavior unchanged.
- B5 (`965bab709`): version 1.0.0, CHANGELOG entry, DECISIONS log.

## Gate results (at 965bab709)

Black-box battery vs the Apple oracle (`libcompression.dylib`,
this Mac), selectors e00/e01/e05/e09, tier full:

- Full corpus, seeds 0–16: 12784 cells, 0 fail, PASS.
- Holdout, seeds 17–20: 3008 cells, 0 fail, PASS.
- Fresh slice, seeds 21–24: 3008 cells, 5 fail — findings.jsonl
  byte-identical to the pre-cut baseline at `10e4ee30d` (0 NEW).
- `make unit`: 48/48 binaries exit 0, fail=0, zero warnings.

## Exported symbols (`nm -g liblzmesh.a`)

```
_lzmesh_decode
_lzmesh_decode_scratch_size
_lzmesh_decoded_size
_lzmesh_encode
_lzmesh_encode_scratch_size
```

## Per-target object sizes (-O2)

| Target | Toolchain | enc.o | dec.o |
|---|---|---|---|
| arm64 macOS (host) | Apple clang 21 | 222784 | 47416 |
| wasm32-wasi | wasi-sdk 24 (clang 18) | 198226 | 72578 |
| arm64 Android | Apple clang 21 `--target=aarch64-linux-android21`, no NDK sysroot | n/a (needs NDK headers) | 48344 (codegen-only) |

Host `liblzmesh.a`: 270608 bytes. wasm32 unit suites: 46/46
runnable pass under node (1MB link stack, `-z stack-size=1048576`;
2 guard-page probes skip — no mprotect under WASI; concurrency
builds under wasi-threads but node cannot run threads;
`test_m19_cli_cap` is host-only). 160/160 wasm-vs-native
encode/decode cells byte-identical. Android NDK is not installed
here: lib sources are pure C11 + libc + guarded NEON (no POSIX
beyond libc), and the decoder object codegen-verified for
aarch64-android; the encoder additionally needs only standard NDK
headers. All ship targets are little-endian; word loads are
explicit-LE with big-endian legs (reviewed, not executed).

## Perf: port vs Apple oracle per level (encode)

Gated in-process matrix, n=70/side, Apple M5 Max, macOS 27.2.1,
Apple clang 21 `-O2`, load1 9.1–19.6, 0 gate refusals, both sides
in-process (`bench/bench` vs `bench/abench`). MiB/s medians, port /
Apple; all 8 text/mixed encode cells SEPARATED (Apple faster):

| Corpus | L0 | L1 | L5 | L9 |
|---|---|---|---|---|
| text-256k | 704 / 1534 (-54%) | 167 / 457 (-63%) | 150 / 352 (-57%) | 109 / 277 (-61%) |
| mixed-128k | 580 / 1220 (-52%) | 242 / 731 (-67%) | 176 / 494 (-64%) | 144 / 324 (-56%) |

Per level (both corpora): L0 ~-53%, L1 ~-65%, L5 ~-61%,
L9 ~-58% — the port encodes at roughly one-third to one-half Apple
speed. Zeros cells are timer-floor artifacts (NO-CLAIM per repo
rule). Bytes: IDENT 9/12 + the same 3 mixed DIVs every run (within
3 B, pre-existing, gate-clean).

Speed work evaluated, none shipped (repo SEPARATED-bar discipline,
nothing met it): `-O3` (16/16 OVERLAP), PGO (byte-identical,
16/16 OVERLAP here; stays opt-in `make pgo`), base-vs-tip A/B
(16/16 OVERLAP — B1–B5 performance-neutral, no regression).
Profile: encode is parse-bound (`lzmesh_u37_parse` ~73%); matching
Apple needs finder redesign (future work, needs a quiet box).

## Remaining known mismatches

The 5 fresh-slice ENC_DIFFs (pre-existing, identical at `10e4ee30d`
and `965bab709`):

- s21-n262144-alphabet e05 + e09 (o234023/p234032)
- s22-n255-alphabet e01 (o131/p131, same length, bytes differ)
- s24-n49-alphabet e09 (o55/p49)
- s24-n65536-alphabet e09 (o58594/p58587)

Plus the 3 mixed-corpus bench DIVs (e01 same-length bytes differ;
e05/e09 within 3 B; every output self-roundtrips and cross-decodes).
Decode of forged giant inputs is fail-closed on 32- and 64-bit.
Stack floor: encode needs ≥512KB thread stacks (see `lzmesh.h`).
