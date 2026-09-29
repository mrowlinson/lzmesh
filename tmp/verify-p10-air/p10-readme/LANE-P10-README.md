# LANE-P10-README — port/README.md ## Performance rewrite (owner policy)

## Job
- Replace void P1-vs-P6 port-vs-port section with current lzmesh-vs-Apple
  numbers only, per level, measured same-corpus black-box. No wave history.
- Venue: AIR CPU ONLY (MacBookAir.lan, M1, ncpu=8, macOS 27.0.1,
  Apple clang 21.0.0). Air checkout ~/Projects/LZMESH-cleanroom @ ed9443a8,
  clean (verified, untouched). Scratch /tmp/p10readme (own dir; /tmp/p10verify*
  left alone). Slot: only bench on box (ps clean, load1 ~1.2-1.3).
- Scope kept: docs + port/bench/oracle-bench.py only. port/src, port/include,
  port/Makefile untouched (diff --stat proves). No push. No local bench
  (local runs were byte-compares + cmp repro only, zero timing quoted).

## Method
- Port medians: git-archive 7164e869 port/ -> Air, `make clean && make
  port_cli bench` (rc=0, 0 warnings = the one clean make), corpus pins OK
  (mkcorpus --check 3/3, sha256 match PERF.md), then run_gated.sh single-bin
  BENCH_RUNS=5 BENCH_REPS=7 (n=35/cell). 5/5 PASS, 168 rows/TSV, 0 refusals.
- Apple medians: NEW port/bench/oracle-bench.py (same CLI/TSV schema as
  bench.c; ORACLE_PROBE env; warmup + determinism + roundtrip checks mirrored).
  Shipped tmp/portrepo/oracle_probe binary (34KB, sha256 5bd4fef5... both ends,
  libSystem-only) to Air; same corpus/levels/n, same gated single-bin driver.
  5/5 PASS, 168 rows/TSV, 0 refusals.
- Asymmetry (disclosed in README + tool header): port in-process vs Apple
  1-spawn/sample (~2-4ms overhead). Apple in-process >= piped, always.
  "Apple leads" cells (enc L1/L5/L9 x text/mixed) = conservative claims.
  "Port higher" cells = NO CLAIM (favor port by construction).
- PGO note re-measured (kept, new numbers): `make pgo` rc=0 with exactly the
  1 expected warning (port_cli no-profile-data, per Makefile comment);
  PGO enc == normal enc 12/12; interleaved --ab n=35.

## Results (medians, MiB/s; bands+n+verdicts in cmp-port-vs-apple.txt)
- enc text-256k:   L0 118.26/59.49  L1 15.62/51.76  L5 11.80/49.04  L9 5.71/41.11
- enc mixed-128k:  L0 45.39/38.92   L1 20.41/36.50  L5 14.68/35.50  L9 7.02/28.69
- enc zeros-64k:   L0 1008.06/24.18 L1 1524.39/24.02 L5 1524.39/23.97 L9 1524.39/20.00
- dec text-256k:   L0 564.33/75.77  L1 250.00/82.90  L5 255.36/84.21  L9 257.20/84.07
- dec mixed-128k:  L0 606.80/44.03  L1 573.39/50.17  L5 600.96/50.75  L9 576.04/50.65
- dec zeros-64k:   L0 62500.00/28.13 L1 62500.00/28.02 L5 62500.00/28.10 L9 62500.00/28.10
- cmp verdicts: 24/24 SEPARATED (n=35/35 every cell). Both cmp files
  reproduce byte-identically from committed TSVs (local re-run diff-clean).
- PGO text-256k: enc L9 +16.4%, dec L1 +44.5% / L5 +44.3% / L9 +43.9%
  (all SEPARATED); caveat enc L0 -1.4% SEPARATED slower. cmp-pgo.txt
  verdicts 15 SEP / 9 OVERLAP (zeros all OVERLAP, timer floor).

## Byte finding (disclosed in README, NOT a regression)
- Port enc vs AIR oracle on corpus: 9/12 ident; mixed-128k e01/e05/e09 differ
  (e01 same len 34181 @char1152; e05 32799v32796 @char2; e09 32708v32707 @char8).
- Local oracle (27.0) shows the SAME 3 diffs, same sizes; local Apple bytes ==
  Air Apple bytes sha256-identical all 3 -> NO OS drift on this corpus.
- Gated-commit port (e582954c) bytes == current port bytes all 3 -> pre-existing,
  outside gated battery range; gated 15792/15792 untouched. All outputs valid
  (apple-self-rt OK 3/3, port-dec-apple OK 3/3).
- Timing impact: none claimed away — each side decodes its own bytes, inputs
  size-matched within 3B, disclosed in-method.

## Gate log refs (all committed under tmp/verify-p10-air/p10-readme/)
- gated-port/GATE.log: 5/5 PASS load1 1.22-1.29 thr 16 pin taskpolicy-t0l0
- gated-apple/GATE.log: 5/5 PASS load1 1.29-1.34 thr 16 pin taskpolicy-t0l0
- gated-pgoab/GATE.log: 10/10 PASS (5 pairs) load1 1.29-1.34, pins match
- port-gated.log / apple-gated.log / pgo-ab.log: driver transcripts (rc 0)
- build.log: clean make, 0 warnings. pgo-build.log: 1 expected warning.
- ident.log: 12-cell port-vs-Air-oracle loop record. run*.log: all empty.
- Wall clock: 2026-09-29T14:42:02Z-14:42:11Z port+apple; PGO +~2min after.

## Follow-ups (not this lane)
- docs/PERF.md oracle columns still read "not run" + "no oracle harness exists
  in bench/" — now stale; PERF.md owned by p10-record lane, left for merge.
