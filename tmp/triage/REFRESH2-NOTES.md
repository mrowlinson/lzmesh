# REFRESH2-NOTES.md — OPEN-FIXES refresh2 (MTF/E-B4/D-B7/M14 + fuzz-new)

Date: 2026-09-17. Folds: GAPLOG-u6i (DEC-MTF) + GAPLOG-u6j (D-B7-IMPL)
+ GAPLOG-u14 (E-B4) + GAPLOG-u12 Task1 (no code) fix-claim headers,
DIFF61.md (61/61 MTF), FUZZDEC-R2.md (FAIL, 107.5k execs), DECISIONS M14
(M1-revert), AUDIT.md baseline. No .c read. No commits.

## Source-by-source delta

- u6i (dec DEC-MTF): LANDED. rep() dedup + call-site branch + push
  re-scope; V1/V2 trigger probes PASS (byte39=C, byte41=E; old shift
  predicts E/D = misdecode gone); compile clean; no fetch-chain regress.
  Closes rank-1 live bug. Merge + R3 oracle proof pending. Minor carried:
  new-dist-dup-slot unpinned.
- u6j (dec D-B7): LANDED. scratch_ok + comp_block pre-replay gate;
  T-pair (65520A/65552R, base 2608) + R-pair (base 2640) math exact;
  small-count no-regress; multiblock uncapped; compile clean. G15 out.
  Merge confirm pending.
- u14 (enc E-B4): LANDED. l5_skip signed retype; divergent probe (4,-2,10)
  flips 0->1 per S5.8/Q33; 4/4 probe; compile clean; run-path frozen
  (zero callers). G9 out. E-B4 drops from model-gate list.
- u12 (enc E-B2-general): Task1 ONLY (v2 rules + byte-freeze posture, no
  code). No claim; E-B2-general stays OPEN, becomes rank-1.
- DIFF61: 61/61 valid DIFFs MTF-explained, 0 non-MTF by shape,
  PROBABLE-strong. Census: all same-length wrong-bytes, oracle==raw,
  e05 31 / e09 30, raw>=1024, sparse/alpha/textlike only. Prediction:
  61/61->equal post-MTF-merge; mut-620 drop-not-zero; expansion-5 +
  reverse-16 PERSIST (own classes); asym ~unchanged. Falsifier noted.
- FUZZDEC-R2: FAIL. DUT 05:41 (u6b+u6h, pre-MTF). Valid asym 52.6%->5.8%
  (e00-valid ZERO), mut asym 10.7%->1.37%; NEW: 61 valid DIFF (MTF) +
  620 mut DIFF + 5 unbounded expansions (49B->1.5GB rc=0) + 16 reverse
  leniency. 0 crash/timeout/nondet. 6 repros R2R1-R2R6. Lane action:
  P0 corruption+bound, P1 asym+reverse.
- M14 (round-4 M1-revert): MERGED. Dual-accept gone (lanes byte-ident);
  header full-only; CLI full-int + INT_MAX guard (mirrors oracle_probe);
  unit 127/0/4; smoke PASS 1232/0. C1 fully closed. Side effect: make
  clean wiped results/r3probe (re-probe as needed).
- AUDIT: baseline unchanged; E-B4/D-B7/E-B8/MTF items now landed vs
  audit rev; E-B1/O3 resolved by M14.

## Counts

- Closed this refresh2: 4 (DEC-MTF, E-B4, D-B7-IMPL, M1-REVERT).
- New this refresh2: 2 (EXP-CAP P0, REV-LENIENT P1) + DIFF61 tracker.
- Open: 14 (was 16): E-B2-general + 2 parity trackers, L0-62881,
  EXP-CAP, REV-LENIENT, PORT-DEC/DIFF61-R3, models (R-002/R-100/Q26/
  U9-beyond/R2-2cell), D-B6-impl, D-B10/PERF, E-B6-gate, E-B5-check,
  E-B11, DOCS.
- All 3 F-ADJUD ruled actions now landed (2 lane-pending-merge, 1 merged).

## Ranking rationale (battery impact)

Live-misdecode gone (MTF landed) -> emission coverage (E-B2-general)
takes top: biggest ident gap (90/288 + 4 cells). Safety next (EXP-CAP:
DoS-grade 1.5GB, blocks fuzz promotion). Then boundary over-emit
(L0-62881, fail-closed, narrow). Then proof-of-landing (R3 bundle:
PORT-DEC + DIFF61 + FUZZDEC-R3 decide 3 predictions). Then leniency/
remainder (REV + asym). Then models (E-B4 dropped; R-011/dup-slot added
as DIFF61 watches). Then perf/docs.

## Reruns owed (verify lanes, not triage)

1. Merge u6i+u6j (+u14 helper) into port tree; re-green unit/smoke.
2. R3 COMP-verify on merged binary (DIFF61 61/61 + R2 2-cell claims).
3. FUZZDEC-R3 full sweep (same pools + decfuzz_r2.py, stable seeds).
4. PERFMUST (b) + A2 quiet-rig rerun post-merge (105/288 stale).
5. Linux LSan/ASan on u6h malloc paths (macOS lacks LSan).
6. 64K-run unit case (M12 boundary; max vector still 4096).
7. Q26 collision cell + F §2 MTF confirmatory vector vs Apple.
8. EXP-CAP repro R2R6 (49B->1.5GB) as regression cell post-fix.

## Staleness traps avoided

- R2 DUT (05:41) = pre-MTF, pre-M14: its 61 DIFFs do NOT contradict u6i.
- PERFMUST (b) 105/288 still STALE (pre-M13, pre-M14, pre-MTF).
- M14 unit 127/0/4 (not 116): +11 invalid-level asserts, same baseline.
- results/r3probe absent post-M14 = make-clean wipe, not lost evidence
  (M10/M11/M13 probe bytes recorded in DECISIONS + gaplogs).
- u12 "E-B2 work" = Task1 reads only; no code, no claim, no close.
- u14 "E-B4 closed" = enc helper + caller both signed; short-rule
  byte-ident cells still owed once general COMP emits (no gate).
