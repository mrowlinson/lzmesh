# LANE-R15-MATRIX (Round 15: fresh tip ranking + PGO re-measure; R13-STABILITY 3/3 + HOLD 3/3 + UNMOVED 18/18)

- Base: lanes/lane-4 @a131f7ce8 (R14 landed, 0 ships). rev-parse match, drift 0.
- Branch: lanes/r15-matrix (worktree tmp/wt-r15-matrix). No port/ behavior delta:
  port/src + include + tests untouched; port/ diff = air_matrix.sh
  pins ONLY (EXPECT_SHA a131f7ce8, 1 line + comment). No new bins
  (no exactcap round: tip == shipped bytes, CONFIRM via std-shape
  R13 A/B-opt bands + R14 tip bands).
- Tree pins R15: EXPECT_SHA a131f7ce8e283fd01cf23ab6bcebec763fb1d526,
  enc md5 992a88042792bd560d0aac52a537496e (R13 union, unchanged),
  dec md5 db4ae6b77fd721301a7c46c4cb677a2c (== R11/R12/R13/R14).
- Jobs: air_matrix.sh submit (pid 31871) exit 0; PGO submit (pid
  39927) exit 0. NO voids. Box MacBookAir.lan/27.0.1 ncpu=8
  clang 21.0.0. try-0 loads 1.41/1.28; matrix TSV-header load
  range 1.17-2.54, pgo end 1.32; post-rm 1.28 calm with no
  foreign compute (ps top = sshd probes + bzfilelist scaffold +
  airportd + opendirectoryd, no bench/air jobs).
  Backblaze: scaffold resident + bzfilelist, ZERO
  bztransmit pre + post; disclosed, flat loads, A/B
  interleaved immunizes drift anyway.
  Slot claimed main tmp/CLAIM-air-slot.md + tmp/CLAIM-r15-
  matrix.md + tmp/air-slot-r15-matrix.md FIRST (idle
  verified), held through all pulls, released after remote rm +
  commit. Dispatch holder-acked (m1790978341-79370-d164, tl1
  queues 2nd). SLOT-OK x2, flat loads throughout.
- Wall: matrix 619s (21:59:02Z->22:09:21Z; quiet-wait + 60s
  cool-down + 9x60s inter-run cooldowns); pgo 78s
  (22:11:17Z->22:12:35Z, no inter-run cooldown in run_gated
  --ab, same as R11-R14).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1;
  run_gated.sh --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP
  x4 GATE.log. 264 gate PASS matrix (240+24), 22 PGO (20+2).
  Raw-warmup dirs ABSENT after both. Local smoke (build-only,
  rc=0 warn 0, build-local.log kept) verified bins pre-submit.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R15 base + R13 union enc/dec);
  CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0
  (build-local.log); BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (vecs sha 1e627ce5 == R14); local
  recheck oracle-now.bin == oracle-air.pinned PASS (md5
  cc1e7e4b == R5/R7/R9-R14).
- quiet-wait try-0 pass; rc=0 EGATED=0; 264/264 cell-side gate
  PASS, 0 non-zero rc; 10/10 runs rows=168/168 both sides; pin
  uniform taskpolicy-t0l0; side order 5x[port apple] +
  5x[apple port]; void=0.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV datalines
  md5 5d68b09c == R12/R13/R14 EXACTLY (mixed L1 34181/34181
  DIV@1151, L5 32799/32796, L9 32708/32707 -- bytes untouched).
- On-box bytes-summary IDENT line missing again (BSD `paste
  -sd+` usage error, same cosmetic as R10-R14; local audit
  above authoritative).
- Recompute (tmp/matrix-r15/recompute15.py = R5/R7/R9-R14
  verbatim, md5 1c2551f3; checker pair worktree-tmp copies
  r15_cmp_check.py + r15_uplift_exact.py, repo-tmp per scratch
  rule): row-audit 20/20x168 PASS; MATRIX EXACT-24/24 +
  MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.28); build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (profile-data text byte-identical to R14, same
  as R4/R7/R9-R14); PGO-IDENT 12/12; pgoab rc=0, 20/20
  runs rows=168 (+2 warmup discarded), pin uniform, 0 refusals;
  load1 flat. Verdicts 6 SEP (6 faster, 0 slower) /
  18 OV. EXACT-24/24 values+verdicts AND uplifts-24/24 (shim
  symlinks in NVME waves/r15-matrix/pgo-shim, rm'd after).
- HEADLINE: same 6 SEP cells as R14, zero flips (6th straight
  0-slower round). tL1e +12.0->+12.0 (PGO-stack closer HOLDS).
  tL5e +4.5->+4.5 / tL9e +5.8->+5.8 SEP hold. mL1e +6.7->+6.4
  / mL5e +6.8->+6.3 / mL9e +5.1->+5.3 SEP hold. L0 PGO ~0
  again (tL0e -1.1 / mL0e -5.0 OV; static diet only, 3rd
  round). tL9d sliver persists OV (+5.9 -> +4.9, touch 739.64
  exact; watch R16). tL5d OV holds (+6.0 -> +6.5). Zeros L0
  dec n=65/65 (ns==0 drops both sides, same floor cell OV).

## R14-HOLD re-confirm: CONFIRM x3 + HOLD x3 + UNMOVED x18

CONFIRM = R15 tip-port median inside R13 l0res A/B-opt band
(tip == shipped bytes, expect ~0%). HOLD = R15 tip band
overlaps R14 tip band (UNMOVED rule: HOLD cells are untouched
paths; median-inside alongside). UNMOVED = band overlap
(untouched paths; ship+HOLD cells excluded).

- mixed-L0-enc: R15 396.83 (370.92-412.68) vs A/B opt 408.50
  (383.91-412.54). rel -2.9%, inside. CONFIRM.
- mixed-L1-enc: R15 174.34 (158.37-176.55) vs A/B opt 175.56
  (171.00-176.95). rel -0.7%, inside. CONFIRM.
- mixed-L5-enc: R15 130.48 (124.85-132.29) vs A/B opt 131.30
  (129.45-132.42). rel -0.6%, inside. CONFIRM.
- text-L1-enc (HOLD): R15 128.40 (121.55-129.20) vs R14 tip
  128.70 (127.29-129.33). rel -0.2%, overlap, median inside.
  UNCHANGED.
- text-L5-enc (HOLD): R15 101.79 (98.77-102.38) vs R14 tip
  101.98 (100.88-102.46). rel -0.2%, inside. UNCHANGED.
- mixed-L9-enc (HOLD): R15 104.21 (98.06-105.40) vs R14 tip
  104.43 (99.68-105.32). rel -0.2%, inside. UNCHANGED.
  (mL5e rides in CONFIRM: mL9-best cell is also an R13-ship
  cell.)
- Std: 18/18 UNMOVED. Loudest rels: mixed-L9-dec +3.1% /
  mixed-L1-dec -2.6% (wide-band noise, overlap), mixed-L5-dec
  -1.7% / text-L1-dec -1.2% / text-L9-dec -1.2%. Rest within
  +/-0.5%. n=70-vs-n=70 cross-run agreement = tip stable, no
  drift.

## Delta vs R14 (full table RANKING.md)

- Top-5 same cells, #1/#2 swap on 0.1pp noise: tL9e -64.7->-64.8
  (#2->#1) / mL9e -64.8->-64.7 (#1->#2). Rest: mL5e -62.5->-62.6
  / mL1e -62.1->-62.1 / tL1e -60.4->-60.5.
- FLAT: non-noise cells within +/-0.6pp of R14.
- NOISE (same classes as R14, disclosed): zeros-L9-enc +9.5pp
  (apple floor-band 919 vs 947 drift, port pinned; display-only);
  text-L0-dec -2.2pp (apple 2381 vs 2294 drift, wide bands);
  text-L0-enc -1.7pp (apple 1037 vs 997 drift, wide bands);
  mixed-L9-dec +1.6pp / mixed-L1-dec -1.1pp (wide bands overlap).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell
  (zeros L0 dec n=68/70 vs R14 64/70, same floor cell),
  same 19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R14: SEP count 6 -> 6, same cells, 0 slower (6th
  straight round). tL9d sliver persists OV; L0 PGO ~0 3rd round.

## Reading (R15 territories)

- Top-5 MiB/s (MB/s, gap): text L9 enc (79.82/83.70,
  -64.8) / mixed L9 enc (104.21/109.27, -64.7) / mixed L5 enc
  (130.48/136.82, -62.6) / mixed L1 enc (174.34/182.81,
  -62.1) / text L1 enc (128.40/134.64, -60.5).
  Decode frontier = mixed L1 (-56.4, #7). Enc still owns the
  deficit list (5th round).
- Real enc (text/mixed L9/L5/L1): port 80-174 vs Apple
  226-460 (-60% to -65%, SEPARATED). L0s banked: mixed
  397 vs 862 (-54.0%), text 474 vs 1037 (-54.3%, noisy).
  Decode residual std: text -47/-53%, mixed -46/-56%.
- PGO: enc gains hold except L0 (tL1e +12.0 / tL5e +4.5 /
  tL9e +5.8 / mL1e +6.4 / mL5e +6.3 / mL9e +5.3 SEP).
  PGO-stack (+12.0 tL1e) still the closer. mL0e PGO -5.0 OV
  2nd round (no L0 PGO headroom at all, confirmed).

## Evidence

- tmp/matrix-r15/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r15/pgo/ (SUBMIT-CMD.txt, job-pgo.log,
  build logs, pgobytes15.txt, cmp-pgo.txt, gated-pgoab/
  bbase+bnew TSVs; n.bin/g.bin scratch excluded) +
  tmp/matrix-r15/build-local.log (local rebuild rc=0 warn 0).
- tmp/matrix-r15/recompute15.py (= R5/R7/R9-R14
  1c2551f3) + recompute-out.txt + recompute-pgo-out.txt +
  RANKING.md (generated by worktree-tmp r15_ranking.py, parsed
  not transcribed; rank order = recompute native; R14 refs
  parsed from HEAD tmp/matrix-r14/RANKING.md; A/B opt parsed
  from tmp/r13l0res/air35/cmp-local.txt; PGO uplift strings
  from filed cmp-pgo.txt).
- Remote matrix-ev/ + pgo-ev/ + port/build-pgo/ surgical-rm
  after pull (pull-complete: local 767+47 files = remote
  768+48 minus oracle_probe minus n.bin/g.bin plus local
  SUBMIT-CMD.txt; file-list diff clean; nested
  pull dirs flattened to tmp/, root cleaned, no re-upload
  echo -- tmp/ push-excluded). Stale r2push-ev/r3push-ev left
  (not mine). No ENOSPC/EMFILE events.
- Checkers as worktree-tmp copies (tmp/r15scratch/, committed
  scratch, repo-tmp per scratch rule) + r15_ranking.py
  (section-set adapted: R13-stability + HOLD tL1e/tL5e/mL9e) +
  ranking self-test log (self-test vs R14 data: table-1 24/24
  + PGO block 24/24 + footer byte-identical pre-run).
- lzpack paths checked out (lanes/r15-lzpack 15dee2bc6) per
  wave instruction, then removed unused: matrix runs no
  xctrace (easy-ssh timing only), nothing packed. Branch keeps
  pins-only + evidence shape.
- Q/A: none filed (0 cells blocked; answers/ re-checked before
  finalizing, nothing pending for matrix).
- Bus: read BUS-UP (m1790978259-63929-1a87, acted: announced
  immediately), dispatch announce-ack (m1790978314-67447-3ccf,
  matrix-claims-next, tl1 2nd), dispatch holder-recorded
  (m1790978341-79370-d164, window logged). Read
  STATUS-r15-{mL9,memo,tl1} (sibs local-prep, tl1 QUESTION
  filed, no Air contention). Wrote drops
  DROP-r15-matrix-1-matrix.md + DROP-r15-matrix-2-pgo.md (main
  tmp/hints/drops/) + 4 bus msgs (announce + Air-HOLD to
  dispatch/tl1/mL9) + RELEASE msgs at close + heartbeats. Inbox
  drained every turn (exit 2 = empty).

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute x2 arms, PGO 6/18 adjudicated EXACT, oracle-gate
## green, R13-STABILITY 3/3 + HOLD 3/3 + UNMOVED 18/18)
