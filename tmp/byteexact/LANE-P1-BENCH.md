# LANE-P1-BENCH — perf baseline harness + numbers

Branch `lanes/p1-bench` from 136a3b2b. Bench/docs/profiling only; zero
codec change (`port/src/*`, `port/include/*` untouched).

## Done

1. O5 settled: in-process timing (`bench/bench.c` vs `liblzmesh.a`,
   CLOCK_MONOTONIC). Rationale in `port/bench/README.md`.
2. `make bench` works: builds lib + harness, runs pinned corpus,
   TSV samples on stdout, nonzero exit on any failure.
3. Corpus pinned + committed (`port/bench/corpus/`, 458,752 B):
   text-256k / mixed-128k / zeros-64k, generator `mkcorpus.py`,
   `make bench-corpus` regenerates and `--check`s drift.
4. Baseline: 5 runs x 7 reps = 35 samples/cell, 0 failures, sizes
   stable all reps. Tables + provenance in `port/docs/PERF.md`.
5. Gates: `make clean && make unit` green before runs; harness
   0 failures (roundtrip + determinism verified every rep).

## Key numbers (MiB/s medians, M1 Max, -O2)

- enc text: L0 70.9, L1 3.77, L5 4.90, L9 0.29.
- enc mixed: L0 15.3, L1 3.72, L5 6.83, L9 0.32.
- enc zeros: L0 961, L1/L5/L9 ~1453.
- dec: text 87-125, mixed 86-234, zeros 613-1736 (per-level output).
- sizes: text 138269/82232/79704/79169; mixed 87875/34181/32799/32708;
  zeros 79/27/27/27.

## Notes

- Run3 text-L9-enc transient ~2x slow (host noise; mixed-L9 same run
  on-trend). Median robust; bands keep it visible.
- Oracle columns explicitly "not run" (port-only baseline scope).
- Raw TSVs: lane scratch `tmp/p1-bench/run{1..5}.tsv` (worktree).
- No mailbox filing: no perf memos exist (per brief, no quota).
