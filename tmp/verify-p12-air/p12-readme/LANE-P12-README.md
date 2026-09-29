# LANE-P12-README — port/README.md ## Performance refresh (owner policy)

## Job
- Refresh ## Performance to CURRENT lzmesh-vs-Apple numbers on the P12
  merged tree only. No wave history. Same structure + honesty discipline
  as P11 precedent (commit e89f3a11).
- Venue: AIR CPU ONLY (MacBookAir.lan, M1, ncpu=8, macOS 27.0.1,
  Apple clang 21.0.0). Air checkout ~/Projects/LZMESH-cleanroom @
  ed9443a8, clean (verified before + after, untouched). Scratch
  /tmp/p12readme (own dir; /tmp/p11* left alone). Slot: only
  bench on box (ps clean, load1 1.26-1.44).
- Scope kept: port/README.md + evidence ONLY. bench tooling unchanged
  (zero diff fdbb41b0..P11 tip on bench.c/cmp.py/run_gated.sh/
  oracle-bench.py). port/src, port/include, port/Makefile, tests
  untouched (diff --stat proves). No push. No local bench (local
  runs were cmp.py arithmetic on pulled TSVs only, zero timing quoted).

## Method
- Port medians: git-archive fdbb41b0 port/ -> Air, `make clean && make
  port_cli bench` (rc=0, 0 warnings = the one clean make), corpus pins
  OK (mkcorpus --check 3/3, sha256 match P11 PERF pins), then
  run_gated.sh single-bin BENCH_RUNS=5 BENCH_REPS=7 (n=35/cell).
  5/5 PASS, 168 rows/TSV, 0 refusals.
- Apple medians: RE-RAN back-to-back on this tree (P11 TSVs NOT reused;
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
  the 1 expected warning (same -Wprofile-instr-out-of-date text as P11,
  per Makefile comment); PGO enc == normal enc 12/12 (rc=0, non-empty,
  cmp-clean); interleaved --ab n=35, 10/10 PASS.
- Path trap (caught, no evidence harmed): normal port_cli lives at
  ./port_cli, not ./bench/port_cli (rc=127 there). First PGO-ident
  loop hit it on all 12 cells; non-empty guards caught it, redone
  correctly. Committed pgo-ident.log is the correct run.
- Backblaze: bztransmit spiked ~21:25Z (91% CPU) BEFORE any timing;
  idle during all campaigns (no bztransmit in ps, bzfilelist 0.0%,
  load1 1.26-1.44). No loadlog caveat needed.

## Results (medians, MiB/s; bands+n+verdicts in cmp-port-vs-apple.txt)
- enc text-256k:   L0 123.33/59.36  L1 29.13/51.70  L5 21.78/49.15  L9 9.99/41.35
- enc mixed-128k:  L0 72.13/38.94   L1 37.61/36.52  L5 28.09/35.56  L9 12.02/28.87
- enc zeros-64k:   L0 1524.39/24.26 L1 2976.19/23.93 L5 2976.19/23.92 L9 2976.19/20.22
- dec text-256k:   L0 564.33/75.46  L1 249.75/82.49  L5 253.81/83.68  L9 255.62/84.19
- dec mixed-128k:  L0 606.80/44.11  L1 570.78/50.28  L5 603.86/50.50  L9 570.78/50.39
- dec zeros-64k:   L0 62500.00/28.19 L1 62500.00/28.16 L5 62500.00/28.19 L9 62500.00/28.16
- cmp verdicts: 24/24 SEPARATED (n=35/35 every cell but one zeros-dec
  n=34/35). cmp file reproduces byte-identically from committed TSVs
  (local python3 cmp.py re-run, diff-clean).
- Gaps (Apple leads, conservative): text +77.4/+125.7/+314.1%, mixed
  L5/L9 +26.6/+140.2% — verbatim from cmp uplift column. 5 cells.
- FLIP vs P11: mixed enc L1 is now port-higher (37.61 vs 36.52,
  -2.9% SEPARATED) -> moved to the NO-CLAIM bucket per honesty
  discipline (port-higher-by-construction). README gap bullet covers
  5 cells; no-claim bullet now names mixed enc L1.
- PGO text-256k: enc L9 +17.7%, dec L1 +47.9% / L5 +48.5% / L9 +46.9%
  (all SEPARATED); caveat enc L0 -1.7% SEPARATED slower. cmp-pgo.txt
  verdicts 14 SEP / 10 OVERLAP (zeros 8 OVERLAP timer floor +
  mixed-enc-L0 + text-dec-L0 suspect-opt:run1). README no longer says
  "all SEPARATED" — it says "quoted cells SEPARATED".

## Byte finding (SAME as P11, NOT a regression)
- Port enc vs AIR oracle on corpus: 9/12 ident; mixed-128k e01/e05/e09
  differ with IDENTICAL sizes+offsets to P11 (e01 34181@1152; e05
  32799v32796@2; e09 32708v32707@8) -> same, no re-trace needed
  (P10/P11 already proved pre-existing).
- All outputs valid (apple-self-rt OK 3/3, port-dec-apple OK 3/3).
- Timing impact: none claimed away — each side decodes its own bytes,
  inputs size-matched within 3B, disclosed in-method.

## Gate log refs (all committed under tmp/verify-p12-air/p12-readme/)
- gated-port/GATE.log: 5/5 PASS load1 1.40-1.44 thr 16 pin taskpolicy-t0l0
- gated-apple/GATE.log: 5/5 PASS load1 1.41 thr 16 pin taskpolicy-t0l0
- gated-pgoab/GATE.log: 10/10 PASS (5 pairs) load1 1.26-1.28, pins match
- port-gated.log / apple-gated.log / pgo-ab.log: driver transcripts (rc 0,
  diff-clean vs GATE.logs)
- build.log: clean make, 0 warnings. pgo-build.log: 1 expected warning.
- ident.log: 12-cell port-vs-Air-oracle loop record. pgo-ident.log: 12/12.
- run*.log: all empty. Wall clock: 2026-09-29T21:27:55Z-21:28:47Z.
