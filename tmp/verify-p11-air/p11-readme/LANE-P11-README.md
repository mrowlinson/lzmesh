# LANE-P11-README — port/README.md ## Performance refresh (owner policy)

## Job
- Refresh ## Performance to CURRENT lzmesh-vs-Apple numbers on the P11
  merged tree only. No wave history. Same structure + honesty discipline
  as P10 precedent (commit e43e05db).
- Venue: AIR CPU ONLY (MacBookAir.lan, M1, ncpu=8, macOS 27.0.1,
  Apple clang 21.0.0). Air checkout ~/Projects/LZMESH-cleanroom @
  ed9443a8, clean (verified before + after, untouched). Scratch
  /tmp/p11readme (own dir; /tmp/p11verify* left alone). Slot: only
  bench on box (ps clean, load1 ~1.4-1.7).
- Scope kept: port/README.md + evidence ONLY. bench tooling unchanged
  (oracle-bench.py identical to P10 — no bench diff P10..P11 tip).
  port/src, port/include, port/Makefile, tests untouched (diff --stat
  proves). No push. No local bench (local runs were cmp.py arithmetic
  on pulled TSVs only, zero timing quoted).

## Method
- Port medians: git-archive 2aafe963 port/ -> Air, `make clean && make
  port_cli bench` (rc=0, 0 warnings = the one clean make), corpus pins
  OK (mkcorpus --check 3/3, sha256 match P10 PERF pins), then
  run_gated.sh single-bin BENCH_RUNS=5 BENCH_REPS=7 (n=35/cell).
  5/5 PASS, 168 rows/TSV, 0 refusals.
- Apple medians: RE-RAN back-to-back on this tree (P10 TSVs NOT reused;
  venue looked identical — same box/OS/harness/pin — but a fresh run
  is stronger and cheap). Same oracle-bench.py + shipped
  tmp/portrepo/oracle_probe binary (sha256 5bd4fef5... both ends,
  libSystem-only), same corpus/levels/n, same gated single-bin driver.
  5/5 PASS, 168 rows/TSV, 0 refusals.
- Asymmetry (disclosed in README + tool header, unchanged): port
  in-process vs Apple 1-spawn/sample (~2-4ms overhead). Apple
  in-process >= piped, always. "Apple leads" cells = conservative.
  "Port higher" cells = NO CLAIM (favor port by construction).
- PGO note re-measured (kept, new numbers): `make pgo` rc=0 with exactly
  the 1 expected warning (same -Wprofile-instr-out-of-date text as P10,
  per Makefile comment); PGO enc == normal enc 12/12 (rc=0, non-empty,
  cmp-clean); interleaved --ab n=35.
- CLI trap (caught, no evidence harmed): port_cli takes FULL-FORM
  selectors (`enc e01`; bare `0/1/5/9` -> rc=10, BUILD.md note is stale
  for the CLI). First ident + PGO loops used wrong argv and compared
  empty outputs; non-empty guards caught it, both redone correctly.
  Committed ident.log is the correct run.

## Results (medians, MiB/s; bands+n+verdicts in cmp-port-vs-apple.txt)
- enc text-256k:   L0 117.70/59.44  L1 27.72/51.68  L5 20.91/49.08  L9 9.74/41.62
- enc mixed-128k:  L0 44.95/39.08   L1 29.54/36.66  L5 23.21/35.49  L9 10.80/28.67
- enc zeros-64k:   L0 1524.39/24.25 L1 3125.00/23.85 L5 2976.19/23.86 L9 2976.19/20.11
- dec text-256k:   L0 564.33/75.96  L1 250.00/83.20  L5 255.36/84.26  L9 256.67/83.82
- dec mixed-128k:  L0 606.80/44.47  L1 578.70/50.17  L5 598.09/50.46  L9 570.78/50.48
- dec zeros-64k:   L0 62500.00/28.11 L1 62500.00/28.01 L5 62500.00/28.21 L9 62500.00/28.19
- cmp verdicts: 24/24 SEPARATED (n=35/35 every cell but one zeros-dec
  n=34/35). cmp file reproduces byte-identically from committed TSVs
  (local python3 cmp.py re-run, diff-clean).
- Gaps (Apple leads, conservative): text +86.4/+134.7/+327.3%, mixed
  +24.1/+52.9/+165.4% — verbatim from cmp uplift column.
- PGO text-256k: enc L9 +19.8%, dec L1 +47.0% / L5 +47.1% / L9 +47.1%
  (all SEPARATED); caveat enc L0 -0.9% SEPARATED slower. cmp-pgo.txt
  verdicts 15 SEP / 9 OVERLAP (zeros all OVERLAP, timer floor).

## Byte finding (SAME as P10, NOT a regression)
- Port enc vs AIR oracle on corpus: 9/12 ident; mixed-128k e01/e05/e09
  differ with IDENTICAL sizes+offsets to P10 (e01 34181@1152; e05
  32799v32796@2; e09 32708v32707@8) -> same, no e582954c re-trace
  needed (P10 already proved pre-existing).
- All outputs valid (apple-self-rt OK 3/3, port-dec-apple OK 3/3).
- Timing impact: none claimed away — each side decodes its own bytes,
  inputs size-matched within 3B, disclosed in-method.

## Gate log refs (all committed under tmp/verify-p11-air/p11-readme/)
- gated-port/GATE.log: 5/5 PASS load1 1.41 thr 16 pin taskpolicy-t0l0
- gated-apple/GATE.log: 5/5 PASS load1 1.43-1.71 thr 16 pin taskpolicy-t0l0
- gated-pgoab/GATE.log: 10/10 PASS (5 pairs) load1 1.55-1.58, pins match
- port-gated.log / apple-gated.log / pgo-ab.log: driver transcripts (rc 0)
- build.log: clean make, 0 warnings. pgo-build.log: 1 expected warning.
- ident.log: 12-cell port-vs-Air-oracle loop record. run*.log: all empty.
- Wall clock: 2026-09-29T17:41:31Z-17:41:47Z port+apple; PGO +~2min after.
