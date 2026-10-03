# LANE-R17-MATRIX (Round 17: fresh tip ranking + PGO re-measure; R16-HOLD 2/2 + UNMOVED 22/22)

- Base: lanes/lane-4 @5ec2d5d4d (R16 landed, no ship). rev-parse match, drift 0.
- Branch: lanes/r17-matrix (worktree /Volumes/NVME/lzmesh-cleanroom/waves/wt-r17-matrix).
  No port/ behavior delta: port/src + include + tests untouched; port/ diff =
  air_matrix.sh EXPECT_SHA pin ONLY (5ec2d5d4d, comment). enc/dec md5 unchanged
  (c5ed7082/db4ae6b7). No new bins (no exactcap round: tip == R16 bytes,
  re-confirm via R16 tip bands).
- Tree pins R17: EXPECT_SHA 5ec2d5d4d40b23eb17c1b44bb81ccda0d0ae7957,
  enc md5 c5ed708277472b8968aaa2ceb614a942, dec md5 db4ae6b77fd721301a7c46c4cb677a2c.
- Jobs: air_matrix.sh submit (pid 52952) exit 0; PGO submit (pid
  60985) exit 0. NO voids. Box MacBookAir.lan/27.0.1 ncpu=8
  clang 21.0.0. try-0 loads 1.21/1.89; matrix TSV-header load
  range 1.03-1.58, pgo end 1.58; post-rm 1.23 calm with no
  foreign compute (ps top = launchd/sysmond + sshd probes,
  no bench/air jobs; bz procs absent).
  A/B interleaved immunizes drift anyway.
  Slot claimed main tmp/CLAIM-air-slot.md + tmp/CLAIM-r17-
  matrix.md + tmp/air-slot-r17-matrix.md FIRST (idle
  verified 1.23, no jobs), dispatcher CONFIRM m1791010652
  (holder matrix>mL9>tL9), held through all pulls, released after remote rm +
  commit. BUS-UP read+acked (m1791010588-26073-e0fa, lat 4.5s).
  SLOT-OK x2, flat loads throughout.
- Wall: matrix 618s (06:57:36Z->07:07:54Z; quiet-wait + 60s
  cool-down + 9x60s inter-run cooldowns); pgo 78s
  (07:10:46Z->07:12:04Z, no inter-run cooldown in run_gated
  --ab, same as R11-R16).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1;
  run_gated.sh --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP
  x4 GATE.log. 264 gate PASS matrix (240+24), 22 PGO (20+2).
  Raw-warmup dirs ABSENT after both. Local smoke (build-only,
  rc=0 warn 0, build-local.log kept) verified bins pre-submit.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R17 base, enc/dec unchanged);
  CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0
  (build-local.log); BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS; local
  recheck oracle-now.bin == oracle-air.pinned PASS (md5
  cc1e7e4b == R5/R7/R9-R16).
- quiet-wait try-0 pass; rc=0 EGATED=0; 264/264 cell-side gate
  PASS, 0 non-zero rc; 10/10 runs rows=168/168 both sides; pin
  uniform taskpolicy-t0l0; side order 5x[port apple] +
  5x[apple port]; void=0.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV datalines
  md5 5d68b09c == R12-R16 EXACTLY (tip byte-identical, R16
  shipped nothing).
- On-box bytes-summary IDENT line missing again (BSD `paste
  -sd+` usage error, same cosmetic as R10-R16; local audit
  above authoritative).
- Recompute (tmp/matrix-r17/recompute17.py = R5/R7/R9-R16
  verbatim, md5 1c2551f3; checker pair worktree-tmp copies
  r17_cmp_check.py + r17_uplift_exact.py, repo-tmp per scratch
  rule): row-audit 20/20x168 PASS; MATRIX EXACT-24/24 +
  MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.89); build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (profile-data text byte-identical to R16, same
  as R4/R7/R9-R16); PGO-IDENT 12/12; pgoab rc=0, 20/20
  runs rows=168 (+2 warmup discarded), pin uniform, 0 refusals;
  load1 flat. Verdicts 6 SEP (6 faster, 0 slower) /
  18 OV. EXACT-24/24 values+verdicts AND uplifts-24/24 (shim
  symlinks in NVME waves/r17-matrix/pgo-shim, rm'd after).
- HEADLINE: same 6 SEP cells as R16, zero flips (8th straight
  0-slower round), uplifts repriced noise only (no ship):
  tL1e +7.2->+7.5 / tL5e +2.7->+2.6 / tL9e +3.0->+2.8 /
  mL1e +8.9->+8.6 / mL5e +6.8->+6.5 / mL9e +5.2->+4.9
  (all within +/-0.3).
  L0 PGO ~0 again (tL0e -1.2 / mL0e -4.7 OV; static diet only, 5th
  round). tL9d sliver persists OV (+6.4 -> +4.9, bands overlap
  737.46<739.64, no exact touch this round; watch R18). tL5d OV
  (+5.5 -> +6.2). Zeros L0 dec n=66/65 (ns==0 drops both sides,
  same floor cell OV).

## R16-HOLD re-confirm: UNCHANGED x2 + UNMOVED x22

R16 shipped nothing (mL9/tL9 both HOLD no-op YF-MEMSET asm-KILLED):
no CONFIRM section. UNCHANGED = R17 tip-port band overlaps R16
tip-port band (UNMOVED rule: HOLD cells are untouched paths;
median-inside alongside). UNMOVED = band overlap (HOLD cells excluded).

- mixed-L9-enc (HOLD): R17 105.09 (100.32-106.03) vs R16 tip
  104.82 (100.39-105.93). rel +0.3%, overlap, median inside.
  UNCHANGED.
- text-L9-enc (HOLD): R17 82.41 (80.98-82.75) vs R16 tip
  82.48 (81.08-82.84). rel -0.1%, overlap, median inside.
  UNCHANGED.
- Std: 22/22 UNMOVED. Loudest rels: zeros-L5-enc +5.0%
  (quantized 2976->3125 median hop, bands overlap) /
  mixed-L9-dec +1.0% / text-L0-dec +1.3% (wide-band noise,
  overlap) / mixed-L0-enc -0.5%. Rest within +/-0.5%.
  n=70-vs-n=70 cross-run agreement = tip stable, no drift.

## Delta vs R16 (full table RANKING.md)

- Top-5 same cells, tie-break swap only: mL9e -64.7->-64.6
  (#1->#1, +0.1) / tL9e -63.7->-63.6 (#2->#2, +0.1) /
  mL5e -62.1->-62.3 (#4->#3, -0.2 noise) / mL1e -62.3->-62.3
  (#3->#4, +0.0 tie) / tL1e -57.1->-57.2 (#5->#5, -0.1).
  tL5e -56.7->-56.7 (#6->#6, +0.0).
- NO ship moves (nothing shipped). All top-10 deltas within
  +/-0.2pp = pure cross-run noise.
- NOISE (same classes as R16, disclosed): text-L0-dec +3.1pp
  (apple 2294 vs 2202 drift, wide bands 1984-2475; port
  1263->1279 stable); zeros-L9-enc -4.8pp (apple 919 vs 933
  drift, tiny-denominator leverage); zeros-L5-enc +2.9pp
  (port median hop 2976->3125, quantized); text-L0-enc -1.3pp
  (apple 935 vs 958 drift, wide bands).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell
  (zeros L0 dec n=63/70 vs R16 65/70, same floor cell),
  same 19-Apple-faster / 4-port-faster split. Zero flips.
- PGO vs R16: SEP count 6 -> 6, same cells, 0 slower (8th
  straight round). All uplifts within +/-0.3 (noise). tL9d sliver
  persists OV without exact touch; L0 PGO ~0 5th round.

## Reading (R17 territories)

- Top-5 MiB/s (MB/s, gap): mixed L9 enc (105.09/110.19,
  -64.6) / text L9 enc (82.41/86.41, -63.6) / mixed L5 enc
  (132.35/138.78, -62.3) / mixed L1 enc (174.09/182.55,
  -62.3) / text L1 enc (139.04/145.79, -57.2).
  Decode frontier = mixed L1 (-55.3, #7). Enc still owns the
  deficit list (7th round).
- Real enc (text/mixed L9/L5/L1): port 82-174 vs Apple
  227-461 (-57% to -65%, SEPARATED). L0s: mixed
  400 vs 862 (-53.6%), text 483 vs 958 (-49.6%, noisy).
  Decode residual std: text -47/-53%, mixed -46/-55%.
- PGO: enc gains stable on unmoved tip (tL1e +7.5 / tL5e +2.6 /
  tL9e +2.8 / mL1e +8.6 / mL5e +6.5 / mL9e +4.9 SEP).
  PGO-stack (+7.5 tL1e) still a closer. mL0e PGO -4.7 OV
  (no L0 PGO headroom at all, confirmed 5th round).

## Evidence

- tmp/matrix-r17/ev/ (job log, build logs, cmp-matrix.txt,
  matrix/{port,apple,bytes} run TSVs, MATRIX.log, GATE.log,
  raw/ audit trail, oracle-now.bin; oracle_probe binary
  excluded) + tmp/matrix-r17/pgo/ (SUBMIT-CMD.txt, job-pgo.log,
  build logs, pgobytes17.txt, cmp-pgo.txt, gated-pgoab/
  bbase+bnew TSVs; n.bin/g.bin scratch excluded) +
  tmp/matrix-r17/build-local.log (local rebuild rc=0 warn 0).
- tmp/matrix-r17/recompute17.py (= R5/R7/R9-R16
  1c2551f3) + recompute-out.txt + recompute-pgo-out.txt +
  RANKING.md (generated by worktree-tmp r17_ranking.py, parsed
  not transcribed; rank order = recompute native; R16 refs
  parsed from R16 RANKING.md + recompute-out; PGO uplift strings
  from filed cmp-pgo.txt).
- Pull-complete: local ev 767 + pgo 47 files, shape-identical
  to R16 (767+47); completeness proven by row-audits
  (20/20x168 + 20/20x168), gate counts (264/22), EXACT x4.
  Remote matrix-ev/ + pgo-ev/ + port/build-pgo/ surgical-rm
  after pull. No ENOSPC/EMFILE events.
- Checkers as worktree-tmp copies (tmp/r17scratch/, committed
  scratch, repo-tmp per scratch rule) + r17_ranking.py
  (section-set adapted: 2-HOLD + 22-UNMOVED, no CONFIRM) +
  ranking self-test log (self-test vs R16 data: table-1 24/24
  + PGO block 24/24 byte-identical pre-run).
- lzpack paths NOT checked out (matrix runs no
  xctrace: easy-ssh timing only, nothing packed). Branch keeps
  pins-only + evidence shape.
- Q/A: none filed (0 cells blocked; answers/ re-checked before
  finalizing, nothing pending for matrix).
- Bus: BUS-UP read+acked (m1791010588-26073-e0fa, lat 4.5s;
  serial matrix>mL9>tL9 per CONFIRM m1791010652); consumed
  DROP-r17-tL9-shape1 (tL9e HOLD-expected). Wrote drops
  DROP-r17-matrix-1-matrix.md + DROP-r17-matrix-2-pgo.md
  (main tmp/hints/drops/) + 4 bus msgs (announce/intent,
  hold x2, RELEASE) + heartbeats. Inbox drained every turn
  (exit 2 = empty).

## Verdict: RANKED (24/24 SEP/OV adjudicated, EXACT cmp
## recompute x2 arms, PGO 6/18 adjudicated EXACT, oracle-gate
## green, R16-HOLD 2/2 + UNMOVED 22/22)
