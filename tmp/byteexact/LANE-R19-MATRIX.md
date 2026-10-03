# LANE-R19-MATRIX (Round 19: fresh H9-tip ranking + PGO reprice; SHIP-CONFIRM 1/1 + COGAIN 2/2 + HOLD 1/1 + UNMOVED 20/20)

- Base: lanes/lane-4 @abdcc25b9 (R18 landed, H9 mL9e ship in tip). rev-parse match, drift 0.
- Branch: lanes/r19-matrix (worktree /Volumes/NVME/lzmesh-cleanroom/waves/wt-r19-matrix).
  No port/ behavior delta: port/src + include + tests untouched; port/ diff =
  air_matrix.sh EXPECT pins ONLY (abdcc25b9, enc 3fec8aa3, comment). enc/dec md5
  unchanged (3fec8aa3/db4ae6b7). No new bins (tip == R18 bytes, H9 in tip).
- Tree pins R19: EXPECT_SHA abdcc25b9a4af56abafef1939158f762dcb61e15,
  enc md5 3fec8aa3274f901b1372be85936a77a2, dec md5 db4ae6b77fd721301a7c46c4cb677a2c.
- Jobs: air_matrix.sh submit (pid 73806) exit 0; PGO submit (pid
  81936) exit 0. NO voids. Box MacBookAir.lan/27.0.1 ncpu=8
  clang 21.0.0. quiet-wait try-0 pass both (matrix 1.05-1.53 TSV-header
  range, pgo flat 1.37); post-rm 1.55 calm, 0 bench jobs in ps.
  Slot claimed main tmp/CLAIM-air-slot.md + tmp/CLAIM-r19-
  matrix.md + tmp/air-slot-r19-matrix.md FIRST (idle
  verified 1.60, no jobs), dispatcher CONFIRM m1791046582
  (holder matrix), held through all pulls, released after remote rm
  (RELEASE m1791047794, claims rm). BUS-UP read+acked (m1791046511).
  Self-tag lesson kept: dispatcher copies tagged [r19-dispatch], landed x3.
- Wall: matrix 619s (16:57:10Z->17:07:29Z; quiet-wait + 60s
  cool-down + 9x60s inter-run cooldowns); pgo 78s
  (17:10:47Z->17:12:05Z, no inter-run cooldown in run_gated
  --ab, same as R11-R18). Matrix-end->PGO-start gap ~200s (>60s cool-down rule).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1;
  run_gated.sh --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP
  x4 GATE.log. 264 gate PASS matrix (240+24), 22 PGO (20+2).
  Raw-warmup dirs ABSENT after both. Local smoke (build-only,
  rc=0 warn 0, build-local.log kept) verified bins pre-submit.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R19 base, enc 3fec8aa3 H9);
  CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0
  (build-local.log); BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (on-box sha 1e627ce5 == R18); local
  recheck PASS two ways (local oracle run == pinned cc1e7e4b AND
  pulled oracle-now.bin == pinned cc1e7e4b == R5/R7/R9-R18).
- quiet-wait try-0 pass; rc=0 EGATED=0; 264/264 cell-side gate
  PASS, 0 non-zero rc; 10/10 runs rows=168/168 both sides; pin
  uniform taskpolicy-t0l0; side order 5x[port apple] +
  5x[apple port]; void=0; 0 suspect flags in cmp-matrix.txt.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV datalines
  md5 5d68b09c == R12-R18 EXACTLY (H9 byte-identical ship).
- On-box bytes-summary IDENT line missing again (BSD `paste
  -sd+` usage error, same cosmetic as R10-R18; local audit
  above authoritative).
- Recompute (tmp/matrix-r19/recompute19.py = R5/R7/R9-R18
  verbatim, md5 1c2551f3; checker pair worktree-tmp copies
  r19_cmp_check.py + r19_uplift_exact.py, repo-tmp per scratch
  rule): row-audit 20/20x168 PASS; MATRIX EXACT-24/24 +
  MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.11); build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (profile-data text byte-identical to R18, same
  as R4/R7/R9-R18); PGO-IDENT 12/12; pgoab rc=0, 20/20
  runs rows=168 (+2 warmup discarded), pin uniform, 0 refusals;
  load1 flat 1.37. Verdicts 5 SEP (5 faster, 0 slower) /
  19 OV. EXACT-24/24 values+verdicts AND uplifts-24/24 (shim
  symlinks in NVME waves/r19-matrix/pgo-shim, rm'd after).
- HEADLINE: mL9e SEP->OV flip (+4.8->+4.0), first SEP-count
  change in 10 rounds; cause = run9-opt transient (reps
  104-113 vs 114-120 all other runs; sole suspect flag;
  mL5e-rep1 same run dipped 125 vs 144+ but stayed SEP;
  t/mL1e + tL9e run9 clean). Verdict stands as measured
  (no run-dropping, R18-run7 precedent); median gain intact.
  0 slower = 10th straight 0-slower round.
- Ship-interaction reprices (disclosed): tL1e +7.1->+10.7
  (base -1.6% = H9 codegen cost == abh9 -1.6 OV, opt +1.7%:
  PGO recovers H9 cost and then some) / mL1e +8.9->+5.5
  (base +6.4% ship gain in base, opt +3.1%: H9 took part of
  PGO headroom) / tL9e +3.0->+4.0 / tL5e +2.4->+4.1 (same
  SEP cells) / mL5e +5.8->+5.4.
  L0 PGO ~0 again (tL0e -1.2 / mL0e -3.0 OV; static diet only, 7th
  round). tL9d sliver persists OV (+5.5 -> +6.0, bands overlap
  739.43<739.64, no exact touch; watch R20). mL9d OV
  (+6.0 -> +5.4, wide bands). Zeros quantized hops (zL5e
  -2.4->-4.8 median 3125->2976 etc., bands overlap).
  Zeros L0d n=63/66 (ns==0 drops both sides, same floor cell OV).

## R18-SHIP CONFIRM 1/1 + COGAIN 2/2 + HOLD 1/1 + UNMOVED 20/20

R18 shipped H9 (mL9e +5.2 SEP gate 113.84 + mL1e/mL5e SEP co-gains); tL9 HOLD (D21b 65ad1f37 unmerged).
CONFIRM = R19 tip-port median inside H9 abh9 bnew band. UNCHANGED/UNMOVED =
band overlap (HOLD cells are untouched paths; median-inside alongside).

- mixed L9 enc (SHIP): R19 112.77 (107.85-114.16) vs H9 bnew
  113.84 (109.30-114.68). rel -0.9%, gap-share +2.1pp, median inside.
  CONFIRM. Gap -63.4->-61.9 (#1->#1, ship repriced in matrix).
- mixed L1 enc (COGAIN): R19 186.43 (181.40-188.25) vs H9 bnew
  186.29 (179.44-188.54). rel +0.1%, gap-share +2.9pp, median inside.
  CONFIRM. Gap -62.3->-59.4 (#2->#4).
- mixed L5 enc (COGAIN): R19 140.61 (138.43-142.21) vs H9 bnew
  140.45 (138.21-142.30). rel +0.1%, gap-share +2.4pp, median inside.
  CONFIRM. Gap -61.9->-59.8 (#3->#3).
- text L9 enc (HOLD): R19 88.00 (86.71-88.28) vs R18 tip
  87.08 (83.67-87.66). rel +1.1%, overlap, median OUTSIDE
  (above); D21b tip-base 87.41 (86.31-87.72): median OUTSIDE
  (+0.28). UNCHANGED. Level sits inside H9 abh9 opt band
  87.35-88.15 = ship's +0.5 OV tL9e nudge (shared path),
  not drift.
- L5-neutrality (load-bearing): tL5e +0.0% UNMOVED (106.25
  both rounds, bands nested); mL5d +0.0%; PGO tL5e SEP +4.1
  (no PGO regression). H9 L5-neutral CONFIRMed on fresh tip.
- Std: 20/20 UNMOVED. Loudest rels: zeros-L0-enc +2.4%
  (median hop 1488->1524, bands overlap) / mixed-L9-dec +2.1%
  / text-L0-enc +1.3% (wide-band noise, overlap). Rest within
  -1.3%/+1.2%. n=70-vs-n=70 cross-run agreement = tip stable, no drift.

## Delta vs R18 (full table RANKING.md)

- Top-5 reshuffled by ship: mL9e -63.4->-61.9 (#1->#1, +1.5,
  port +5.7% + apple drift) / tL9e -61.5->-61.2 (#4->#2, +0.3)
  / mL5e -61.9->-59.8 (#3->#3, +2.1) / mL1e -62.3->-59.4
  (#2->#4, +2.9) / tL1e -57.2->-57.7 (#5->#5, -0.5).
  tL5e -56.7->-56.8 (#6->#6, -0.1).
- SHIP move: mL9e +1.5pp + mL1e +2.9pp + mL5e +2.1pp (H9 in
  tip, all 3 CONFIRMed). tL9e +0.3pp (ship nudge, disclosed above).
- NOISE (same classes as R18, disclosed): text-L0-enc +4.8pp
  (apple 1035.20->949.36 drift, wide bands both sides);
  text-L0-dec +2.8pp (apple 2369.72->2270.30 drift, wide bands
  1984-2475); zeros-L9-enc -9.6pp (apple 905.80->932.84 drift,
  tiny-denominator leverage); zeros-L0-enc -0.6pp (port median
  hop 1488->1524, quantized).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell
  (zeros L0 dec n=65/70, same floor cell), same
  19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R18: SEP count 6 -> 5 (mL9e run9-transient flip),
  0 slower (10th straight round). Ship-interaction reprices
  tL1e +3.6 / mL1e -3.4 (disclosed above); rest within
  -0.8/+1.7. tL9d sliver persists OV without exact touch;
  L0 PGO ~0 7th round.

## Reading (R19 territories)

- Top-5 MiB/s (MB/s, gap): mixed L9 enc (112.77/118.25,
  -61.9) / text L9 enc (88.00/92.27, -61.2) / mixed L5 enc
  (140.61/147.44, -59.8) / mixed L1 enc (186.43/195.49, -59.4) /
  text L1 enc (137.29/143.96, -57.7).
  Decode frontier = mixed L1 (-55.7, #7). Enc still owns the
  deficit list (9th round).
- Real enc (text/mixed L9/L5/L1): port 88-186 vs Apple
  227-460 (-57% to -62%, SEPARATED). L0s: mixed
  401 vs 862 (-53.5%), text 477 vs 949 (-49.8%, noisy).
  Decode residual std: text -44/-53%, mixed -46/-56%.
- PGO: enc gains repriced on H9 tip (tL1e +10.7 / tL5e +4.1 /
  tL9e +4.0 / mL1e +5.5 / mL5e +5.4 SEP; mL9e +4.0 OV transient).
  PGO-stack (+10.7 tL1e) still a closer. mL0e PGO -3.0 OV
  (no L0 PGO headroom at all, confirmed 7th round).

## Evidence

- tmp/matrix-r19/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r19/pgo/ (SUBMIT-CMD.txt, job-pgo.log,
  build logs, pgobytes19.txt, cmp-pgo.txt, gated-pgoab/
  bbase+bnew TSVs; n.bin/g.bin scratch excluded) +
  tmp/matrix-r19/build-local.log (local rebuild rc=0 warn 0) +
  tmp/matrix-r19/D21b-cmp-ref.txt (HOLD ref, md5 cc032ff4 from lanes/r18-tL9).
- tmp/matrix-r19/recompute19.py (= R5/R7/R9-R18
  1c2551f3) + recompute-out.txt + recompute-pgo-out.txt +
  RANKING.md (generated by worktree-tmp r19_ranking.py, parsed
  not transcribed; rank order = recompute native; R18 refs
  parsed from R18 RANKING.md + recompute-out; ship refs parsed
  from filed H9 abh9 cmp.txt; HOLD D21b base parsed from
  vendored D21b cmp; PGO uplift strings from filed
  cmp-pgo.txt; CONFIRM arithmetic hand-verified x3: rel
  -0.9/+0.1/+0.1 + gap-share +2.1/+2.9/+2.4).
- Pull-complete: local ev 767 + pgo 47 files, shape-identical
  to R18 (767+47); completeness proven by row-audits
  (20/20x168 + 20/20x168), gate counts (264/22), EXACT x4.
  Remote matrix-ev/ + pgo-ev/ + port/build-pgo/ surgical-rm
  after pull. No ENOSPC/EMFILE events.
- Checkers as worktree-tmp copies (tmp/r19scratch/, committed
  scratch, repo-tmp per scratch rule) + r19_ranking.py
  (section-set adapted: SHIP-CONFIRM + SHIP-COGAIN + HOLD +
  20-UNMOVED) + ranking self-test log (self-test vs R18 data:
  table-1 24/24 + PGO block 24/24 byte-identical full rows pre-run).
- lzpack paths NOT checked out (matrix runs no
  xctrace: easy-ssh timing only, nothing packed). Branch keeps
  pins-only + evidence shape.
- Q/A: none filed (0 cells blocked; answers/ re-checked before
  finalizing, nothing pending for matrix).
- Bus: BUS-UP read+acked (m1791046511; serial
  matrix per CONFIRM m1791046582); consumed
  DROP-r19-memo-census1 (H9-tip bytes cross-check: mL9 32708 +
  tL9 79169 == matrix sizes EXACT).
  Wrote drops DROP-r19-matrix-1-matrix.md + DROP-r19-matrix-2-pgo.md
  (main tmp/hints/drops/) + bus msgs (announce, claim, hold,
  RELEASE, drop-notices) + heartbeats hb1-4. Inbox drained every turn.

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute x2 arms, PGO 5/19 adjudicated EXACT, oracle-gate
## green, R18-SHIP CONFIRM 1/1 + COGAIN 2/2 + HOLD 1/1 + UNMOVED 20/20)
