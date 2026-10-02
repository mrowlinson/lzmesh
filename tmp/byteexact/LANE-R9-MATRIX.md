# LANE-R9-MATRIX (Round 9: fresh tip ranking + PGO re-measure; R8 re-confirmed)

- Base: lanes/lane-4 @da1ecef95 (R8 shipped). rev-parse match, drift 0.
- Branch: lanes/r9-matrix (local-only). No port/ behavior delta:
  port/src + include + tests untouched; port/ diff = air_matrix.sh
  pin lines ONLY (EXPECT_SHA da1ecef95 + enc md5; dec unchanged).
- Tree pins R8: EXPECT_SHA da1ecef95ba39338fdf5cf55a54457de7b4b1fe8,
  enc md5 155d258aedaf69d08d927294265858f1,
  dec md5 5fa2dea518009c8d8fd075109ccf2aaf (== R4-R8 dec).
- Jobs: port/bench/air/air_matrix.sh via easy-ssh gate submit
  (pid 8097), exit 0; PGO final submit (pid 16621), exit 0.
  TWO prior PGO attempts VOID (see PGO section). Box
  MacBookAir.lan/27.0.1 ncpu=8 clang 21.0.0.
  load1 matrix 1.15-1.42, pgoab 1.91-2.15 (own-train heat,
  common-mode, interleaved-unbiased; disclosed below).
  Backblaze idle at pre-submit probe (no bzfilelist/bztransmit
  procs). Slot claimed main tmp/CLAIM-air-slot.md + lane
  tmp/CLAIM-r9-matrix.md first (priority holder), held through
  all pulls, released after remote rm. Siblings (r9-memo/mix1/
  text1 claims live) waited; SLOT-OK + flat loads throughout.
- Wall: matrix job 620s (09:37:28Z->09:47:48Z; bytes-span
  09:38:36Z->09:47:47Z = 551s incl 9x60s cooldowns); pgo final
  78s in-log (09:58:09Z->09:59:27Z, no inter-run cooldown in
  run_gated --ab; bench proper ~3s, same as matrix sides).

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R8 enc+dec); CORPUS-PIN-OK 3/3.
- BUILD-MATRIX-OK rc=0 warnings=0 (lib+bench+encdump rebuilt,
  abench pushed-fresh reuse; remote stale enc_base.o archived
  into .a but UNLINKED -- 5 proofs below). Local rebuild same
  rc=0/0; no local timing quoted. BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS; local recheck oracle-now.bin ==
  oracle-air.pinned PASS (md5 cc1e7e4b == R5/R7).
- quiet-wait try-0 pass (load1=1.17); matrix rc=0 EGATED=0;
  240/240 cell-side gate PASS, 0 non-zero rc; 10/10 runs
  rows=168/168 both sides; pin uniform taskpolicy-t0l0;
  side order flips by run parity; void=0.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 on ALL 10 runs, DIV
  data-lines byte-identical x10 AND == R7 (mixed L1
  34181/34181 DIV@1151, L5 32799/32796, L9 32708/32707,
  same hashes -- R8 union timing-only confirmed).
- Recompute (tmp/matrix-r9/recompute9.py = R5/R7 verbatim,
  md5 1c2551f3; checker pair /tmp/r7_cmp_check.py +
  /tmp/r7_uplift_exact.py validated first in this env:
  R7VAL EXACT-24/24 x2 on committed R7 evidence):
  row-audit PASS; all 24 medians/bands/verdicts/n match
  cmp-matrix.txt EXACTLY (MATRIX EXACT-24/24); uplifts
  re-derived from full-precision TSVs EXACT-24/24.

## Stale enc_base.c: forensics + matrix-unaffected (5 proofs)

- Remote-only src/lzmesh_enc_base.c (Oct-02 03:58, md5
  ac44f320 = R6 enc.c; NOT in committed tip -- git ls-tree
  shows dec/enc/port_cli only). easy-ssh push has no --delete.
  R8 noted it, left it; R9 removed it (PGO run 2, in-log
  forensics) after it broke `make port_cli` (direct-.o link,
  182 duplicate symbols -- this run's PGO run 1, VOID).
- Matrix bench clean because: (1) ar order dec,enc,enc_base
  + .a pull semantics (enc.o satisfies all bench symbols,
  enc_base.o never pulled); (2) R8 bit-identical precedent
  (base bin IDENT across the same leftover); (3) DIV data
  == R7 exactly; (4) R8 speedups present behaviorally
  (+25.8/+25.9 L9s impossible under R6 code); (5) TREE-PIN
  enc/dec R8 on the remote tree. No matrix re-run needed.

## Gates PGO (final run, all PASS; 2 priors VOID)

- Run 1 (pid 15509, 09:49:36Z) VOID: build-port rc=2
  (enc_base dup-symbols) + PGO-IDENT 0/12 (no base port_cli).
  Timing 11/13 kept OUT of tree (/tmp/r9pgo-tainted).
- Run 2 (pid 16085, 09:52:14Z) VOID: leftover removed,
  build-port rc=0, IDENT 12/12, 10/14 -- BUT `make pgo`
  no-op ("Nothing to be done", warn 0): port/build-pgo/
  from run 1 still present. Binary valid (run-1 PGO build
  used explicit clean objects) but in-run build evidence
  absent. Kept OUT of tree (/tmp/r9pgo-rerun).
- Final (pid 16621): rm -rf port/build-pgo + base objs/bins,
  enc_base ABSENT-AS-EXPECTED in-log, everything from scratch.
  build-port rc=0 warn 0 (175 lines); build-pgo rc=0 warn 2
  (17 lines, port_cli profile-data text, identical to R4/R7);
  PGO-IDENT 12/12; pgoab rc=0, 20/20 runs rows=168, pin
  uniform, 0 refusals; load1 1.91-2.15 (fresh-train heat,
  flat; common-mode ~-4% vs run 2/matrix absolutes, base+opt
  interleaved same-run so uplifts/verdicts unbiased).
  Verdicts 9 SEP (7 faster, 2 slower) / 15 OV -- SAME 9 cells
  as R7. EXACT-24/24 values+verdicts AND uplifts-24/24
  (same checker pair, bbase/bnew shim).
- 3-run cross-check: run1 11/13, run2 10/14, run3 9/15 --
  ONLY text-dec L5/L9 flip (unchanged dec.c, band edges);
  all enc SEP cells + uplifts agree x3. Filed run = R7 match.

## R8-ship re-confirm: CONFIRM x6 (fresh n=70 vs R7 n=70)

Both conventions: rel% = (R9port-R7port)/R7port x100;
gap-pp = R9gap-R7gap. CONFIRM = R9 port band disjoint-above
R7 + R9 median inside R8 A/B opt band (exact opt medians
recomputed from committed tmp/r8land/prescreen-union TSVs).

- text-L1-enc: R9 103.52 (102.48-104.31) vs R7 94.11. disj.
  rel +10.0% (A/B +9.7). gap -71.0->-68.1 (+2.9pp; R8
  predicted +2.74). level vs A/B opt 103.01: +0.5%. CONFIRM.
- text-L5-enc: R9 95.71 (94.73-96.19) vs R7 86.13. disj.
  rel +11.1% (A/B +11.1). gap -65.0->-61.1 (+3.9pp; R8
  predicted +3.88). level vs A/B opt 95.68: +0.0%. CONFIRM.
- text-L9-enc: R9 77.08 (76.17-77.35) vs R7 61.27. disj.
  rel +25.8% (A/B +25.9). gap -73.0->-66.0 (+7.0pp; R8
  predicted +6.94). level vs A/B opt 76.99: +0.1%. CONFIRM.
- mixed-L1-enc: R9 135.28 (132.14-137.67) vs R7 115.96. disj.
  rel +16.7% (A/B +15.8). gap -74.8->-70.7 (+4.1pp; R8
  predicted +4.01). level vs A/B opt 134.41: +0.6%. CONFIRM.
- mixed-L5-enc: R9 117.48 (115.52-118.37) vs R7 107.85. disj.
  rel +8.9% (A/B +8.8). gap -69.2->-66.3 (+2.9pp; R8
  predicted +2.66). level vs A/B opt 117.15: +0.3%. CONFIRM.
- mixed-L9-enc: R9 96.08 (90.63-97.21) vs R7 76.31. disj
  (90.63 > 77.26). rel +25.9% (A/B +25.2). gap -74.0->-67.6
  (+6.4pp; R8 predicted +6.51). level vs A/B opt 95.42:
  +0.7%. CONFIRM (widest band of the 6, still disjoint).
- S25 cross-run predictions all within 0.1pp (mL1 -70.8/-70.7,
  tL1 -68.2/-68.1, mL9 -67.5/-67.6, tL9 -66.0/-66.0).

## Delta vs R7 (folds R8 ship; full table RANKING.md)

- R8 SHIPS MOVE (all 6 SEP, all CONFIRM above): tL9 enc
  +7.0pp (#3 -> #10), mL9 enc +6.4pp (#2 -> #7), mL1 enc
  +4.1pp (#1 -> #3), tL5 enc +3.9pp (#12 -> #13), tL1 enc
  +2.9pp (#6, holds), mL5 enc +2.9pp (#9, holds).
  New #1/#2 = text L9/L5 dec (untouched, Apple wobble).
- FLAT: all other non-zero cells within +/-0.2pp (dec
  residuals, mixed L0 enc/dec, zeros L1/L5 enc, mixed L0 dec).
- NOISE: text L0 dec -5.0pp (wide-band overlap both runs,
  medians inside each other's bands); text L0 enc -2.2pp
  (band sprawl as in R7); zeros L0 enc -2.4pp (apple edge
  2016 vs 1953); zeros L9 enc -9.5pp (apple 919 vs 893
  wobble, floor). zeros L1/L5 dec +1000.0 vs +450.0 =
  port-median quantum flip (31250->62500, SAME band
  31250-62500) -- floor NO-CLAIM, display-only.
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell
  (zeros L0 dec n=67/70 vs R7 68/70, same floor cell,
  ns==0 drops), same 19-Apple-faster / 4-port-faster split.
  Zero flips.
- PGO vs R7: SEP count 9 -> 9, SAME 9 cells (enc SEP
  pattern stable across R7->R9 incl R8-changed enc.c).
  Uplifts bigger on R8-touched cells (mL5 enc +11.5 vs
  +3.0, tL1 enc +10.4 vs +5.6, mL9 enc +9.1 vs +5.7).
  L0-enc slower caveat reproduces: -16.0/-12.9 vs R7
  -16.0/-12.5 SEP (layout, not regression).

## Reading (R9 territories)

- Top-5 now: text L9 dec -72.1% (#1), text L5 dec -71.7%
  (#2), mixed L1 enc -70.7% (#3), text L1 dec -70.4% (#4),
  mixed L0 enc -70.1% (#5). Decode owns 3 of top 5; enc
  frontier = mixed L1 (-70.7) then text L1 (-68.1).
- Real enc (text/mixed L9/L5/L1): port 77-135 vs Apple
  227-461 (-61% to -71%, SEPARATED). Decode residual:
  text -70/-72%, mixed -63/-66% (unchanged, dec.c same).
- PGO: enc gains hold and grow on R8 code (+6 to +12 SEP);
  L0-enc slower caveat stable across R4->R9.

## Evidence

- tmp/matrix-r9/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r9/pgo/ (SUBMIT-CMD.txt, job-pgo.log,
  build logs, pgobytes12.txt, cmp-pgo.txt, gated-pgoab/
  bbase+bnew TSVs; n.bin/g.bin scratch excluded).
- tmp/matrix-r9/recompute9.py (= R5/R7 1c2551f3) +
  recompute-out.txt + recompute-pgo-out.txt + RANKING.md
  (generated by /tmp/r9_ranking.py, parsed not transcribed;
  rank order = recompute native; R7 refs parsed from
  committed tmp/matrix-r7/RANKING.md).
- Remote matrix-ev/ + pgo-ev/ + port/build-pgo/
  surgical-rm after pull. Stale r2push-ev/r3push-ev left
  (not mine). enc_base.c leftover REMOVED (stale, non-tree;
  removal in PGO run-2 log). EMFILE: not hit.
- Checkers kept out-of-tree (/tmp/r7_cmp_check.py,
  /tmp/r7_uplift_exact.py, /tmp/r9_ranking.py, /tmp/r9_recompute.py).
  Void PGO runs kept out-of-tree (/tmp/r9pgo-tainted,
  /tmp/r9pgo-rerun) as timing cross-checks.

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute, PGO 9/15 adjudicated EXACT, oracle-gate green)
