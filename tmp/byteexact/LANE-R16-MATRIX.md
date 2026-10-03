# LANE-R16-MATRIX (Round 16: fresh tip ranking + PGO re-measure; R15-SHIP 3/3 + HOLD 1/1 + UNMOVED 20/20)

- Base: lanes/lane-4 @2a4cf0966 (R15 landed, 1 ship tl1 c5ed7082). rev-parse match, drift 0.
- Branch: lanes/r16-matrix (worktree tmp/wt-r16-matrix). No port/ behavior delta:
  port/src + include + tests untouched; port/ diff = air_matrix.sh
  pins ONLY (EXPECT_SHA 2a4cf0966 + EXPECT_ENC_MD5 c5ed7082, comment).
  No new bins (no exactcap round: tip == shipped bytes, CONFIRM via
  R15 tl1 ab1 bnew bands + R15 tip bands).
- Tree pins R16: EXPECT_SHA 2a4cf09669491d97a947a55b05cba6bba443079f,
  enc md5 c5ed708277472b8968aaa2ceb614a942 (tl1 ship in tip),
  dec md5 db4ae6b77fd721301a7c46c4cb677a2c (== R11-R15).
- Jobs: air_matrix.sh submit (pid 41967) exit 0; PGO submit (pid
  50073) exit 0. NO voids. Box MacBookAir.lan/27.0.1 ncpu=8
  clang 21.0.0. try-0 loads 1.14/1.29; matrix TSV-header load
  range 1.07-1.44, pgo end 1.45; post-rm 1.16 calm with no
  foreign compute (ps top = fseventsd transient + sshd probes,
  no bench/air jobs).
  Backblaze: scaffold resident + bzfilelist, ZERO
  bztransmit pre + post; disclosed, flat loads, A/B
  interleaved immunizes drift anyway.
  Slot claimed main tmp/CLAIM-air-slot.md + tmp/CLAIM-r16-
  matrix.md + tmp/air-slot-r16-matrix.md FIRST (idle
  verified 1.11, no jobs), held through all pulls, released after remote rm +
  commit. BUS-UP read+acked (r16-dispatch; serial Air=matrix,
  queue=tL9-after-RELEASE, memo local-only). SLOT-OK x2, flat loads throughout.
- Wall: matrix 618s (23:32:58Z->23:43:16Z; quiet-wait + 60s
  cool-down + 9x60s inter-run cooldowns); pgo 78s
  (23:45:55Z->23:47:13Z, no inter-run cooldown in run_gated
  --ab, same as R11-R15).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1;
  run_gated.sh --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP
  x4 GATE.log. 264 gate PASS matrix (240+24), 22 PGO (20+2).
  Raw-warmup dirs ABSENT after both. Local smoke (build-only,
  rc=0 warn 0, build-local.log kept) verified bins pre-submit.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R16 base + ship enc/dec);
  CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0
  (build-local.log); BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS; local
  recheck oracle-now.bin == oracle-air.pinned PASS (md5
  cc1e7e4b == R5/R7/R9-R15).
- quiet-wait try-0 pass; rc=0 EGATED=0; 264/264 cell-side gate
  PASS, 0 non-zero rc; 10/10 runs rows=168/168 both sides; pin
  uniform taskpolicy-t0l0; side order 5x[port apple] +
  5x[apple port]; void=0.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV datalines
  md5 5d68b09c == R12-R15 EXACTLY (ship byte-identical, as proven
  by tl1 FULL 12784/0 + d77 57904/0).
- On-box bytes-summary IDENT line missing again (BSD `paste
  -sd+` usage error, same cosmetic as R10-R15; local audit
  above authoritative).
- Recompute (tmp/matrix-r16/recompute16.py = R5/R7/R9-R15
  verbatim, md5 1c2551f3; checker pair worktree-tmp copies
  r16_cmp_check.py + r16_uplift_exact.py, repo-tmp per scratch
  rule): row-audit 20/20x168 PASS; MATRIX EXACT-24/24 +
  MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.29); build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (profile-data text byte-identical to R15, same
  as R4/R7/R9-R15); PGO-IDENT 12/12; pgoab rc=0, 20/20
  runs rows=168 (+2 warmup discarded), pin uniform, 0 refusals;
  load1 flat. Verdicts 6 SEP (6 faster, 0 slower) /
  18 OV. EXACT-24/24 values+verdicts AND uplifts-24/24 (shim
  symlinks in NVME waves/r16-matrix/pgo-shim, rm'd after).
- HEADLINE: same 6 SEP cells as R15, zero flips (7th straight
  0-slower round), uplifts repriced on shipped tip: tL1e
  +12.0->+7.2 (ship consumed ~40% of PGO-stack headroom;
  closer now +7.2) / tL5e +4.5->+2.7 / tL9e +5.8->+3.0 /
  mL1e +6.4->+8.9 (ROSE) / mL5e +6.3->+6.8 / mL9e +5.3->+5.2.
  L0 PGO ~0 again (tL0e -1.1 / mL0e -4.1 OV; static diet only, 4th
  round). tL9d sliver persists OV (+4.9 -> +6.4, touch 739.64
  exact 3rd round; watch R17). tL5d OV (+6.5 -> +5.5). Zeros L0
  dec n=63/68 (ns==0 drops both sides, same floor cell OV).

## R15-SHIP re-confirm: CONFIRM x3 + HOLD x1 + UNMOVED x20

CONFIRM = R16 tip-port median inside R15 tl1 ab1 bnew band
(tip == shipped bytes c5ed7082, expect ~0%). HOLD = R16 tip band
overlaps R15 tip band (UNMOVED rule: HOLD cells are untouched
paths; median-inside alongside). UNMOVED = band overlap
(untouched paths; ship+HOLD cells excluded).

- text-L1-enc: R16 138.97 (137.43-139.66) vs tl1 bnew 139.12
  (137.35-139.59). rel -0.1%, inside. CONFIRM.
- text-L5-enc: R16 106.43 (105.30-106.84) vs tl1 bnew 106.34
  (105.86-106.92). rel +0.1%, inside. CONFIRM.
- text-L9-enc: R16 82.48 (81.08-82.84) vs tl1 bnew 82.48
  (81.78-82.63). rel +0.0%, inside. CONFIRM.
- mixed-L9-enc (HOLD): R16 104.82 (100.39-105.93) vs R15 tip
  104.21 (98.06-105.40). rel +0.6%, overlap, median inside.
  UNCHANGED.
- Std: 20/20 UNMOVED. Loudest rels: mixed-L5-dec +2.9% /
  mixed-L1-dec +2.2% (wide-band noise, overlap), text-L0-enc
  +1.9% / mixed-L5-enc +1.6% / mixed-L9-dec -1.5%. Rest within
  +/-1.3%. n=70-vs-n=70 cross-run agreement = tip stable, no
  drift. (mL1e/mL5e mL9-interaction cells ride in UNMOVED:
  mL1e -0.3% / mL5e +1.6%, both overlap.)

## Delta vs R15 (full table RANKING.md)

- Top-5 same cells, ship reprices text legs: mL9e -64.7->-64.7
  (#2->#1, +0.0) / tL9e -64.8->-63.7 (#1->#2, +1.1) /
  mL1e -62.1->-62.3 (#4->#3, -0.2 noise) / mL5e -62.6->-62.1
  (#3->#4, +0.5) / tL1e -60.5->-57.1 (#5->#5, +3.4 SHIP).
  tL5e -58.4->-56.7 (#6->#6, +1.7 SHIP).
- SHIP moves (real, CONFIRM-backed): tL1e +3.4pp / tL5e +1.7pp /
  tL9e +1.1pp gap closed.
- NOISE (same classes as R15, disclosed): text-L0-enc +6.0pp
  (apple 1037 vs 935 drift, wide bands 871-1078; port 474->483
  stable); zeros-L0-enc -2.4pp (apple 1953 vs 2016 drift);
  text-L0-dec +2.2pp (apple 2381 vs 2294 drift, wide bands);
  mixed-L5-dec +1.5pp / mixed-L1-dec +0.9pp (wide bands overlap).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell
  (zeros L0 dec n=65/70 vs R15 68/70, same floor cell),
  same 19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R15: SEP count 6 -> 6, same cells, 0 slower (7th
  straight round). Text-leg PGO repriced down by ship (tL1e
  +12.0->+7.2 etc); mL1e PGO rose +6.4->+8.9. tL9d sliver
  persists OV; L0 PGO ~0 4th round.

## Reading (R16 territories)

- Top-5 MiB/s (MB/s, gap): mixed L9 enc (104.82/109.91,
  -64.7) / text L9 enc (82.48/86.49, -63.7) / mixed L1 enc
  (173.85/182.29, -62.3) / mixed L5 enc (132.63/139.07,
  -62.1) / text L1 enc (138.97/145.72, -57.1).
  Decode frontier = mixed L1 (-55.5, #7). Enc still owns the
  deficit list (6th round).
- Real enc (text/mixed L9/L5/L1): port 82-174 vs Apple
  227-461 (-57% to -65%, SEPARATED). L0s: mixed
  402 vs 862 (-53.4%), text 483 vs 935 (-48.3%, noisy).
  Decode residual std: text -47/-53%, mixed -46/-56%.
- PGO: enc gains repriced on shipped tip (tL1e +7.2 / tL5e +2.7 /
  tL9e +3.0 / mL1e +8.9 / mL5e +6.8 / mL9e +5.2 SEP).
  PGO-stack (+7.2 tL1e) still a closer, headroom halved by ship.
  mL0e PGO -4.1 OV (no L0 PGO headroom at all, confirmed 4th round).

## Evidence

- tmp/matrix-r16/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r16/pgo/ (SUBMIT-CMD.txt, job-pgo.log,
  build logs, pgobytes16.txt, cmp-pgo.txt, gated-pgoab/
  bbase+bnew TSVs; n.bin/g.bin scratch excluded) +
  tmp/matrix-r16/build-local.log (local rebuild rc=0 warn 0).
- tmp/matrix-r16/recompute16.py (= R5/R7/R9-R15
  1c2551f3) + recompute-out.txt + recompute-pgo-out.txt +
  RANKING.md (generated by worktree-tmp r16_ranking.py, parsed
  not transcribed; rank order = recompute native; R15 refs
  parsed from HEAD tmp/matrix-r15/RANKING.md; tl1 bnew parsed
  from tmp/r15tl1/air/ab1/ab/ab/cmp.txt; PGO uplift strings
  from filed cmp-pgo.txt).
- Remote matrix-ev/ + pgo-ev/ + port/build-pgo/ surgical-rm
  after pull (pull-complete: local 767+47 files = remote
  768+48 minus oracle_probe minus n.bin/g.bin plus local
  SUBMIT-CMD.txt; file-list diff clean; nested
  pull dirs flattened to tmp/, root cleaned, no re-upload
  echo -- tmp/ push-excluded). No ENOSPC/EMFILE events.
- Checkers as worktree-tmp copies (tmp/r16scratch/, committed
  scratch, repo-tmp per scratch rule) + r16_ranking.py
  (section-set adapted: R15-ship CONFIRM + HOLD mL9e) +
  ranking self-test log (self-test vs R15 data: table-1 24/24
  + PGO block 24/24 + footer byte-identical pre-run).
- lzpack paths NOT checked out (matrix runs no
  xctrace: easy-ssh timing only, nothing packed). Branch keeps
  pins-only + evidence shape.
- Q/A: none filed (0 cells blocked; answers/ re-checked before
  finalizing, nothing pending for matrix).
- Bus: BUS-UP read+acked (m1790984036-29477-bbb3, serial
  Air=matrix(queue tL9 next, memo local-only)); memo
  local-only ack read (m1790984006-28930-40e4, no Air
  contention). Wrote drops DROP-r16-matrix-1-matrix.md +
  DROP-r16-matrix-2-pgo.md (main tmp/hints/drops/) + 4 bus msgs
  (announce/hold x3 + BUS-UP ack) + RELEASE msgs at close +
  heartbeats. Inbox drained every turn (exit 2 = empty).

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute x2 arms, PGO 6/18 adjudicated EXACT, oracle-gate
## green, R15-SHIP 3/3 + HOLD 1/1 + UNMOVED 20/20)
