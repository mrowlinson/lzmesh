# FUZZDEC — decoder malformed-input fuzz + encoder sanitizer census: CLEAN

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fuzzdec/wt/r`, branch
  `lanes/fuzzdec` off `1e1860c19`. Harness commit `920daf51a` (prior exec,
  died mid-campaign; completed by continuation exec per BRIEF2.md).
  Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fuzzdec/tmp-api-tmp/`
  (all builds + campaign output there; nothing built in-tree).
- Result: **no findings**. Decoder campaign 9,315,712 execs / 60 CPU-min
  with zero sanitizer reports and zero timeouts; encoder sanitizer
  census re-verified from artifacts (508 cells × 4 legs, breaks=0,
  SHA-256 identical asan vs release on all 3,048 files per mode).
  No code fix was needed; `make test` green.

## Harness design

`port/fuzz/lzmesh_fuzz.c` (`LLVMFuzzerTestOneInput`, committed
`920daf51a`): calls `lzmesh_decoded_size`, `lzmesh_decode` (NULL scratch
and caller scratch), `lzmesh_decode_strict`, each at full-size clamped
destination (≤16 MiB), half-size, 1-byte, and 0 destinations, plus
NULL-dst edges, plus derived input prefixes (size/3, size−1,
data-derived) — the API has no streaming decode (streaming exists for
encode only), so prefixes are the truncated-feed equivalent. No
checksum exists, so a 0 return or wrong bytes on damaged input is
accepted behaviour; the contract under test is no crash / no OOB /
no UB / no hang. Each driver exec runs the full harness call above.

libFuzzer itself cannot link on this host: Apple clang 21.0.0 ships no
`libclang_rt.fuzzer_osx.a` (verified in this exec:
`ld: library '.../lib/darwin/libclang_rt.fuzzer_osx.a' not found`;
only `/usr/bin/clang` on PATH, no Homebrew LLVM). The campaign
therefore ran the scratch standalone mutational driver
(`work/standalone_fuzz_main.c`) over the same entry point with
`-fsanitize=address,undefined -fno-sanitize-recover=all`: corpus-pool
mutation (bit flips, interest-int writes, truncate/extend/splice/
shuffle, 1–8 ops), per-exec alarm(3) hang guard, current mutant written
to disk before each exec so an abort preserves the input. Builds for
this exec were rebuilt fresh from WT sources into `campaign2/`
(`fuzzdrv`, plus a single-shot `replay` runner). See
`port/fuzz/README.md`.

## Seed corpus

Scratch `fuzz-corpus/`: 1,595 files, 98,254,245 pool bytes — 270 valid
tip-encoded streams (census shapes: zeros, random/inc, text/words,
periodic per7/per64k, pool-frag, dense2/dense4, runs, sparse, mixed;
sizes 0..1 MiB; levels e00/e01/e05/e09; plus bench streams), 530
bitflip mutants (`flip-*`), 795 truncations at 0.25/0.5/0.9 (`trunc-*`).

## Killed prior run — harvest (BRIEF2 step 1)

No crash artifacts: no `crash-*`/`leak-*`/`timeout-*`/`oom-*` files in
`fuzz-out/` or `fuzz-corpus/` (12 workers × 600 s were stopped when the
exec died). All 12 `fuzz-out/campaign/current-w*.bin` share mtime
14:27:01 (a sanitizer abort would freeze that worker's file earlier),
so every worker was alive at kill. The 12 in-flight inputs plus the
smoke current input were replayed single-shot under the fresh
ASan+UBSan runner: 13/13 exit 0, no report. No finding carries over
from the killed run; its exec count is unrecoverable (no stats survived)
and is not claimed below.

## Decoder campaign (BRIEF2 step 2)

Foreground rounds in this exec (runtime-managed sessions, 600 s
per worker, sequential rounds; logs in `campaign2/run1|run2/`):

| round | worker | seed | execs | elapsed |
|---|---|---|---|---|
| run1 | r1w0 | 91001 | 1,414,510 | 600.003 s |
| run1 | r1w1 | 91002 | 1,437,599 | 600.000 s |
| run1 | r1w2 | 91003 | 1,591,142 | 600.002 s |
| run1 | r1w3 | 91004 | 1,697,576 | 600.001 s |
| run2 | r2w0 | 92001 | 1,555,792 | 600.004 s |
| run2 | r2w1 | 92002 | 1,619,093 | 600.000 s |

Total: **9,315,712 execs, 3,600 s = 60 CPU-min** (≥30 CPU-min target),
all workers exit 0, zero ASan/UBSan reports, zero alarm timeouts in
any log. The 6 final in-flight inputs were replayed single-shot:
6/6 exit 0. Per-run stats: `campaign2/run1-stats.txt`,
`campaign2/run2-stats.txt`, full logs `campaign2/run{1,2}/w*.log`.

## Findings

**CLEAN.** No crash, OOB, UB, sanitizer report, or hang in the killed
run's remains or in the 9.32M-exec continuation campaign. No fix, no
regression test needed.

## Encoder sanitizer census (BRIEF2 step 3)

Re-derived from `encsan/` artifacts in this exec (not taken on trust):

- Cells: 508 per leg = 127 generated inputs (sizes 0..16 MiB) × levels
  e00/e01/e05/e09; four legs `asan-st`, `asan-mt`, `rel-st`, `rel-mt`.
- Zero reports: `breaks=0` in every leg's TSV summary and `.err`; no
  sanitizer text in any `.err`. The ASan binary is genuinely
  instrumented (`otool -L` shows `libclang_rt.asan_osx_dynamic.dylib`;
  408 `__asan`/`__ubsan` symbols incl. abort handlers); the release
  binary has no sanitizer symbols.
- Hash compare (full, not subset): 3,048 output files per leg;
  filename sets identical asan vs rel per mode, sizes identical, and
  SHA-256 lists identical (0 diff lines, both modes; lists saved in
  `encsan-verify/*.sha256` + `*.sorted`). TSVs asan vs rel are
  identical per mode except the summary wall-time line. Sanitizer
  build shapes no encoded bytes: zero hash diffs re-verified.
  (ST vs MT plen differs on large mixed cells — a leg difference,
  expected from MT chunking, not a sanitizer effect; all flag
  columns remain 1.)

## Gates

- `make test BUILDDIR=<scratch>/build-test`: rc=0, `ROOT-TEST-GREEN`,
  zero FAIL lines (log: `campaign2/make-test.log`). In-tree unit-test
  artifacts from the run were removed afterwards; tree clean.
- Census2-plen-identical gate: N/A — no fix was made (no findings).
- ASan spot: replay runner (ASan+UBSan, recover off) over the 13
  killed-run inputs + 6 campaign-final inputs: 19/19 exit 0.

## Residual risk

- The standalone driver has no coverage guidance and does not grow or
  minimize the corpus; deep decoder paths rely on seed diversity plus
  blind mutation. 9.32M execs is strong breadth, shallow depth per
  large input (pool picks uniformly; tiny mutants dominate exec rate).
- No checksum in the format: damaged-input wrong-bytes behaviour is
  by-design acceptance, tested here only for memory safety, not for
  output correctness of damaged streams.
- Hang guard is alarm(3) per exec: a legitimately slow >3 s decode of a
  large mutant would surface as a timeout finding; none occurred.
- Streaming decode does not exist in the API; truncated-feed risk is
  covered only in the prefix-decode sense.
