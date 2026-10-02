# LANE-R10-MATRIX (Round 10: fresh tip ranking + PGO re-measure; R9 re-confirmed)

- Base: lanes/lane-4 @0eb167199 (R9 shipped). rev-parse match, drift 0.
- Branch: lanes/r10-matrix (local-only). No port/ behavior delta:
  port/src + include + tests untouched; port/ diff = harness ONLY
  (matrix_gated.sh +34 warmup, run_gated.sh +16 warmup, air_matrix.sh
  pin lines: EXPECT_SHA 0eb167199 + enc md5; dec unchanged).
- Tree pins R9: EXPECT_SHA 0eb167199df9a68567d342c693a0051f62ef46c6,
  enc md5 41ec58b7aa0621fea606dc6f5c258831,
  dec md5 5fa2dea518009c8d8fd075109ccf2aaf (== R4-R9 dec).
- Jobs: port/bench/air/air_matrix.sh via easy-ssh gate submit
  (pid 21402), exit 0; PGO submit (pid 29507), exit 0, NO voids.
  Box MacBookAir.lan/27.0.1 ncpu=8 clang 21.0.0.
  load1 matrix 1.08-1.41 flat, pgo 1.34 flat (no train heat;
  box idle between jobs). Backblaze: bzfilelist RESIDENT but
  idle (0.3s CPU/20s probe, no bztransmit procs; disclosed,
  common-mode across interleaved sides).
  Slot claimed main tmp/CLAIM-r10-matrix.md + tmp/air-slot-r10-matrix.md
  first (priority holder), held through all pulls, released after
  remote rm. Siblings (r10-l1cont/memo/textdec claims live) waited;
  SLOT-OK + flat loads throughout.
- Wall: matrix job 618s (11:34:10Z->11:44:28Z; 9x60s cooldowns);
  pgo 78s in-log (11:47:30Z->11:48:48Z, no inter-run cooldown in
  run_gated --ab; bench proper ~3s, same as matrix sides).

## WARMUP (R10+ gate protocol; pre-registered in lane brief)

- matrix_gated.sh: one full discarded pass before run 1 (every
  file x level x both sides through run_gated.sh), scratch
  raw-warmup/ rm'd after. MATRIX_WARMUP=0 disables (never quoted).
- run_gated.sh --ab: one discarded base+new pair before run 1
  (warmup-bbase/bnew rm'd after). BENCH_WARMUP=0 disables.
  Single mode: no warmup here (matrix runs its own full pass).
- Precedent: R4/R5-run2 + R9 union tL1 +17.8 OV suspect-opt run1
  (base band floor 43.47 cold) = 3 early-outlier occurrences.
- Proof in this run: WARMUP x2 MATRIX.log + x24 GATE.log, 264
  gate PASS (240+24 warmup), raw-warmup ABSENT after; PGO WARMUP
  x4 GATE.log, 22 gates (20+2 warmup), warmup dirs ABSENT after.
  tL1 band now tight (120.25-123.33, no cold floor). Local smokes
  (RUNS=1 REPS=1 schema-only, no timing quoted) verified both
  paths + both opt-outs before submit.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R9 enc+dec); CORPUS-PIN-OK 3/3.
- BUILD-MATRIX-OK rc=0 warnings=0 (lib+bench+encdump rebuilt,
  abench pushed-fresh reuse, same as R9; remote enc_base.c
  leftover ABSENT, R9-removed). Local rebuild same rc=0/0; no
  local timing quoted. BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (vecs sha 1e627ce5 == R9); local
  recheck oracle-now.bin == oracle-air.pinned PASS
  (md5 cc1e7e4b == R5/R7/R9).
- quiet-wait try-0 pass (load1=1.20); matrix rc=0 EGATED=0;
  264/264 cell-side gate PASS, 0 non-zero rc; 10/10 runs
  rows=168/168 both sides; pin uniform taskpolicy-t0l0;
  side order flips by run parity; void=0.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 on ALL 10 runs, DIV
  data-lines byte-identical x10 (md5 8449e50e) AND == R9
  (mixed L1 34181/34181 DIV@1151, L5 32799/32796, L9
  32708/32707, same hashes -- R9 union timing-only confirmed).
- Recompute (tmp/matrix-r10/recompute10.py = R5/R7/R9 verbatim,
  md5 1c2551f3; checker pair /tmp/r7_cmp_check.py +
  /tmp/r7_uplift_exact.py): row-audit PASS; all 24 medians/
  bands/verdicts/n match cmp-matrix.txt EXACTLY (MATRIX
  EXACT-24/24); uplifts re-derived from full-precision TSVs
  EXACT-24/24.

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.23); build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (port_cli profile-data text, identical to
  R4/R7/R9); PGO-IDENT 12/12; pgoab rc=0, 20/20 runs rows=168
  (+2 warmup discarded), pin uniform, 0 refusals; load1 1.34
  flat. Verdicts 8 SEP (8 faster, 0 slower) / 16 OV.
  EXACT-24/24 values+verdicts AND uplifts-24/24 (same checker
  pair, bbase/bnew shim).
- HEADLINE: L0-enc slower caveat GONE (R4->R9 stable, now dead).
  text L0 enc +3.0 SEP FASTER (was -16.0 SEP slower); mixed L0
  enc +3.6 OV (was -12.9 SEP slower). Cause: R9 E-stack changed
  emit codegen (u35_put/acc_put slow-split + hot-site
  force-inline) so PGO profile/layout differs. All 8 SEP now
  opt-faster; 0 SEP-slower anywhere. L1-enc PGO uplifts hold
  (text +10.6 vs +10.4, mixed +12.0 vs +11.0).

## R9-ship re-confirm: CONFIRM x2 (fresh n=70 vs R9 n=70)

Both conventions: rel% = (R10port-R9port)/R9port x100;
gap-pp = R10gap-R9gap. CONFIRM = R10 port band disjoint-above
R9 + R10 median inside R9-union A/B opt band. (Subsumes R9-ship
n=70 re-confirm; union cmp = tmp/r9land/prescreen-union/cmp-local.txt.)

- text-L1-enc: R10 122.61 (120.25-123.33) vs R9 103.52
  (102.48-104.31). disj. rel +18.4% (A/B +17.8).
  gap -68.1->-62.3 (+5.8pp; S26 predicted -62.7, within 0.4pp
  incl apple 324.68->325.31 drift). level vs A/B opt 121.24
  (99.10-123.19): median +1.1%, inside. Warmup effect: old
  suspect-opt run1 floor (43.47) gone; band tight. CONFIRM.
- mixed-L1-enc: R10 158.33 (153.90-160.69) vs R9 135.28
  (132.14-137.67). disj. rel +17.0% (A/B +17.4).
  gap -70.7->-65.5 (+5.2pp; S26 predicted -65.6, within 0.1pp).
  level vs A/B opt 158.83 (153.41-160.79): median -0.3%,
  inside. CONFIRM.

## Delta vs R9 (folds R9 ship; full table RANKING.md)

- R9 SHIPS MOVE (both CONFIRM above): tL1 enc +5.8pp (#6->#12),
  mL1 enc +5.2pp (#3->#8). New #1/#2 = text L9/L5 dec (held,
  untouched, medians EXACT 430.29/428.08 both runs).
- FLAT: all other non-zero cells within +/-0.9pp (dec
  residuals, mixed L0/L5/L9 enc, text L5/L9 enc, mixed L0 dec).
- NOISE: text L0 dec +1.7pp (wide-band overlap both runs);
  zeros L5 enc +2.9pp (port-median quantum flip 2976->3125);
  zeros L1/L5 dec +450.0 vs +1000.0 = port-median quantum flip
  back (62500->31250, SAME band 31250-62500) -- floor NO-CLAIM,
  display-only (mirror of R9 note).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell
  (zeros L0 dec n=66/70 vs R9 67/70, same floor cell, ns==0
  drops), same 19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R9: SEP count 9 -> 8, 0 slower (was 2 slower); SAME 6
  enc/mid SEP cells hold: all 7 R9 faster-SEP cells still SEP
  (text L1/L5/L9 enc, text L1 dec, mixed L1/L5/L9 enc) + text
  L0 enc flipped slower->faster; mixed L0 enc SEP->OV.
  Uplifts on R9-touched cells stable or up
  (mL1 enc +12.0 vs +11.0, tL1 enc +10.6 vs +10.4).

## Reading (R10 territories)

- Top-5 now: text L9 dec -72.1% (#1), text L5 dec -71.7% (#2),
  text L1 dec -70.5% (#3), mixed L0 enc -69.7% (#4), mixed L9
  enc -67.1% (#5). Decode owns 3 of top 5; enc frontier =
  mixed L0 (-69.7) then mixed L9 (-67.1). L1 encs left top-10.
- Real enc (text/mixed L9/L5/L1): port 78-159 vs Apple
  226-460 (-60% to -67%, SEPARATED). Decode residual:
  text -70/-72%, mixed -63/-67% (unchanged, dec.c same).
- PGO: enc gains hold on R9 code (+5 to +12 SEP, 8 faster);
  L0-enc layout caveat eliminated by E-stack (verify once
  more next round before closing).

## Evidence

- tmp/matrix-r10/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r10/pgo/ (SUBMIT-CMD.txt, job-pgo.log,
  build logs, pgobytes12.txt, cmp-pgo.txt, gated-pgoab/
  bbase+bnew TSVs; n.bin/g.bin scratch excluded).
- tmp/matrix-r10/recompute10.py (= R5/R7/R9 1c2551f3) +
  recompute-out.txt + recompute-pgo-out.txt + RANKING.md
  (generated by /tmp/r10_ranking.py, parsed not transcribed;
  rank order = recompute native; R9 refs parsed from
  committed tmp/matrix-r9/RANKING.md).
- Remote matrix-ev/ + pgo-ev/ + port/build-pgo/
  surgical-rm after pull. Stale r2push-ev/r3push-ev left
  (not mine). EMFILE/ENOSPC: one transient easy-ssh pull
  failure at 100% disk (stale sibling /private/tmp/r9t 5.2G
  PMU traces, untouched); retry succeeded, nothing lost.
- Checkers kept out-of-tree (/tmp/r7_cmp_check.py,
  /tmp/r7_uplift_exact.py, /tmp/r10_ranking.py, /tmp/r10recompute.py).

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute, PGO 8/16 adjudicated EXACT, oracle-gate green)
