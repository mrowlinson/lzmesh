# FUZZDEC — decoder malformed-input fuzz + encoder sanitizer census

- WT: `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fuzzdec/wt/r`, branch
  `lanes/fuzzdec` off `1e1860c19`. Harness commit `920daf51a` (prior exec,
  died mid-campaign; this file completed by continuation exec per
  BRIEF2.md). Scratch + TMPDIR:
  `/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/fuzzdec/tmp-api-tmp/`
  (all builds + campaign output there; nothing in-tree).
- Scope per BRIEF.md: (1) mutational fuzz of the decoder entries with
  ASan+UBSan, ≥30 CPU-min; (2) encoder sanitizer census over generated
  cells with hash-compare vs release build; (3) truncated-feed coverage
  via prefix decoding (the API has no streaming decode).
- Status: SKELETON. Sections below fill in as steps complete.

## Harness design

`port/fuzz/lzmesh_fuzz.c` (`LLVMFuzzerTestOneInput`): calls
`lzmesh_decoded_size`, `lzmesh_decode` (NULL scratch and caller scratch),
`lzmesh_decode_strict`, each at full-size clamped destination (≤16 MiB),
half-size, 1-byte, and 0 destinations, plus NULL-dst edges, plus derived
input prefixes (size/3, size−1, data-derived). No checksum exists, so a
0 return or wrong bytes on damaged input is accepted behaviour; the
contract under test is no crash / no OOB / no UB / no hang.

libFuzzer itself cannot link on this host: Apple clang 21.0.0 ships no
`libclang_rt.fuzzer_osx.a` (verified 2026-12-13:
`ld: library '.../lib/darwin/libclang_rt.fuzzer_osx.a' not found`; no
non-Xcode clang on PATH). The campaign therefore ran the committed
standalone mutational driver (`work/standalone_fuzz_main.c`, scratch)
over the same entry point with `-fsanitize=address,undefined
-fno-sanitize-recover=all`: corpus pool mutation (bit flips, interest-int
writes, truncate/extend/splice/shuffle), per-exec alarm(3) hang guard,
current mutant written to disk before each exec so an abort preserves
the input. See `port/fuzz/README.md`.

## Seed corpus

Scratch `fuzz-corpus/`: 1595 files — valid tip-encoded streams over
census shapes (zeros, random/inc, text/words, periodic per7/per64k,
pool-frag, dense2/dense4, runs, sparse, mixed; sizes 0..1 MiB; levels
e00/e01/e05/e09) plus bitflip mutants (`flip-*`, 530) and truncations
at 0.25/0.5/0.9 (`trunc-*`). The killed prior run added no coverage
files (standalone driver does not grow the corpus).

## Killed prior run — harvest (BRIEF2 step 1)

No crash artifacts: no `crash-*`/`leak-*`/`timeout-*`/`oom-*` files in
`fuzz-out/` or `fuzz-corpus/` (12 workers × 600 s were stopped when the
exec died). All 12 `fuzz-out/campaign/current-w*.bin` share mtime
14:27:01 (a sanitizer abort would freeze that worker's file earlier),
so every worker was alive at kill. The 12 in-flight inputs plus the
smoke current input were replayed single-shot under a freshly built
ASan+UBSan runner (`campaign2/replay`): 13/13 exit 0, no report.
No finding carries over from the killed run.

## Decoder campaign (BRIEF2 step 2)

TODO: foreground runs, wall time + exec counts from driver stats.

## Findings

TODO: CLEAN with numbers, or crash+fix evidence per finding.

## Encoder sanitizer census (BRIEF2 step 3)

TODO: cell count + zero-report check + hash-diff re-derived from
`encsan/` artifacts.

## Gates

TODO: `make test` (BUILDDIR in scratch), ASan spot run.

## Residual risk

TODO.
