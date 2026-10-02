# LANE-R14-MATRIX (Round 14: fresh tip ranking + PGO re-measure; R13-CONFIRM 3/3 + HOLD 2/2 + UNMOVED 19/19)

- Base: lanes/lane-4 @2c00ece7c (R13 shipped). rev-parse match, drift 0.
- Branch: lanes/r14-matrix (worktree tmp/wt-r14-matrix). No port/ behavior delta:
  port/src + include + tests untouched; port/ diff = air_matrix.sh
  pins ONLY (EXPECT_SHA 2c00ece7c + EXPECT_ENC_MD5 992a8804, 3
  lines). No new bins (no exactcap round: R13 ships enc-only,
  CONFIRM via std-shape A/B-opt bands).
- Tree pins R14: EXPECT_SHA 2c00ece7cee0a14b8371a0792f9b439958a4e791,
  enc md5 992a88042792bd560d0aac52a537496e (R13 union),
  dec md5 db4ae6b77fd721301a7c46c4cb677a2c (== R11/R12/R13).
- Jobs: air_matrix.sh submit (pid 21886) exit 0; PGO submit (pid
  30002) exit 0. NO voids. Box MacBookAir.lan/27.0.1 ncpu=8
  clang 21.0.0. try-0 loads 1.32/1.19; matrix cmp range
  1.11-1.62, pgo end 1.32; post-rm transient 5.07 falling to
  4.29 with no foreign compute (ps top = opendirectoryd 4.3%,
  no bench/air jobs; burst already gone, box calming).
  Backblaze: scaffold resident + bzbmenu/bzserv, ZERO
  bztransmit pre + post; disclosed, flat loads, A/B
  interleaved immunizes drift anyway.
  Slot claimed main tmp/CLAIM-air-slot.md + tmp/CLAIM-r14-
  matrix.md + tmp/air-slot-r14-matrix.md FIRST (idle
  verified), held through all pulls, released after remote rm +
  commit. Both timing lanes HOLD-acked (mL9 + tl1stack) +
  dispatcher recorded holder. SLOT-OK x2, flat loads throughout.
- Wall: matrix 619s (20:27:52Z->20:38:11Z; quiet-wait sleep 60 +
  9x60s inter-run cooldowns); pgo 77s (20:41:11Z->20:42:28Z,
  no inter-run cooldown in run_gated --ab, same as R11-R13).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1;
  run_gated.sh --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP
  x4 GATE.log. 264 gate PASS matrix (240+24), 22 PGO (20+2).
  Raw-warmup dirs ABSENT after both. Local smoke (build-only,
  rc=0 warn 0, build-local.log kept) verified bins pre-submit.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R14 union enc + dec); CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0
  (build-local.log); BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS; local recheck oracle-now.bin ==
  oracle-air.pinned PASS (md5 cc1e7e4b == R5/R7/R9-R13).
- quiet-wait try-0 pass; rc=0 EGATED=0; 264/264 cell-side gate
  PASS, 0 non-zero rc; 10/10 runs rows=168/168 both sides; pin
  uniform taskpolicy-t0l0; side order 5x[port apple] +
  5x[apple port]; void=0.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV datalines
  md5 5d68b09c == R12/R13 EXACTLY (mixed L1 34181/34181 DIV@1151,
  L5 32799/32796, L9 32708/32707 -- l0res perf-only, port bytes
  untouched).
- On-box bytes-summary IDENT line missing again (BSD `paste
  -sd+` usage error, same cosmetic as R10-R13; local audit
  above authoritative).
- Recompute (tmp/matrix-r14/recompute14.py = R5/R7/R9-R13
  verbatim, md5 1c2551f3; checker pair worktree-tmp copies
  r14_cmp_check.py + r14_uplift_exact.py, repo-tmp per scratch
  rule): row-audit 20/20x168 PASS; MATRIX EXACT-24/24 +
  MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.19); build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (profile-data text byte-identical to R13, same
  as R4/R7/R9-R13); PGO-IDENT 12/12; pgoab rc=0, 20/20
  runs rows=168 (+2 warmup discarded), pin uniform, 0 refusals;
  load1 flat. Verdicts 6 SEP (6 faster, 0 slower) /
  18 OV. EXACT-24/24 values+verdicts AND uplifts-24/24 (shim
  symlinks, rm'd after).
- HEADLINE: same 6 SEP cells as R13, zero flips (5th straight
  0-slower round). tL1e +12.2->+12.0 (PGO-stack closer HOLDS).
  tL5e +4.7->+4.5 / tL9e +6.1->+5.8 SEP hold. mL1e +7.3->+6.7
  / mL5e +6.3->+6.8 / mL9e +5.1->+5.1 SEP hold (l0res-code
  re-price). L0 PGO ~0 again (tL0e -0.8 / mL0e -5.0 OV;
  static diet only, 2nd round). tL9d sliver persists OV (+5.7
  -> +5.9, touch 739.64 exact; watch R15). tL5d OV holds
  (+5.2 -> +6.0). Zeros L0 dec n=65/67 (ns==0 drops both
  sides, same floor cell OV).

## R13-ship re-confirm: CONFIRM x3 + HOLD x2 + UNMOVED x19

CONFIRM = R14 tip-port median inside R13 l0res A/B-opt band
(tip == shipped bytes, expect ~0%). HOLD = R14 tip band
overlaps R13 tip band (UNMOVED rule: HOLD cells are untouched
paths; median-inside alongside). UNMOVED = band overlap
(untouched paths; ship+HOLD cells excluded).

- mixed-L0-enc: R14 401.93 (382.26-407.17) vs A/B opt 408.50
  (383.91-412.54). rel -1.6%, inside. CONFIRM.
- mixed-L1-enc: R14 174.83 (170.07-176.33) vs A/B opt 175.56
  (171.00-176.95). rel -0.4%, inside. CONFIRM.
- mixed-L5-enc: R14 130.96 (129.00-132.42) vs A/B opt 131.30
  (129.45-132.42). rel -0.3%, inside. CONFIRM.
- text-L1-enc (HOLD): R14 128.70 (127.29-129.33) vs R13 tip
  127.94 (126.24-128.61). rel +0.6%, overlap. UNCHANGED
  (median 0.09 over R13 p90 = noise; far from H5-sized jump).
- text-L5-enc (HOLD): R14 101.98 (100.88-102.46) vs R13 tip
  101.83 (100.64-102.25). rel +0.1%, inside. UNCHANGED.
- Std: 19/19 UNMOVED. Loudest rels: mixed-L9-enc +3.3%
  (inside l0res A/B-opt 101.35-105.77; OV-consistent g1 drift,
  not a ship), mixed-L5-dec +2.8% / mixed-L9-dec -3.0%
  (wide-band noise, overlap), text-L0-enc -2.2% (noisy cell).
  Rest within +/-1.0%. n=70-vs-n=35 cross-run
  agreement = SHIP real, no fluke.

## Delta vs R13 (full table RANKING.md)

- SHIP MOVES RANKING: mL0e #7->#8 (-57.5->-53.4, +4.1pp;
  projected -52.6, Apple flat 862.07). mL1e #4 (-64.0->-62.1,
  +1.9pp; proj -61.9). mL5e #3 (-64.0->-62.5, +1.5pp; proj
  -62.5 EXACT). All 3 projections confirmed within 0.8pp.
- Top-5 order UNCHANGED: mL9e -64.8 / tL9e -64.7 / mL5e -62.5
  / mL1e -62.1 / tL1e -60.4. mL9e +1.2pp (g1 drift, OV).
- FLAT: non-ship non-noise cells within +/-0.4pp (tL9e/tL1e/
  tL5e/tL9d/tL5d/tL1d/mL1d/mL0d/zL1e/zL5e/zL0d/zLx-dec).
- NOISE (same classes as R13, disclosed): text-L0-enc -4.4pp
  (apple-band drift 997 vs 933, wide bands); text-L0-dec
  -5.8pp (apple 2294 vs 2096 drift, wide bands); mixed-L9-dec
  -1.6pp (wide bands overlap); zeros-L0-enc +2.4pp (apple
  1953 vs 2016 floor drift); zeros-L9-enc -26.2pp (apple
  floor-band 947 vs 874 drift, port pinned; display-only).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell
  (zeros L0 dec n=64/70 vs R13 62/70, same floor cell),
  same 19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R13: SEP count 6 -> 6, same cells, 0 slower (5th
  straight round). tL9d sliver persists OV; L0 PGO ~0 again.

## Reading (R14 territories)

- Top-5 MiB/s (MB/s, gap): mixed L9 enc (104.43/109.50,
  -64.8) / text L9 enc (80.10/83.99, -64.7) / mixed L5 enc
  (130.96/137.32, -62.5) / mixed L1 enc (174.83/183.32,
  -62.1) / text L1 enc (128.70/134.95, -60.4).
  Decode frontier = mixed L1 (-55.3, #7) then mixed L0 enc
  (-53.4, #8). Enc still owns the deficit list (4th round).
- Real enc (text/mixed L9/L5/L1): port 80-175 vs Apple
  227-461 (-60% to -65%, SEPARATED). L0s banked: mixed
  402 vs 862 (-53.4%), text 473 vs 997 (-52.6%, noisy).
  Decode residual std: text -45/-53%, mixed -47/-55%.
- PGO: enc gains hold on l0res code except L0 (tL1e +12.0 /
  tL5e +4.5 / tL9e +5.8 / mL1e +6.7 / mL5e +6.8 / mL9e +5.1
  SEP). PGO-stack (+12.0 tL1e) still the closer for tL1
  residual. New data: mL0e PGO -5.0 OV (l0res code has no
  PGO headroom left at all).

## Evidence

- tmp/matrix-r14/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r14/pgo/ (SUBMIT-CMD.txt, job-pgo.log,
  build logs, pgobytes14.txt, cmp-pgo.txt, gated-pgoab/
  bbase+bnew TSVs; n.bin/g.bin scratch excluded) +
  tmp/matrix-r14/build-local.log (local rebuild rc=0 warn 0).
- tmp/matrix-r14/recompute14.py (= R5/R7/R9-R13
  1c2551f3) + recompute-out.txt + recompute-pgo-out.txt +
  RANKING.md (generated by worktree-tmp r14_ranking.py, parsed
  not transcribed; rank order = recompute native; R13 refs
  parsed from HEAD tmp/matrix-r13/RANKING.md; A/B opt parsed
  from tmp/r13l0res/air35/cmp-local.txt; PGO uplift strings
  from filed cmp-pgo.txt).
- Remote matrix-ev/ + pgo-ev/ + port/build-pgo/ surgical-rm
  after pull (pull-complete: local 767+46 files = remote
  768+48 minus oracle_probe minus n.bin/g.bin; nested
  pull dirs flattened to tmp/, root cleaned, no re-upload
  echo -- tmp/ push-excluded). Stale r2push-ev/r3push-ev left
  (not mine). No ENOSPC/EMFILE events.
- Checkers as worktree-tmp copies (tmp/r14scratch/, committed
  scratch, repo-tmp per scratch rule) + r14_ranking.py (ship-
  set adapted: 3 l0res cells + HOLD-check section) + ranking
  self-test log (self-test vs R13 data: table-1 rows
  24/24 + PGO block byte-identical pre-run).
- Q/A: none filed (0 cells blocked; answers/ re-checked before
  finalizing, nothing pending for matrix).
- Bus: read BUS-UP order (m1790972917-9820-b96a, acted:
  announced immediately), dispatch ack (m1790973142-63386-5a96,
  holder recorded), mL9 HOLD-ack (m1790973023-34366-cf4a),
  tl1stack HOLD-ack (m1790973527-70018-8557); own announce
  echo consumed (m1790972970-16280-ce87, no action). Read
  STATUS-r14-dispatch (BUS-UP 16:28, daemons live),
  STATUS-r14-mL9 (discovery, PMU later), STATUS-r14-memo
  (local looper, no Air need), STATUS-r14-tl1stack (H5
  rebased b410d863 + stack coded, Air35 after my window).
  Wrote drops DROP-r14-matrix-1-matrix.md +
  DROP-r14-matrix-2-pgo.md (main tmp/hints/drops/) + 3 bus
  msgs (claim announce dispatcher + Air-HOLD tl1stack/mL9) +
  heartbeats. Inbox drained every turn (exit 2 = empty).

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute x2 arms, PGO 6/18 adjudicated EXACT, oracle-gate
## green, R13-CONFIRM 3/3 + HOLD 2/2 + UNMOVED 19/19)
