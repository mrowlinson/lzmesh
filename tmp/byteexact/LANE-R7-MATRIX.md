# LANE-R7-MATRIX (Round 7: fresh tip ranking + PGO re-measure; R6 re-confirmed)

- Base: lanes/lane-4 @aa28097f8 (R6 shipped). rev-parse match, drift 0.
- Branch: lanes/r7-matrix (local-only). No port/ behavior delta:
  port/src + include + tests untouched; port/ diff = air_matrix.sh
  pin lines ONLY (EXPECT_SHA aa28097f8 + enc md5; dec unchanged).
- Tree pins R6: EXPECT_SHA aa28097f8d2deb6d2028abbcb06f5b8533db7a33,
  enc md5 ac44f3204f9204fcf9914c3f013fab9b,
  dec md5 5fa2dea518009c8d8fd075109ccf2aaf (== R4/R5 dec).
- Jobs: port/bench/air/air_matrix.sh via easy-ssh gate submit
  (pid 95567), exit 0; PGO inline submit (pid 3427), exit 0.
  Box MacBookAir.lan/27.0.1 ncpu=8 clang 21.0.0.
  load1 matrix 1.06-1.44, pgoab 1.41-1.54 (flat, quiet).
  Backblaze idle at pre-submit probe (bzfilelist CPU 0:18,
  no bztransmit). Slot claimed main tmp/CLAIM-air-slot.md
  first (priority holder), held through both pulls, released
  after remote rm. Siblings (r7-memo/mix1push/mix9rev
  worktrees exist) waited; SLOT-OK + flat loads throughout.
- Wall: matrix 617s in-script (07:12:06Z->07:22:23Z, same
  617s as R5); pgo 74s in-log (07:24:47Z->07:26:01Z,
  no inter-run cooldown in run_gated --ab).

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R6 enc+dec); CORPUS-PIN-OK 3/3.
- BUILD-MATRIX-OK rc=0 warnings=0 (log shape identical to
  R5: lib+bench+encdump rebuilt, abench pushed-fresh reuse;
  abench links -ldl only, no liblzmesh). Local rebuild same
  rc=0/0; no local timing quoted. BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS; local recheck oracle-now.bin ==
  oracle-air.pinned PASS (md5 cc1e7e4b == R5).
- quiet-wait try-0 pass (load1=1.32); matrix rc=0 EGATED=0;
  240/240 cell-side gate PASS, 0 non-zero rc; 10/10 runs
  rows=168/168 both sides; pin uniform taskpolicy-t0l0;
  side order flips by run parity; void=0.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 on ALL 10 runs, DIV
  data-lines byte-identical x10 AND == R5 (mixed L1
  34181/34181 DIV@1151, L5 32799/32796, L9 32708/32707,
  same hashes).
- Recompute (tmp/matrix-r7/recompute7.py = R5 recompute5.py
  md5-identical 1c2551f3, validated first in this env:
  reproduces R5 filed ranking line-for-line): row-audit
  PASS; all 24 medians/bands/verdicts/n match
  cmp-matrix.txt EXACTLY (MATRIX EXACT-24/24); uplifts
  re-derived from full-precision TSVs EXACT-24/24
  (2dp medians alone leave 3 cells +/-0.1pp rounding).

## Gates PGO (all PASS)

- Inline submit (no new committed script; uses committed
  run_gated.sh --ab + cmp.py + Makefile pgo; exact command
  filed tmp/matrix-r7/pgo/SUBMIT-CMD.txt).
- build-port rc=0 warn 0; build-pgo rc=0 warn 2 (port_cli
  profile-data text, identical to R4); PGO-IDENT 12/12.
- pgoab rc=0, 20/20 runs rows=168, pin uniform, 0 refusals;
  load1 1.41-1.54. Verdicts 9 SEP (7 faster, 2 slower) /
  15 OV (R4: 10/14). EXACT-24/24 values+verdicts AND
  uplifts-24/24 (same checker pair, bbase/bnew shim).

## R6-ship re-confirm: CONFIRM x2 (fresh n=70 vs R5 n=70)

- text-L9-enc: R7 61.27 (60.43-61.55) vs R5 55.53
  (54.67-55.68). Bands disjoint. Median +10.3%.
  Level vs R6 A/B opt 61.36: -0.1%. Gap -75.6 -> -73.0
  (+2.6pp; R6 predicted +2.57pp). CONFIRM.
- mixed-L9-enc: R7 76.31 (73.05-77.26) vs R5 66.92
  (64.29-67.57). Bands disjoint. Median +14.0%.
  Level vs R6 A/B opt 76.64: -0.4%. Gap -77.4 -> -74.0
  (+3.4pp; R6 predicted -74.2, apple median 293.43 vs
  296.21 explains 0.2pp). CONFIRM.
- (Cross-run band-disjoint + level-within-0.5% = R5-vs-R4
  re-confirm convention; strict SEP is within-run only.)

## Delta vs R5 (folds R6 ship; full table RANKING.md)

- L9 SHIPS MOVE (both SEP, both CONFIRM above): mixed L9
  enc +3.4pp (#1 -> #2), text L9 enc +2.6pp (#2 -> #3).
  New #1 = mixed L1 enc -74.8% (untouched, +0.1pp).
- FLAT: all other non-zero cells within +/-0.7pp except
  noisy wide-band cells (text L0 enc -0.6, text L0 dec
  +1.2; both bands sprawl as in R5).
- NOISE: zeros L0 enc +2.4pp (apple band edge jitter,
  floor); zeros L9 enc +233.3 vs +228.6 (apple median
  wobble, floor). zeros L0 dec n=68/70 OV (R5: 62/70 OV,
  same floor cell, ns==0 drops).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell,
  same 19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R4: SEP count 10 -> 9 (text L5/L9 dec SEP -> OV
  on unchanged dec.c = band-edge noise; mixed L5 enc
  OV -> SEP +3.0 on changed enc.c). L0-enc slower caveat
  reproduces: -16.0/-12.5 vs R4 -16.2/-13.1 SEP.

## Reading (R7 territories)

- Top-3 now: mixed L1 enc -74.8% (#1, untouched, 0 R6
  bets), mixed L9 enc -74.0%, text L9 enc -73.0%.
  L9s fixed but still #2/#3; L1-enc is the open frontier
  (mix1 HOLD +4.7 stack targets exactly this cell).
- Real enc (text/mixed L9/L5/L1): port 61-116 vs Apple
  227-460 (-65% to -75%, SEPARATED). Decode residual:
  text -70/-72%, mixed -63/-66% (unchanged, dec.c same).
- PGO: enc gains hold (+3 to +10 SEP); L0-enc slower
  caveat stable across R4->R7 (layout, not regression).

## Evidence

- tmp/matrix-r7/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r7/pgo/ (job-pgo.log, build logs,
  pgobytes12.txt, cmp-pgo.txt, gated-pgoab/ bbase+bnew
  TSVs; n.bin/g.bin scratch excluded).
- tmp/matrix-r7/recompute7.py + recompute-out.txt +
  recompute-pgo-out.txt + RANKING.md (generated, parsed
  not transcribed; rank order = recompute native).
- Remote matrix-ev/ + pgo-ev/ + port/build-pgo/
  surgical-rm after pull. Stale r2push-ev/r3push-ev left
  (not mine). EMFILE: not hit.
- Checkers kept out-of-tree (/tmp/r7_cmp_check.py,
  /tmp/r7_uplift_exact.py, /tmp/r7_ranking.py).

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute, PGO 9/15 adjudicated EXACT, oracle-gate green)
