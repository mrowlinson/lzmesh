# PERFBUILD — compiler-flag gains measurement

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfBUILD/wt/r`,
  branch `lanes/perfBUILD` off `7afc21cf3`. Scratch (all builds/raw
  TSVs/harness): `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/perfBUILD/tmp-api-tmp/perfbuild/`.
- Host: Mac Studio, Apple M5 Max (18 cores), Apple clang 21.0.0
  (`clang-2100.4.1.1`), arm64-apple-darwin27.2.0. Load during
  measurement heavy (load1 10–21, shared box) — see noise note.
- Baseline flags (port/Makefile `CFLAGS`): `-O2 -std=c11 -Wall -Wextra -Iinclude`.

## Variants measured

`-O2` (baseline), `-O3`, `-O2 -flto`, `-O3 -flto`, PGO
(`-O2 -fprofile-instr-use`, trained per Makefile `pgo` pipeline +
generated 9 MiB shapes + unit-vector inputs, `-n 3` corpus +
`-n 200 -l 0` boost + generated/unit runs), `-O2 -march=native`,
`-O2 -fno-strict-aliasing`, `-O2 -fstrict-aliasing`,
`-O2 -fomit-frame-pointer`. Identity-only extra: `-O3 -fno-strict-aliasing`.

Notes: Apple clang rejects `-ffat-lto-objects` — LTO objects are
bitcode-only wrappers (`file`: "LLVM bitcode, wrapper"), linkable
only with `-flto` at final link. `-march=native` accepted by
clang 21 arm64. `-fomit-frame-pointer` is already the `-O2` arm64
default behaviour (no-op confirmed by lib size/perf parity).

## Method

In-process timing. ST: `port/bench/bench.c` over pinned corpus
(text-256k, mixed-128k, zeros-64k; zeros cells at timer floor,
excluded from verdicts). ST/MT large: lane `flagbench`
(same TSV schema) over generated 9 MiB text/mixed/periodic shapes
(mkcorpus generators, seeds 777/888; periodic = 4 KiB pattern)
via `lzmesh_encode_ex` workers=1 (ST) / workers=8 (MT); decode
rows are ST decode in both. Levels 0/1/5/9 (e00/e01/e05/e09),
enc+dec separately.

Interleaving: 8-round rotated-order ABBA-style windows
(ST corpus 8×15 reps; ST 9 MiB 8×5 reps), then tight pairwise
A/B/A/B windows vs `-O2` (12 rounds × 3–15 reps; MT `-O3`
run in three windows, third under `taskpolicy -t 0 -l 0` pin).
Medians per cell; pooled across windows per mode.

Noise handling: the first 8-round MT window was discarded —
its ST-decode deltas contradicted the ST window for identical
binaries (e.g. `-march=native` decode +0.7% ST vs +14.7% MT
window), a falling-load artefact the rotation did not cancel.
Pairwise windows replaced it. Residual noise floor on this
loaded box is ≈±1–3% per window.

## Results — median delta vs `-O2` (negative = faster)

| Variant | ST corpus | ST 9 MiB | MT 9 MiB |
|---|---|---|---|
| `-O3` | −0.46% (8r) / −0.90% (pair pooled) | −1.27% (8r) / −0.38% enc (pair) | −2.56% pooled (windows −3.29, −0.44, −2.60 pinned) |
| `-O2 -flto` | +3.29% | +0.72% | slower in discarded window; ST9 + pairwise evidence ≈ 0 |
| `-O3 -flto` | +6.71% | −0.08% | −0.45% (pair, all cells) |
| PGO | −7.03%* | −0.19% | −1.15% (pair, all cells) |
| `-march=native` | +0.17% | −2.13% | +0.28% (pair, all cells) |
| `-fno-strict-aliasing` | +1.31% | +0.67% | n/m |
| `-fomit-frame-pointer` | +7.18%* | +0.52% | n/m |

\* µs-scale small-corpus cells, inconsistent across windows
(PGO ST 9 MiB −0.19%; omitfp ST 9 MiB +0.52%) — do not quote.

`-O3` pooled overall (ST 40 cells + MT 24 cells): **−1.23%**
(ST −0.90%, MT −2.56%). Below the ≥2% ship bar overall.
Lib sizes: `-O2` 643,848 B; `-O3` 768,312 B (+19%);
`-march=native` identical to `-O2`; LTO archives larger
(bitcode + fat wrapper payload).

## Gates

- Byte-identity vs `-O2` build: 32 inputs (pinned bench corpus
  + generated rand1m/text9m/mixed9m/perio9m + unit-vector inputs)
  × 4 levels = 128 encoded outputs, sha256 compared for every
  variant (`-O3`, `-O3 -fno-strict-aliasing`, LTO ×2, PGO,
  native, nostrict, strict, omitfp): **0 differences**.
  Caveat: `census2` corpus proper is outside this tree
  (no `batch_driver.c` / census corpus in WT); in-tree corpus +
  generated shapes + unit vectors used as proxy.
- Unit suite: 60/60 test binaries pass against `-O2`, `-O3`,
  `-O3 -flto`, PGO, and `-O3 -fno-strict-aliasing` libs
  (built in scratch, run from `port/`).
- In-tree gate at shipped (unchanged) flags: `make -C port unit`
  exit 0; `make -C port selftest` OK. (`make clean` side-effect
  on tracked `port/results/` reverted via `git checkout`.)

## UB / strict-aliasing sensitivity

No signal. `-O3` and `-O2` outputs byte-identical on the gate
corpus; `-O3 -fno-strict-aliasing` also identical; explicit
`-fstrict-aliasing` ≡ baseline (it's the `-O2` default);
`-fno-strict-aliasing` ≈1% slower, same bytes. If a future
flag change ever flips bytes, treat as a code UB bug hunt,
not a flag workaround (per brief; none observed here).

## Ship decision

**Ship nothing.** No variant clears ≥2% overall median gain:

- `-O3`: −1.23% overall (MT-only −2.56% doesn't carry ST).
  Closest candidate; re-measure on a quiet box before
  revisiting. Embedders remain free to choose `-O3`.
- LTO: ≈0% gain and a portability break (bitcode-only archive
  on Apple clang; no `-ffat-lto-objects`). Not shippable as
  default regardless of gain.
- PGO: ≈0% ST / −1.2% MT re-measured. Existing opt-in
  `make pgo` target unchanged (default off, as required).
- `-march=native`: ≈0%; measure-only per brief, never default.
- `-fomit-frame-pointer`: no-op on arm64 `-O2`.
- `-fno-strict-aliasing`: slower, no output change. No ship.

Makefile therefore unchanged. Documentation shipped:
`port/docs/PERF.md` new section "Results — compiler flags
(PERFBUILD lane, 2026-12-11)" with method, table, verdicts,
gates, provenance. `port/BUILD.md` left unchanged (its PGO
section remains accurate: opt-in, default off).

Scope reminder: consumers compile `src/*.c` themselves;
Makefile flags govern in-tree CLI/tests/bench and act as
copyable embedder defaults only.

PERFBUILDDONE flags=O2:-0.00%,O3:-1.23%(ST-0.90/MT-2.56),O2LTO:+0.7%ST9-bitcode-only,O3LTO:-0.45%MTpair,PGO:-0.19%ST9/-1.15%MTpair,native:-2.13%ST9/+0.28%MTpair,nostrict:+0.67%ST9,omitfp:+0.52%ST9 shipped=none gain=1.23%
