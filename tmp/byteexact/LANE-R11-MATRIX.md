# LANE-R11-MATRIX (Round 11: fresh tip ranking + PGO re-measure; R10 6/6 CONFIRM)

- Base: lanes/lane-4 @4962f2277 (R10 shipped). rev-parse match, drift 0.
- Branch: lanes/r11-matrix (local-only). No port/ behavior delta:
  port/src + include + tests untouched; port/ diff = harness ONLY
  (air_matrix.sh 3 pin lines: EXPECT_SHA 4962f2277 + enc md5
  re-pinned same + dec md5 bb5f2b9a; warmup protocol inherited
  verbatim from R10 land).
- Tree pins R10: EXPECT_SHA 4962f2277e025c9fa9e3b434a0b5fcba15368589,
  enc md5 41ec58b7aa0621fea606dc6f5c258831 (== R9/R10 enc),
  dec md5 bb5f2b9a107241fd2b8ca444a8b25286 (R10 fast-loop v2).
- Jobs: port/bench/air/air_matrix.sh via easy-ssh gate submit
  (pid 30527), exit 0; PGO submit (pid 38588), exit 0, NO voids.
  Box MacBookAir.lan/27.0.1 ncpu=8 clang 21.0.0.
  load1 matrix 1.06-1.36 (try-0 1.08, end 1.14), pgo 1.58
  flat all 22 gates (try-0 1.36); box idle between jobs
  (post-rm 1.17). Backblaze: app scaffold resident
  (Backblaze11/bzbmenu/bzserv) but ZERO bztransmit/bzfilelist
  workers pre + post; disclosed, flat loads, A/B interleaved
  immunizes drift anyway.
  Slot claimed main tmp/CLAIM-r11-matrix.md +
  tmp/air-slot-r11-matrix.md FIRST (priority holder), held
  through all pulls, released after remote rm. No sibling
  timing claims live; SLOT-OK + flat loads throughout.
- Wall: matrix 619s (12:14:58Z->12:25:17Z; 9x60s cooldowns);
  pgo 77s in-log (12:28:30Z->12:29:47Z, no inter-run cooldown
  in run_gated --ab; bench proper ~3s, same as matrix sides).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1;
  run_gated.sh --ab discarded base+new pair before run 1.
- Proof in this run: WARMUP x2 MATRIX.log + x24 GATE.log, 264
  gate PASS (240+24 warmup), raw-warmup ABSENT after; PGO WARMUP
  x4 GATE.log, 22 gates (20+2 warmup), warmup dirs ABSENT after.
  Local smokes (schema-only, no timing quoted) verified harness
  path before submit. Bands tight, no cold floors.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R10 enc+dec); CORPUS-PIN-OK 3/3.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0
  (build-local.log); no local timing quoted. BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (vecs sha 1e627ce5 == R9/R10); local
  recheck oracle-now.bin == oracle-air.pinned PASS
  (md5 cc1e7e4b == R5/R7/R9/R10).
- quiet-wait try-0 pass (load1=1.08); matrix rc=0 EGATED=0;
  264/264 cell-side gate PASS, 0 non-zero rc; 10/10 runs
  rows=168/168 both sides; pin uniform taskpolicy-t0l0;
  side order 5x[port apple] + 5x[apple port]; void=0.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 on ALL 10 runs, 90 IDENT +
  30 DIV rows; DIV data-lines byte-identical x10 (md5 93e58ca0)
  AND == R10 run data EXACTLY (same md5; mixed L1 34181/34181
  DIV@1151, L5 32799/32796, L9 32708/32707, same hashes --
  R10 textdec timing-only confirmed, enc bytes untouched).
- On-box bytes-summary line missing (BSD `paste -sd+` usage
  error; IDENT-rows-total never emitted; script's stale
  "want 120" arithmetic vs 90 actual IDENT rows). Cosmetic,
  identical in R10 log; local audit above authoritative.
- Recompute (tmp/matrix-r11/recompute11.py = R5/R7/R9/R10
  verbatim, md5 1c2551f3; checker pair /tmp/r7_cmp_check.py +
  /tmp/r7_uplift_exact.py): row-audit PASS; all 24 medians/
  bands/verdicts/n match cmp-matrix.txt EXACTLY (MATRIX
  EXACT-24/24); uplifts re-derived from full-precision TSVs
  EXACT-24/24.

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.36); build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (port_cli profile-data text, byte-identical to
  R4/R7/R9/R10); PGO-IDENT 12/12; pgoab rc=0, 20/20 runs
  rows=168 (+2 warmup discarded), pin uniform, 0 refusals;
  load1 1.58 flat. Verdicts 9 SEP (9 faster, 0 slower) / 15 OV.
  EXACT-24/24 values+verdicts AND uplifts-24/24 (same checker
  pair, repo-tmp symlink shim, rm'd after).
- HEADLINE: text-L5/L9-dec newly PGO-SEP (+8.4/+8.3% faster;
  were +3.1/+2.7 OV) -- fast-loop v2 code is PGO-responsive.
  text-L1-dec SEP->OV (+7.8%, suspect-opt:run1 single-run
  excursion; median still +7.8%). Net SEP 8->9, 0 slower.
- L0-enc layout caveat CLOSED (R10 asked one more round):
  text L0 enc +2.7 SEP faster (was -16.0 slower pre-R9),
  mixed L0 enc +1.7 OV (was -12.9 slower). Two straight
  rounds with 0 SEP-slower; caveat dead, no further watch.

## R10-ship re-confirm: CONFIRM x6 (fresh n=70 vs R10 n=70)

Both conventions: rel% = (R11port-R10port)/R10port x100;
gap-pp = R11gap-R10gap. CONFIRM = R11 port band disjoint-above
R10 + R11 median inside R10-union A/B opt band (A/B opt parsed
from lanes/r10-textdec cmp-local.txt, n=35). (Subsumes
R10-textdec n=70 re-confirm; warmup in harness both rounds.)

- text-L1-dec: R11 716.33 (698.32-728.86) vs R10 417.01
  (404.47-420.24). disj. rel +71.8% (A/B +71.9).
  gap -70.5->-49.0 (+21.5pp). vs A/B opt 716.33
  (673.15-726.74): median +0.0% EXACT, inside. CONFIRM.
- text-L5-dec: R11 704.23 (686.81-712.45) vs R10 428.08
  (422.30-430.29). disj. rel +64.5% (A/B +63.8).
  gap -71.7->-53.2 (+18.5pp). vs A/B opt 702.25
  (688.71-712.25): median +0.3%, inside. CONFIRM.
- text-L9-dec: R11 702.25 (690.42-714.49) vs R10 430.29
  (424.38-434.03). disj. rel +63.2% (A/B +63.6).
  gap -72.1->-54.5 (+17.6pp). vs A/B opt 706.21
  (690.61-715.51): median -0.6%, inside. CONFIRM.
- mixed-L1-dec: R11 1041.67 (983.48-1127.15) vs R10 816.99
  (771.60-862.07). disj. rel +27.5% (A/B +28.6).
  gap -66.7->-57.5 (+9.2pp). vs A/B opt 1050.42
  (987.38-1116.07): median -0.8%, inside. CONFIRM.
- mixed-L5-dec: R11 1344.09 (1157.41-1455.20) vs R10 936.34
  (822.37-961.54). disj. rel +43.5% (A/B +41.9).
  gap -64.8->-49.5 (+15.3pp). vs A/B opt 1344.09
  (1190.48-1446.81): median +0.0% EXACT, inside. CONFIRM.
- mixed-L9-dec: R11 1237.62 (1058.43-1288.66) vs R10 871.09
  (786.16-912.41). disj. rel +42.1% (A/B +41.0).
  gap -63.8->-48.5 (+15.3pp). vs A/B opt 1250.00
  (1096.49-1302.08): median -1.0%, inside. CONFIRM.

Two medians reproduce A/B opt EXACTLY (tL1d 716.33, mL5d
1344.09); all 6 within 1.0%. n=70-vs-n=35 cross-run
agreement at this precision = SHIP is real, no fluke.

## Delta vs R10 (folds R10 ship; full table RANKING.md)

- R10 SHIPS MOVE (all 6 CONFIRM above): tL1d +21.5pp
  (#3->#13), tL5d +18.5pp (#2->#11), tL9d +17.6pp (#1->#10),
  mL5d +15.3pp (#10->#12), mL9d +15.3pp (#11->#14), mL1d
  +9.2pp (#6->#9). Decode evicted from top 8; new #1 =
  mixed L0 enc (-69.7%, held flat +0.0pp).
- FLAT: all other non-zero cells within +/-0.7pp (all enc,
  mixed L0 dec, text L0 dec, zeros L1 enc).
- NOISE: zeros L5 enc -2.9pp (port-median quantum, SAME
  2976.19 median, apple-band drift); zeros L0 enc +2.4pp
  (apple median 2016->1953 drift, port pinned 1524.39);
  text L0 dec -1.5pp (wide-band overlap both runs);
  zeros L9 enc +9.5pp (apple floor-band drift 919->893,
  port pinned; floor display-only).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell
  (zeros L0 dec n=65/70 vs R10 66/70, same floor cell,
  ns==0 drops), same 19-Apple-faster / 4-port-faster split.
  Zero flips.
- PGO vs R10: SEP count 8 -> 9, 0 slower (2nd straight
  round). SAME 7 enc SEP cells hold (text L0/L1/L5/L9 enc,
  mixed L1/L5/L9 enc); text L1 dec SEP->OV (suspect run,
  still +7.8%); text L5/L9 dec OV->SEP (+8.4/+8.3).
  Enc uplifts stable (mL1 enc +12.0 vs +12.0, tL1 enc
  +10.4 vs +10.6). Zeros L1/L5/L9 dec +0.0 OV (was -66.7
  OV; quantum flip, both OV, display-only).

## Reading (R11 territories)

- Top-8 now ALL enc: mixed L0 (-69.7) / L9 (-66.9) /
  L5 (-65.7) / L1 (-65.4), text L9 (-65.3) / L1 (-62.1) /
  L0 (-61.2) / L5 (-60.3). Decode frontier = mixed L1
  (-57.5, #9) then text L9 (-54.5, #10). Enc owns the
  deficit list for the first time since R4.
- Real enc (text/mixed L9/L5/L1): port 79-159 vs Apple
  227-460 (-60% to -67%, SEPARATED). Decode residual:
  text -49/-55%, mixed -49/-58% (fast-loop v2 banked).
- PGO: enc gains hold on R10 code (+5 to +12 SEP, 9 faster
  incl 2 dec); L0-caveat closed. Next PGO watch: text-L1-dec
  suspect-run (single-run excursion or new variance?).

## Evidence

- tmp/matrix-r11/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r11/pgo/ (SUBMIT-CMD.txt, job-pgo.log,
  build logs, pgobytes12.txt, cmp-pgo.txt, gated-pgoab/
  bbase+bnew TSVs; n.bin/g.bin scratch excluded).
- tmp/matrix-r11/recompute11.py (= R5/R7/R9/R10 1c2551f3) +
  recompute-out.txt + recompute-pgo-out.txt + RANKING.md
  (generated by worktree-tmp r11_ranking.py, parsed not
  transcribed; rank order = recompute native; R10 refs parsed
  from HEAD tmp/matrix-r10/RANKING.md; A/B opt parsed from
  lanes/r10-textdec cmp-local.txt).
- Remote matrix-ev/ + pgo-ev/ + port/build-pgo/
  surgical-rm after pull (pull-complete: remote 816 files =
  local 813 + 3 scratched). Stale r2push-ev/r3push-ev left
  (not mine). No ENOSPC/EMFILE events (box disk 19%).
- Checkers kept out-of-tree (/tmp/r7_cmp_check.py,
  /tmp/r7_uplift_exact.py) + worktree-tmp r11_ranking.py
  (uncommitted scratch, repo-tmp per ENOSPC war lesson).

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute, PGO 9/15 adjudicated EXACT, oracle-gate green)
