# LANE-R22-MATRIX (Round 22: fresh R21-tip ranking + PGO reprice; HOLD 1/1 + UNMOVED 23/23)

- Base: lanes/lane-4 @2c5fc993f (R21 landed, 0 ships, H9 tip). rev-parse match, drift 0.
- Branch: lanes/r22-matrix (worktree /Volumes/NVME/lzmesh-cleanroom/waves/wt-r22-matrix).
  No port/ behavior delta: port/src + include + tests untouched; port/ diff =
  air_matrix.sh EXPECT_SHA ONLY (2c5fc993f, R21-land comment). enc/dec md5
  unchanged (3fec8aa3/db4ae6b7). No new bins (tip == R21 bytes, H9 in tip).
- Tree pins R22: EXPECT_SHA 2c5fc993fab19d7f3379755344d10ff5349c9b69,
  enc md5 3fec8aa3274f901b1372be85936a77a2, dec md5 db4ae6b77fd721301a7c46c4cb677a2c.
- Jobs: air_matrix.sh submit (pid 3749) exit 0; PGO submit (pid
  11827) exit 0. NO voids. Box MacBookAir.lan/27.0.1 ncpu=8
  clang 21.0.0. quiet-wait try-0 pass both (matrix 1.31, pgo 1.33);
  post-rm 1.21 calm, 0 bench jobs in ps.
  Slot claimed main tmp/CLAIM-air-slot.md + tmp/CLAIM-r22-
  matrix.md + tmp/air-slot-r22-matrix.md FIRST (idle
  verified 1.10, no jobs), dispatcher CONFIRM m1791091795
  (holder matrix), held through all pulls, released after remote rm
  (RELEASE m1791092899 ACCEPTED, claims rm). BUS-UP read (m1791091724) +
  ANNOUNCE (m1791091592) + claim-poll retag (m1791091703 self-bounced on
  [self] tag per route rule -> m1791091752 untagged) + submitted-notes +
  RUN-START/STOP x2.
- Wall: matrix 618s on-box (05:30:04Z->05:40:22Z; quiet-wait + 60s
  cool-down + 9x60s inter-run cooldowns); pgo 78s
  submit->end (05:44:03Z->05:45:21Z, no inter-run cooldown in run_gated
  --ab, same as R11-R21). Matrix-end->PGO-submit gap 221s (>60s floor
  05:43:34Z respected).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1;
  run_gated.sh --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP
  x4 GATE.log. 264 gate PASS matrix (240+24), 22 PGO (20+2).
  Raw-warmup dirs ABSENT after both (raw/ run1..run10 only). Local smoke
  (build-only, rc=0 warn 0, build-local.log kept) verified bins pre-submit.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R22 base, enc 3fec8aa3 H9);
  CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0
  (build-local.log); BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (on-box sha 1e627ce5 == R21); local
  recheck PASS two ways (local oracle run == pinned cc1e7e4b AND
  pulled oracle-now.bin == pinned cc1e7e4b == R5/R7/R9-R21).
- quiet-wait try-0 pass (1.31); rc=0 EGATED=0; 264/264 cell-side gate
  PASS, 0 non-zero rc; 10/10 runs rows=168/168 both sides; pin
  uniform taskpolicy-t0l0; side order alternating 5x[port apple] +
  5x[apple port]; void=0; 0 suspect flags in cmp-matrix.txt.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV datalines
  md5 5d68b09c == R12-R21 EXACTLY (0 ships, tip-identical).
- On-box bytes-summary IDENT line missing again (BSD `paste
  -sd+` usage error, same cosmetic as R10-R21; local audit
  above authoritative).
- Recompute (tmp/matrix-r22/recompute22.py = R5/R7/R9-R21
  verbatim, md5 1c2551f3; checker pair worktree-tmp copies
  r22_cmp_check.py + r22_uplift_exact.py, repo-tmp per scratch
  rule): row-audit 20/20x168 PASS; MATRIX EXACT-24/24 +
  MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.33); enc_base ABSENT; build-port rc=0 warn 0;
  build-pgo rc=0 warn 2 (log byte-identical to R21, md5 2227c2df, cmp clean);
  PGO-IDENT 12/12; pgoab rc=0, 20/20
  runs rows=168 (+2 warmup discarded), pin uniform, 0 refusals;
  load1 flat 1.35-1.38. Verdicts 5 SEP (5 faster, 0 slower) /
  19 OV. EXACT-24/24 values+verdicts AND uplifts-24/24 (shim
  symlinks in NVME waves/r22-matrix/pgo-shim, rm'd after).
- HEADLINE: same 5 SEP cells as R21, uplifts within +0.0/+0.2
  (tL1e +10.7/+0.1 / tL5e +4.1/+0.0 / tL9e +4.0/+0.1 /
  mL1e +5.3/+0.2 / mL5e +5.7/+0.1).
  0 slower = 13th straight 0-slower round.
- mL9e OV +3.7 4th round (113.58 vs 117.81, overlap
  114.46<114.78). median gain intact 4 rounds. memo-pgoflip1 prediction
  HOLDS (stays OV; median +3.7 below ~+4.6 flip line). Verdict stands as measured.
- tL9d EXACT-touch OV 3rd round (+6.0->+5.5, base hi
  739.64 == opt lo 739.64 AGAIN, no suspect flag this round; R21 had
  suspect-opt:run1, R20 suspect-base:run1). Sliver structural, not transient.
  tL5d OV +6.3->+6.0 (bands overlap 730.99<735.29). mL9d OV wide
  (+4.8->+7.0, bands overlap). L0 PGO ~0 10th round
  (tL0e -1.2 / mL0e -3.2 OV).
  Zeros quantized hops (zL1e +0.0->-2.4 / zL5e +2.5->+0.0 /
  zL9e +0.0->+0.0, median hops 2976/3050), bands overlap.
  Zeros L0d n=66/66 (ns==0 drops both sides, same floor cell OV).

## R21-HOLD RECONFIRM 1/1 + UNMOVED 23/23

R21 shipped 0 (tL9 V3 HOLD banked, NOT merged; mL9 no-vehicle, NOTHING banked).
RECONFIRM = R22 tip-port median inside R21 tip-port band (tip ==
bytes 3fec8aa3, expect ~0% rel). UNMOVED = band overlap.

- text L9 enc (HOLD flagship): R22 87.89 (86.58-88.19) vs R21 tip
  87.92 (86.75-88.25). rel -0.0%, gap-share -0.0pp, median inside,
  bands overlap. RECONFIRM. Gap -61.3->-61.3 (#2->#2).
- L5-neutrality (load-bearing): tL5e -0.1% UNMOVED (106.16 vs
  106.22, bands overlap); mL5d +0.0% UNMOVED; PGO tL5e SEP +4.1
  (no PGO regression). H9 L5-neutral CONFIRMed on fresh tip, 4th round.
- Std: 23/23 UNMOVED, all rels within -0.8%/+1.8%. Loudest:
  text-L0-dec +1.8% / text-L0-enc -0.8%
  (wide-band noise, overlap). n=70-vs-n=70 cross-run agreement =
  tip stable, no drift.

## Delta vs R21 (full table RANKING.md)

- Top-7 rank order IDENTICAL: mL9e -62.2 (#1, -0.2) / tL9e -61.3
  (#2, +0.0) / mL5e -59.8 (#3, +0.2) / mL1e -59.6 (#4, +0.0) /
  tL1e -57.7 (#5, -0.1) / tL5e -56.8 (#6, +0.1) / mL1d -55.3 (#7, +0.2).
- NOISE (disclosed): text-L0-enc -1.3pp (apple 976.29->994.88
  drift, port -0.8% UNMOVED); one rank swap #10/#11 (L0-enc/L5-dec).
  Everything else within +/-0.2pp. Most stable round on record.
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell
  (zeros L0 dec n=65/70 vs 68/70, same floor cell), same
  19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R21: SEP count 5 -> 5 (same cells), 0 slower
  (13th straight round). Cell deltas within +0.0/+0.2 (SEP).
  tL9d exact-touch OV 3rd round (no flag); mL9e OV 4th round;
  L0 PGO ~0 10th round.

## Reading (R22 territories)

- Top-5 MiB/s (MB/s, gap): mixed L9 enc (112.36/117.82,
  -62.2) / text L9 enc (87.89/92.16, -61.3) / mixed L5 enc
  (140.29/147.10, -59.8) / mixed L1 enc (186.57/195.63, -59.6) /
  text L1 enc (137.14/143.80, -57.7).
  Decode frontier = mixed L1 (-55.3, #7). Enc still owns the
  deficit list (12th round).
- Real enc (text/mixed L9/L5/L1): port 88-187 vs Apple
  227-461 (-57% to -62%, SEPARATED). L0s: mixed
  401 vs 862 (-53.5%), text 471 vs 995 (-52.6%, noisy).
  Decode residual std: text -44/-53%, mixed -46/-55%.
- PGO: enc gains flat on tip (tL1e +10.7 / tL5e +4.1 /
  tL9e +4.0 / mL1e +5.3 / mL5e +5.7 SEP; mL9e +3.7 OV
  tail 4th round). PGO-stack (+10.7 tL1e) still a closer; tL9e
  +4.0 SEP (stable 5 rounds +3.0/+4.0/+4.0/+3.9/+4.0) is tL9's measured
  micro-stack closer. mL0e PGO -3.2 OV (no L0 PGO headroom,
  confirmed 10th round).

## Evidence

- tmp/matrix-r22/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r22/pgo/ (SUBMIT-CMD.txt, job-pgo.log,
  build logs, pgobytes22.txt, cmp-pgo.txt, gated-pgoab/
  bbase+bnew TSVs; n.bin/g.bin scratch excluded) +
  tmp/matrix-r22/build-local.log (local rebuild rc=0 warn 0).
- tmp/matrix-r22/recompute22.py (= R5/R7/R9-R21
  1c2551f3) + recompute-out.txt + recompute-pgo-out.txt +
  RANKING.md (generated by worktree-tmp r22_ranking.py, parsed
  not transcribed; rank order = recompute native; R21 refs
  parsed from R21 RANKING.md + recompute-out; PGO uplift
  strings from filed cmp-pgo.txt; RECONFIRM arithmetic
  hand-verified x2: rel -0.034 + gap-share -0.013pp).
- Pull-complete: local ev 767 + pgo 47 files, shape-identical
  to R21 (767+47); completeness proven by row-audits
  (20/20x168 + 20/20x168), gate counts (264/22), EXACT x4.
  Remote matrix-ev/ + pgo-ev/ + port/build-pgo/ surgical-rm
  after pull. No ENOSPC/EMFILE events.
- Checkers as worktree-tmp copies (tmp/r22scratch/, committed
  scratch, repo-tmp per scratch rule) + r22_ranking.py
  (section-set adapted: HOLD-reconfirm + 23-UNMOVED, V3 text) +
  ranking self-test log (self-test vs R21 data:
  table-1 24/24 + PGO rows 24/24 byte-identical full rows pre-run).
- lzpack paths NOT checked out (matrix runs no
  xctrace: easy-ssh timing only, nothing packed). Branch keeps
  pins-only + evidence shape.
- Q/A: none filed (0 cells blocked; answers/ re-checked before
  finalizing).
- Bus: BUS-UP read (m1791091724; serial
  matrix per CONFIRM m1791091795); consumed
  6 R22 drops (memo pgoflip1/memset1/interpose1, tL9 mblk1/prof1,
  mL9 repclimb1; pgoflip1 prediction HOLDS + repclimb1 drop-rep1
  flip NOT in standard rig noted).
  Wrote drops DROP-r22-matrix-1-matrix.md + DROP-r22-matrix-2-pgo.md
  (main tmp/hints/drops/ + lane mirror) + bus msgs (announce, claim-poll
  retag, Air-CLAIM cycle, RUN-START/STOP x2, RELEASE ACCEPTED, peer FYI
  tL9/mL9/memo, drop-notices) + heartbeats hb1-4. Inbox drained every turn.

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute x2 arms, PGO 5/19 adjudicated EXACT, oracle-gate
## green, R21-HOLD RECONFIRM 1/1 + UNMOVED 23/23)
