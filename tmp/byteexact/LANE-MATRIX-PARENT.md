# LANE-MATRIX-PARENT (Round-1 gap matrix; honest-chart Air run GO)

verdict: GO (23 SEPARATED / 1 OVERLAP, all gates green, bytes 9/3
x10, independent recompute EXACT; bench-only land, port/ untouched)
base: lanes/lane-4 @b86a6403 (tip verified, drift 0)
landed: lanes/matrix-harness @9e3abf85 + lanes/matrix-gate @f466ef07
 (2 real merges --no-ff, 0 conflicts; merge-base e4d30839, disjoint sets)
box: tooling LOCAL (no claims); timing + byte gates Air M1 macOS 27.0.1
clang 21.0.0 (easy-ssh submit, serial slot) | Air submits: 1 | n=70/cell

## 1. Harness arm (phase A: in-process gap-matrix tooling, NO claims)

- abench.c (Apple in-process dlopen mirror of bench.c) + encdump.c
  (in-process port-vs-Apple byte compare + both-way cross-decode) +
  matrix_gated.sh (interleaved per-cell driver, per-cell load gate,
  EGATED=3 abort w/ partial kept) + air_matrix.sh (untouched Air job).
- Build: `make matrix-bins` rc=0 warnings=0 (abench/encdump/bench).
- Smoke n=70 (forced schema run, load1 52-60, BENCH_FORCE=1):
  24/24 cells both sides, 168/168 rows/side/run, 10/10 rc=0;
  bytes IDENT=9 DIV=3 X-OK=12 XB=0 x10 identical; verdict shape
  23/1 (schema proof only, never measurements).
- Byte table == P29 Air table exactly (9 IDENT / 3 DIV, X-OK 12/12).

## 2. Gate arm (phase B: honest-chart Air run, GO 23/1, bytes 9/3)

- Gates (job-air-matrix.log + GATE.log, parent re-verified): SLOT-OK;
  TREE-PIN-OK (enc 2771cff6 / dec 84c00b6b = P29 ship); CORPUS-PIN-OK
  3/3; BUILD-MATRIX-OK rc=0 warn=0; BUILD-ORACLE-OK;
  ORACLE-GATE-24/24-PASS (sha 1e627ce5...; local oracle-now.bin ==
  oracle-air.pinned md5 cc1e7e4b PASS); quiet-wait pass (load1 1.01-
  1.35); 10/10 runs 168/168 rows both sides; pin uniform
  taskpolicy-t0l0; void=0; EGATED=0; matrix rc=0.
- Bytes x10 identical: IDENT=9 DIV=3 X-OK=12 XB=0. DIVs (P29-known,
  X-OK): mixed L1 34181/34181 DIV@1151, L5 32799/32796,
  L9 32708/32707.
- Recompute (parent first-hand): re-ran recompute.py on filed TSVs
  -> byte-IDENTICAL to filed recompute-out.txt (row-audit PASS);
  24/24 medians/bands/n/verdicts match cmp-matrix.txt EXACTLY
  (uplift sign flips: cmp quotes apple-over-port, ranking below
  quotes port-vs-apple).

## 3. Gap ranking (port vs Apple, n=70/70 in-process medians, p10-p90)

- Worst: L0-enc: mixed -91.0% (77.64 vs 862.07), text -86.1%
  (121.09 vs 874.13), both SEP Apple.
- Decode: text L9 -83.4% / L5 -83.2% / L1 -82.2%; mixed L5 -77.6% /
  L1 -76.4% / L9 -76.4% / L0 -73.8%; text L0 -73.6%. All SEP Apple.
- Real enc (text/mixed L9/L5/L1): -66% to -79% SEP Apple (text L9
  -77.1%, mixed L9 -78.7%, mixed L1 -75.3%, text L1 -71.7%,
  mixed L5 -71.0%, text L5 -66.6%).
- Zeros cells are timer-floor artifacts (quantized 31250/62500
  bands, 7x ns==0 skips -> zeros L0 dec n=63/70 OVERLAP); the 4
  port-ahead zeros verdicts are NOT claims.
- Verdicts: 23 SEPARATED, 1 OVERLAP. 0 Apple-ahead is FALSE here:
  Apple leads 19 real cells (all SEP); this run is the honest
  in-process chart (P29 README pipe-floor numbers superseded for
  Round-1; NO README delta in this land).

## 4. Filing + merge proof

- Merges: 2 real merges (--no-ff), 0 conflicts (file sets disjoint
  vs merge-base e4d30839; lane-4 side = P30 files only).
- port/ merge result: src + include + README byte-identical to base
  (diff empty; enc blob 3555d5b1 both sides, md5 ea439a15 = P30
  ship). Non-tmp delta is bench-only: port/Makefile (+matrix
  targets), port/bench/{abench,encdump,matrix_gated}.c/sh,
  port/bench/air/*, port/bench/README.md, .gitignore (+2 lines).
- Measures P29 bytes (run tree enc 2771cff6 @e4d30839; lane-4 has
  since shipped P30 chain-delete). P30 delta folds into Round-2
  baselines; no re-run needed for the land.
- Prior result 1 carried no inspected evidence; parent verified
  first-hand from branch sources (zero FAIL verdicts; sole FAIL
  string is the encdump exit-code spec, not a result).
- Deviations: main tmp/CLAIM-matrix-* + matrix PARTIALs already
  absent (nothing to remove). Cosmetic (non-gate, carried): BSD
  `paste -sd+` usage error in job log; script "want 120" stale
  (X-OK total); script ran untouched per protocol.

## NEXT (Round-2 + P31)

1. ROUND-2 BASELINES: re-run honest-chart matrix on P30-shipped
   bytes (enc ea439a15) when the Air slot frees; P30 text-L5 +1.1
   SEP folds in as the new port baseline.
2. README FOLD (owner decision): Round-1 honest numbers (Apple
   ahead 19 real cells) vs standing pipe-floor Performance section.
   Staged, not folded: this land is bench-only by design.
3. PERF HUNT (ranked by gap): L0-enc (-91%/-86%) then text-dec
   (-82~-83%) then enc L9/L5/L1 (-66%~-79%). Zeros cells excluded
   (floor artifacts, never targets).
