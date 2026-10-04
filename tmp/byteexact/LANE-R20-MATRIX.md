# LANE-R20-MATRIX (Round 20: fresh R19-tip ranking + PGO reprice; HOLD 1/1 + KILL 1/1 + UNMOVED 22/22)

- Base: lanes/lane-4 @b1998617f (R19 landed, 0 ships, H9 tip). rev-parse match, drift 0.
- Branch: lanes/r20-matrix (worktree /Volumes/NVME/lzmesh-cleanroom/waves/wt-r20-matrix).
  No port/ behavior delta: port/src + include + tests untouched; port/ diff =
  air_matrix.sh EXPECT pins ONLY (b1998617f, enc 3fec8aa3, comment). enc/dec md5
  unchanged (3fec8aa3/db4ae6b7). No new bins (tip == R19 bytes, H9 in tip).
- Tree pins R20: EXPECT_SHA b1998617ff6d492675ca89fd00be628a3cee0f31,
  enc md5 3fec8aa3274f901b1372be85936a77a2, dec md5 db4ae6b77fd721301a7c46c4cb677a2c.
- Jobs: air_matrix.sh submit (pid 83654) exit 0; PGO submit (pid
  91686) exit 0. NO voids. Box MacBookAir.lan/27.0.1 ncpu=8
  clang 21.0.0. quiet-wait try-0 pass both (matrix 1.06, pgo 0.99);
  post-rm 1.27 calm, 0 bench jobs in ps.
  Slot claimed main tmp/CLAIM-air-slot.md + tmp/CLAIM-r20-
  matrix.md + tmp/air-slot-r20-matrix.md FIRST (idle
  verified 1.88, no jobs), dispatcher CONFIRM m1791065723
  (holder matrix), held through all pulls, released after remote rm
  (RELEASE m1791066838, claims rm). BUS-UP read+acked (m1791065054) +
  ANNOUNCE-ack (m1791065170) + submitted-ACK (m1791065981, job
  verified live load 1.27). Claim-sat lesson: 467s (dispatcher parks
  r20-dispatch lane; future claims go there direct, not dispatcher lane).
- Wall: matrix 619s (22:15:27Z->22:25:46Z; quiet-wait + 60s
  cool-down + 9x60s inter-run cooldowns); pgo 78s
  (22:28:40Z->22:29:58Z, no inter-run cooldown in run_gated
  --ab, same as R11-R19). Matrix-end->PGO-start gap 174s (>60s cool-down rule).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1;
  run_gated.sh --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP
  x4 GATE.log. 264 gate PASS matrix (240+24), 22 PGO (20+2).
  Raw-warmup dirs ABSENT after both. Local smoke (build-only,
  rc=0 warn 0, build-local.log kept) verified bins pre-submit.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R20 base, enc 3fec8aa3 H9);
  CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0
  (build-local.log); BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (on-box sha 1e627ce5 == R19); local
  recheck PASS two ways (local oracle run == pinned cc1e7e4b AND
  pulled oracle-now.bin == pinned cc1e7e4b == R5/R7/R9-R19).
- quiet-wait try-0 pass (1.06); rc=0 EGATED=0; 264/264 cell-side gate
  PASS, 0 non-zero rc; 10/10 runs rows=168/168 both sides; pin
  uniform taskpolicy-t0l0; side order 5x[port apple] +
  5x[apple port]; void=0; 0 suspect flags in cmp-matrix.txt.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV datalines
  md5 5d68b09c == R12-R19 EXACTLY (0 ships, tip-identical).
- On-box bytes-summary IDENT line missing again (BSD `paste
  -sd+` usage error, same cosmetic as R10-R19; local audit
  above authoritative).
- Recompute (tmp/matrix-r20/recompute20.py = R5/R7/R9-R19
  verbatim, md5 1c2551f3; checker pair worktree-tmp copies
  r20_cmp_check.py + r20_uplift_exact.py, repo-tmp per scratch
  rule): row-audit 20/20x168 PASS; MATRIX EXACT-24/24 +
  MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=0.99); build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (log byte-identical to R19, cmp clean);
  PGO-IDENT 12/12; pgoab rc=0, 20/20
  runs rows=168 (+2 warmup discarded), pin uniform, 0 refusals;
  load1 flat 1.22-1.28. Verdicts 5 SEP (5 faster, 0 slower) /
  19 OV. EXACT-24/24 values+verdicts AND uplifts-24/24 (shim
  symlinks in NVME waves/r20-matrix/pgo-shim, rm'd after).
- HEADLINE: same 5 SEP cells as R19, uplifts within -0.3/+0.1
  (most stable reprice on record: tL1e +10.7/+0.0 / tL5e +4.2/+0.1 /
  tL9e +4.0/+0.0 / mL1e +5.2/-0.3 / mL5e +5.5/+0.1).
  0 slower = 11th straight 0-slower round.
- mL9e OV +4.0 2nd round (113.53 vs 118.04, overlap
  114.35<114.58). R20 overlap is tail-touch, NOT transient:
  per-run opt medians tight 116.93-118.82 (no run9-style dip).
  median gain intact 2 rounds. Verdict stands as measured.
- tL9d sliver touches EXACTLY yet OV (+6.0->+5.9, base hi
  739.64 == opt lo 739.64; suspect-base:run1 flag). Closest
  approach in 7 rounds; watch R21. mL9d OV wide (+5.4->+7.0).
  L0 PGO ~0 8th round (tL0e -1.0 / mL0e -2.7 OV).
  Zeros quantized hops (zL1e +0.0->-2.4 / zL5e -4.8->+0.0 /
  zL9e +0.0->-4.8, median hops 2976/3050/3125), bands overlap.
  Zeros L0d n=67/68 (ns==0 drops both sides, same floor cell OV).

## R19-HOLD/KILL RECONFIRM 1/1 + 1/1 + UNMOVED 22/22

R19 shipped 0 (mL9 V1 HOLD + tL9 E3 KILL, both banked unmerged).
RECONFIRM = R20 tip-port median inside R19 tip-port band (tip ==
bytes 3fec8aa3, expect ~0% rel). UNMOVED = band overlap.

- mixed L9 enc (HOLD flagship): R20 112.41 (107.47-114.36) vs R19 tip
  112.77 (107.85-114.16). rel -0.3%, gap-share -0.1pp, median inside,
  bands overlap. RECONFIRM. Gap -61.9->-62.1 (#1->#1).
- text L9 enc (KILL flagship): R20 87.97 (85.16-88.34) vs R19 tip
  88.00 (86.71-88.28). rel -0.0%, gap-share -0.0pp, median inside,
  bands overlap. RECONFIRM. Gap -61.2->-61.2 (#2->#2).
- L5-neutrality (load-bearing): tL5e -0.1% UNMOVED (106.16 vs
  106.25, bands overlap); mL5d +0.6% UNMOVED; PGO tL5e SEP +4.2
  (no PGO regression). H9 L5-neutral CONFIRMed on fresh tip, 2nd round.
- Std: 22/22 UNMOVED, all rels within -1.3%/+0.9%. Loudest:
  text-L0-dec -1.3% / mixed-L9-dec -1.0% / text-L9-dec -1.0%
  (wide-band noise, overlap). n=70-vs-n=70 cross-run agreement =
  tip stable, no drift.

## Delta vs R19 (full table RANKING.md)

- Top-7 rank order IDENTICAL: mL9e -62.1 (#1, -0.2) / tL9e -61.2
  (#2, +0.0) / mL5e -59.8 (#3, +0.0) / mL1e -59.7 (#4, -0.3) /
  tL1e -57.8 (#5, -0.1) / tL5e -56.7 (#6, +0.1) / mL1d -55.3 (#7, +0.4).
- NOISE (Apple-drift, all port sides UNMOVED, disclosed):
  text-L0-enc -4.5pp (apple 949.36->1037.34 drift, wide bands);
  text-L0-dec -2.6pp (apple 2270.30->2347.88 drift);
  zeros-L0-enc +2.4pp (apple 2016.13->1953.12 drift);
  zeros-L9-enc +7.2pp (apple 932.84->912.46 drift,
  tiny-denominator leverage).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell
  (zeros L0 dec n=64/70 vs 65/70, same floor cell), same
  19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R19: SEP count 5 -> 5 (same cells), 0 slower
  (11th straight round). Cell deltas within -0.3/+0.1 (SEP)
  except wide-band dec OV (mL1d +4.5->+2.3 / mL9d +5.4->+7.0,
  bands overlap). tL9d exact-touch OV; L0 PGO ~0 8th round.

## Reading (R20 territories)

- Top-5 MiB/s (MB/s, gap): mixed L9 enc (112.41/117.87,
  -62.1) / text L9 enc (87.97/92.24, -61.2) / mixed L5 enc
  (140.45/147.27, -59.8) / mixed L1 enc (185.74/194.76, -59.7) /
  text L1 enc (136.95/143.60, -57.8).
  Decode frontier = mixed L1 (-55.3, #7). Enc still owns the
  deficit list (10th round).
- Real enc (text/mixed L9/L5/L1): port 88-186 vs Apple
  227-460 (-57% to -62%, SEPARATED). L0s: mixed
  401 vs 862 (-53.5%), text 474 vs 1037 (-54.3%, noisy).
  Decode residual std: text -47/-53%, mixed -46/-55%.
- PGO: enc gains flat on tip (tL1e +10.7 / tL5e +4.2 /
  tL9e +4.0 / mL1e +5.2 / mL5e +5.5 SEP; mL9e +4.0 OV
  tail-touch). PGO-stack (+10.7 tL1e) still a closer; tL9e
  +4.0 SEP (stable 3 rounds +3.0/+4.0/+4.0) is tL9's measured
  micro-stack closer. mL0e PGO -2.7 OV (no L0 PGO headroom,
  confirmed 8th round).

## Evidence

- tmp/matrix-r20/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r20/pgo/ (SUBMIT-CMD.txt, job-pgo.log,
  build logs, pgobytes20.txt, cmp-pgo.txt, gated-pgoab/
  bbase+bnew TSVs; n.bin/g.bin scratch excluded) +
  tmp/matrix-r20/build-local.log (local rebuild rc=0 warn 0).
- tmp/matrix-r20/recompute20.py (= R5/R7/R9-R19
  1c2551f3) + recompute-out.txt + recompute-pgo-out.txt +
  RANKING.md (generated by worktree-tmp r20_ranking.py, parsed
  not transcribed; rank order = recompute native; R19 refs
  parsed from R19 RANKING.md + recompute-out; PGO uplift
  strings from filed cmp-pgo.txt; RECONFIRM arithmetic
  hand-verified x2: rel -0.3/-0.0 + gap-share -0.1/-0.0).
- Pull-complete: local ev 767 + pgo 47 files, shape-identical
  to R19 (767+47); completeness proven by row-audits
  (20/20x168 + 20/20x168), gate counts (264/22), EXACT x4.
  Remote matrix-ev/ + pgo-ev/ + port/build-pgo/ surgical-rm
  after pull. No ENOSPC/EMFILE events.
- Checkers as worktree-tmp copies (tmp/r20scratch/, committed
  scratch, repo-tmp per scratch rule) + r20_ranking.py
  (section-set adapted: HOLD-reconfirm + KILL-reconfirm +
  22-UNMOVED) + ranking self-test log (self-test vs R19 data:
  table-1 24/24 + PGO rows 24/24 byte-identical full rows pre-run).
- lzpack paths NOT checked out (matrix runs no
  xctrace: easy-ssh timing only, nothing packed). Branch keeps
  pins-only + evidence shape.
- Q/A: none filed (0 cells blocked; answers/ re-checked before
  finalizing; observed ANSWER-r19-mL9-3 PRELIM carry, not mine).
- Bus: BUS-UP read+acked (m1791065054; serial
  matrix per CONFIRM m1791065723); consumed
  8 R20 drops (mL9 nparse1/shape1, tL9 census1/t1kill,
  memo peekmix1/emit1/simd1/t1support1; T1-GENBIT +2-4% est
  noted, killed before my PGO reply).
  Wrote drops DROP-r20-matrix-1-matrix.md + DROP-r20-matrix-2-pgo.md
  (main tmp/hints/drops/) + bus msgs (announce, claim-poll, nudge,
  hold, RELEASE, drop-notices, tL9 PGO-answers m1791066849) +
  heartbeats hb1-4. Inbox drained every turn.

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute x2 arms, PGO 5/19 adjudicated EXACT, oracle-gate
## green, R19-HOLD RECONFIRM 1/1 + KILL RECONFIRM 1/1 + UNMOVED 22/22)
