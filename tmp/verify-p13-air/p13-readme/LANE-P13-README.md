# LANE-P13-README — port/README.md ## Performance refresh (owner policy)

## Job
- Refresh ## Performance to CURRENT lzmesh-vs-Apple numbers on the P13
  merged tree only. No wave history. Same structure + honesty discipline
  as P12 precedent (commit 0199f229).
- Venue: AIR CPU ONLY (MacBookAir.lan, M1, ncpu=8, macOS 27.0.1,
  Apple clang 21.0.0). Air checkout ~/Projects/LZMESH-cleanroom @
  ed9443a8, clean (verified before + after, untouched). Scratch
  /tmp/p13readme (own dir; /tmp/p12* left alone; removed at end).
  Slot: only bench on box (ps clean, load1 1.19-1.60).
- Scope kept: port/README.md + evidence ONLY. bench tooling unchanged
  (zero diff fdbb41b0..f6e9f25c on port/bench/ + port/Makefile).
  port/src, port/include, port/Makefile, tests untouched
  (diff --stat proves). No push. No local bench (local runs were
  cmp.py arithmetic on pulled TSVs only, zero timing quoted).

## Method
- Port medians: git-archive f6e9f25c port/ -> Air, `make clean && make
  port_cli bench` (rc=0, 0 warnings = the one clean make), corpus pins
  OK (mkcorpus --check 3/3, sha256 match P11/P12 PERF pins), then
  run_gated.sh single-bin BENCH_RUNS=5 BENCH_REPS=7 (n=35/cell).
  5/5 PASS, 168 rows/TSV, 0 refusals.
- Apple medians: RE-RAN back-to-back on this tree (P12 TSVs NOT reused).
  Same oracle-bench.py + shipped tmp/portrepo/oracle_probe binary
  (sha256 5bd4fef5... both ends, libSystem-only), same
  corpus/levels/n, same gated single-bin driver. 5/5 PASS,
  168 rows/TSV, 0 refusals.
- Asymmetry (disclosed in README + tool header, unchanged): port
  in-process vs Apple 1-spawn/sample (~2-4ms overhead). Apple
  in-process >= piped, always. "Apple leads" cells = conservative.
  "Port higher" cells = NO CLAIM (favor port by construction).
- PGO note re-measured (kept, new numbers): `make pgo` rc=0 with exactly
  the 1 expected warning (same -Wprofile-instr-out-of-date text as P12,
  log identical modulo scratch path); PGO enc == normal enc 12/12
  (rc=0, non-empty, cmp-clean); interleaved --ab n=35, 10/10 PASS.
- Probe trap (caught, no evidence harmed): oracle_probe is stdio
  ([probe, op, sel], DECODE_SIZE env for dec) — first smoke used file
  args (rc=2), then missed DECODE_SIZE. Redone correctly, ROUNDTRIP-OK.
- Backblaze: idle during all timing (no bztransmit/bzfilelist in ps,
  only bzserv 0.0% + bzbmenu; load1 1.19-1.60). No loadlog caveat needed.

## Results (medians, MiB/s; bands+n+verdicts in cmp-port-vs-apple.txt)
- enc text-256k:   L0 123.09/59.58  L1 29.20/51.86  L5 21.83/49.15  L9 10.02/41.46
- enc mixed-128k:  L0 77.98/39.00   L1 38.07/36.65  L5 28.40/35.68  L9 12.01/28.63
- enc zeros-64k:   L0 1524.39/24.33 L1 2976.19/23.84 L5 2976.19/23.82 L9 2976.19/20.13
- dec text-256k:   L0 564.33/75.83  L1 250.25/83.28  L5 254.58/84.05  L9 256.94/84.34
- dec mixed-128k:  L0 606.80/44.21  L1 573.39/50.38  L5 600.96/50.44  L9 576.04/50.28
- dec zeros-64k:   L0 62500.00/28.11 L1 62500.00/28.03 L5 62500.00/28.19 L9 62500.00/28.09
- cmp verdicts: 24/24 SEPARATED (n=35/35 every cell but one zeros-dec
  n=33/35, timer-floor artifact same class as P12's n=34/35). cmp file
  reproduces byte-identically from committed TSVs (local python3
  cmp.py re-run, diff-clean).
- Gaps (Apple leads, conservative): text +77.6/+125.1/+313.6%, mixed
  L5/L9 +25.7/+138.3% — verbatim from cmp uplift column. 5 cells,
  same set as P12.
- NO FLIP vs P12: mixed enc L1 still port-higher (38.07 vs 36.65,
  -3.7% SEPARATED) -> stays in the NO-CLAIM bucket per honesty
  discipline (port-higher-by-construction). README gap bullet covers
  the same 5 cells.
- P13 delta as expected (rank-only, SMALL): mixed enc L0 +8.1%,
  L1 +1.2%, L5 +1.1%, L9 ~flat vs P12; rest noise. Quoted digits
  measured, not inflated.
- PGO text-256k: enc L9 +19.2%, dec L1 +47.6% / L5 +46.8% / L9 +46.5%
  (all SEPARATED); caveat enc L0 -1.6% SEPARATED slower. cmp-pgo.txt
  verdicts 14 SEP / 10 OVERLAP (zeros 8 OVERLAP timer floor +
  mixed-enc-L0 + text-dec-L0 suspect-opt:run1). README says
  "quoted cells SEPARATED".

## Byte finding (SAME as P12, NOT a regression)
- Port enc vs AIR oracle on corpus: 9/12 ident; mixed-128k e01/e05/e09
  differ with IDENTICAL sizes+offsets to P12 (e01 34181@1152; e05
  32799v32796@2; e09 32708v32707@8) -> same, no re-trace needed
  (P10/P11 already proved pre-existing).
- All outputs valid (apple-self-rt OK 3/3, port-dec-apple OK 3/3).
- Timing impact: none claimed away — each side decodes its own bytes,
  inputs size-matched within 3B, disclosed in-method.

## Gate log refs (all committed under tmp/verify-p13-air/p13-readme/)
- gated-port/GATE.log: 5/5 PASS load1 1.19-1.25 thr 16 pin taskpolicy-t0l0
- gated-apple/GATE.log: 5/5 PASS load1 1.31-1.37 thr 16 pin taskpolicy-t0l0
- gated-pgoab/GATE.log: 10/10 PASS (5 pairs) load1 1.55-1.60, pins match
- port-gated.log / apple-gated.log / pgo-ab.log: driver transcripts (rc 0,
  cmp-identical to GATE.logs)
- build.log: clean make, 0 warnings. pgo-build.log: 1 expected warning.
- ident.log: 12-cell port-vs-Air-oracle loop record. pgo-ident.log: 12/12.
- run*.log: all empty. Wall clock: 2026-09-30T00:07:18Z-00:08:55Z.
