# LANE-R21-MATRIX (Round 21: fresh R20-tip ranking + PGO reprice; HOLD 1/1 + UNMOVED 23/23)

- Base: lanes/lane-4 @5947e2456 (R20 landed, 0 ships, H9 tip). rev-parse match, drift 0.
- Branch: lanes/r21-matrix (worktree /Volumes/NVME/lzmesh-cleanroom/waves/wt-r21-matrix).
  No port/ behavior delta: port/src + include + tests untouched; port/ diff =
  air_matrix.sh EXPECT pins ONLY (5947e2456, enc 3fec8aa3, comment). enc/dec md5
  unchanged (3fec8aa3/db4ae6b7). No new bins (tip == R20 bytes, H9 in tip).
- Tree pins R21: EXPECT_SHA 5947e24566fd8465d5bd4240cea5072891df8aa2,
  enc md5 3fec8aa3274f901b1372be85936a77a2, dec md5 db4ae6b77fd721301a7c46c4cb677a2c.
- Jobs: air_matrix.sh submit (pid 93581) exit 0; PGO submit (pid
  2095) exit 0. NO voids. Box MacBookAir.lan/27.0.1 ncpu=8
  clang 21.0.0. quiet-wait try-0 pass both (matrix 1.29, pgo 1.16);
  post-rm 1.11 calm, 0 bench jobs in ps.
  Slot claimed main tmp/CLAIM-air-slot.md + tmp/CLAIM-r21-
  matrix.md + tmp/air-slot-r21-matrix.md FIRST (idle
  verified 0.98, no jobs), dispatcher CONFIRM m1791080813
  (holder matrix), held through all pulls, released after remote rm
  (RELEASE m1791081949, claims rm). BUS-UP read (m1791080780) +
  ANNOUNCE (m1791080670) + Air-CLAIM (m1791080797) + submitted-note
  (m1791080823). Claim-direct to r21-dispatch lane (R20 lesson kept).
- Wall: matrix 620s (02:26:58Z->02:37:18Z; quiet-wait + 60s
  cool-down + 9x60s inter-run cooldowns); pgo 116s
  submit->end (02:41:39Z->02:43:35Z, no inter-run cooldown in run_gated
  --ab, same as R11-R20). Matrix-end->PGO-submit gap 261s (>60s cool-down rule).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1;
  run_gated.sh --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP
  x4 GATE.log. 264 gate PASS matrix (240+24), 22 PGO (20+2).
  Raw-warmup dirs ABSENT after both. Local smoke (build-only,
  rc=0 warn 0, build-local.log kept) verified bins pre-submit.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R21 base, enc 3fec8aa3 H9);
  CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0
  (build-local.log); BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (on-box sha 1e627ce5 == R20); local
  recheck PASS two ways (local oracle run == pinned cc1e7e4b AND
  pulled oracle-now.bin == pinned cc1e7e4b == R5/R7/R9-R20).
- quiet-wait try-0 pass (1.29); rc=0 EGATED=0; 264/264 cell-side gate
  PASS, 0 non-zero rc; 10/10 runs rows=168/168 both sides; pin
  uniform taskpolicy-t0l0; side order alternating 5x[port apple] +
  5x[apple port]; void=0; 0 suspect flags in cmp-matrix.txt.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV datalines
  md5 5d68b09c == R12-R20 EXACTLY (0 ships, tip-identical).
- On-box bytes-summary IDENT line missing again (BSD `paste
  -sd+` usage error, same cosmetic as R10-R20; local audit
  above authoritative).
- Recompute (tmp/matrix-r21/recompute21.py = R5/R7/R9-R20
  verbatim, md5 1c2551f3; checker pair worktree-tmp copies
  r21_cmp_check.py + r21_uplift_exact.py, repo-tmp per scratch
  rule): row-audit 20/20x168 PASS; MATRIX EXACT-24/24 +
  MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.16); build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (log byte-identical to R20, md5 2227c2df, cmp clean);
  PGO-IDENT 12/12; pgoab rc=0, 20/20
  runs rows=168 (+2 warmup discarded), pin uniform, 0 refusals;
  load1 flat 1.16-1.33. Verdicts 5 SEP (5 faster, 0 slower) /
  19 OV. EXACT-24/24 values+verdicts AND uplifts-24/24 (shim
  symlinks in NVME waves/r21-matrix/pgo-shim, rm'd after).
- HEADLINE: same 5 SEP cells as R20, uplifts within -0.1/+0.1
  (most stable reprice on record: tL1e +10.6/-0.1 / tL5e +4.1/-0.1 /
  tL9e +3.9/-0.1 / mL1e +5.1/-0.1 / mL5e +5.6/+0.1).
  0 slower = 12th straight 0-slower round.
- mL9e OV +4.2 3rd round (113.22 vs 117.92, overlap
  114.25<114.68). median gain intact 3 rounds. Verdict stands as measured.
- tL9d EXACT-touch OV 2nd round (+5.9->+6.0, base hi
  739.64 == opt lo 739.64; suspect-opt:run1 flag, R20 had
  suspect-base:run1). Sliver persists, not transient. mL9d OV wide
  (+7.0->+4.8, bands overlap). L0 PGO ~0 9th round
  (tL0e -1.0 / mL0e -3.6 OV).
  Zeros quantized hops (zL1e -2.4->+0.0 / zL5e +0.0->+2.5 /
  zL9e -4.8->+0.0, median hops 2976/3050/3125), bands overlap.
  Zeros L0d n=68/64 (ns==0 drops both sides, same floor cell OV).

## R20-HOLD RECONFIRM 1/1 + UNMOVED 23/23

R20 shipped 0 (tL9 T2 HOLD banked, NOT merged; mL9 no-vehicle, NOTHING banked).
RECONFIRM = R21 tip-port median inside R20 tip-port band (tip ==
bytes 3fec8aa3, expect ~0% rel). UNMOVED = band overlap.

- text L9 enc (HOLD flagship): R21 87.92 (86.75-88.25) vs R20 tip
  87.97 (85.16-88.34). rel -0.1%, gap-share -0.0pp, median inside,
  bands overlap. RECONFIRM. Gap -61.2->-61.3 (#2->#2).
- L5-neutrality (load-bearing): tL5e +0.1% UNMOVED (106.22 vs
  106.16, bands overlap); mL5d +2.9% UNMOVED; PGO tL5e SEP +4.1
  (no PGO regression). H9 L5-neutral CONFIRMed on fresh tip, 3rd round.
- Std: 23/23 UNMOVED, all rels within -0.4%/+2.9%. Loudest:
  mixed-L5-dec +2.9% / text-L9-dec +1.0%
  (wide-band noise, overlap). n=70-vs-n=70 cross-run agreement =
  tip stable, no drift.

## Delta vs R20 (full table RANKING.md)

- Top-7 rank order IDENTICAL: mL9e -62.0 (#1, +0.1) / tL9e -61.3
  (#2, -0.1) / mL5e -60.0 (#3, -0.2) / mL1e -59.6 (#4, +0.1) /
  tL1e -57.6 (#5, +0.2) / tL5e -56.9 (#6, -0.2) / mL1d -55.5 (#7, -0.2).
- NOISE (disclosed): text-L0-enc +3.0pp (apple 1037.34->976.29
  drift, port +0.2% UNMOVED); text-L0-dec +2.4pp (apple
  2347.88->2258.85, port +0.5% UNMOVED); zeros-L0-enc -2.4pp
  (apple 1953.12->2016.13, port IDENTICAL incl bands);
  zeros-L9-enc -2.4pp (apple 912.46->919.12,
  tiny-denominator leverage, port IDENTICAL); mixed-L5-dec +1.5pp
  (PORT wide-band +2.9% shift, bands overlap, apple median flat 2659.57).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell
  (zeros L0 dec n=68/70 vs 64/70, same floor cell), same
  19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R20: SEP count 5 -> 5 (same cells), 0 slower
  (12th straight round). Cell deltas within -0.1/+0.1 (SEP)
  except wide-band dec OV (mL9d +7.0->+4.8, bands overlap).
  tL9d exact-touch OV 2nd round; L0 PGO ~0 9th round.

## Reading (R21 territories)

- Top-5 MiB/s (MB/s, gap): mixed L9 enc (112.92/118.41,
  -62.0) / text L9 enc (87.92/92.19, -61.3) / mixed L5 enc
  (140.53/147.36, -60.0) / mixed L1 enc (186.57/195.63, -59.6) /
  text L1 enc (137.17/143.83, -57.6).
  Decode frontier = mixed L1 (-55.5, #7). Enc still owns the
  deficit list (11th round).
- Real enc (text/mixed L9/L5/L1): port 88-187 vs Apple
  227-461 (-57% to -62%, SEPARATED). L0s: mixed
  401 vs 862 (-53.5%), text 475 vs 976 (-51.3%, noisy).
  Decode residual std: text -44/-53%, mixed -46/-56%.
- PGO: enc gains flat on tip (tL1e +10.6 / tL5e +4.1 /
  tL9e +3.9 / mL1e +5.1 / mL5e +5.6 SEP; mL9e +4.2 OV
  tail-touch 3rd round). PGO-stack (+10.6 tL1e) still a closer; tL9e
  +3.9 SEP (stable 4 rounds +3.0/+4.0/+4.0/+3.9) is tL9's measured
  micro-stack closer. mL0e PGO -3.6 OV (no L0 PGO headroom,
  confirmed 9th round).

## Evidence

- tmp/matrix-r21/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r21/pgo/ (SUBMIT-CMD.txt, job-pgo.log,
  build logs, pgobytes21.txt, cmp-pgo.txt, gated-pgoab/
  bbase+bnew TSVs; n.bin/g.bin scratch excluded) +
  tmp/matrix-r21/build-local.log (local rebuild rc=0 warn 0).
- tmp/matrix-r21/recompute21.py (= R5/R7/R9-R20
  1c2551f3) + recompute-out.txt + recompute-pgo-out.txt +
  RANKING.md (generated by worktree-tmp r21_ranking.py, parsed
  not transcribed; rank order = recompute native; R20 refs
  parsed from R20 RANKING.md + recompute-out; PGO uplift
  strings from filed cmp-pgo.txt; RECONFIRM arithmetic
  hand-verified x2: rel -0.057 + gap-share -0.022pp).
- Pull-complete: local ev 767 + pgo 47 files, shape-identical
  to R20 (767+47); completeness proven by row-audits
  (20/20x168 + 20/20x168), gate counts (264/22), EXACT x4.
  Remote matrix-ev/ + pgo-ev/ + port/build-pgo/ surgical-rm
  after pull. No ENOSPC/EMFILE events.
- Checkers as worktree-tmp copies (tmp/r21scratch/, committed
  scratch, repo-tmp per scratch rule) + r21_ranking.py
  (section-set adapted: HOLD-reconfirm + 23-UNMOVED, KILL
  section removed) + ranking self-test log (self-test vs R20 data:
  table-1 24/24 + PGO rows 24/24 byte-identical full rows pre-run).
- lzpack paths NOT checked out (matrix runs no
  xctrace: easy-ssh timing only, nothing packed). Branch keeps
  pins-only + evidence shape.
- Q/A: none filed (0 cells blocked; answers/ re-checked before
  finalizing).
- Bus: BUS-UP read (m1791080780; serial
  matrix per CONFIRM m1791080813); consumed
  5 R21 drops (tL9 t2tu1, mL9 legcensus1,
  memo septu1/septu2/micro1sweep; MICRO-1 L5-gate + interpose-T2
  +4.4 ceiling noted).
  Wrote drops DROP-r21-matrix-1-matrix.md + DROP-r21-matrix-2-pgo.md
  (main tmp/hints/drops/) + bus msgs (announce, claim-poll, Air-CLAIM,
  submitted-note, RELEASE, peer FYI tL9/mL9, drop-notices, memo FYI) +
  heartbeats hb1-4. Inbox drained every turn.

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute x2 arms, PGO 5/19 adjudicated EXACT, oracle-gate
## green, R20-HOLD RECONFIRM 1/1 + UNMOVED 23/23)
