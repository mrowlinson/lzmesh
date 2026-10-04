# LANE-R23-MATRIX (Round 23: fresh R22-tip ranking + PGO reprice + extended-warmup standard; HOLD 1/1 + UNMOVED 23/23)

- Base: lanes/lane-4 @9a4c6fc0c (R22 landed, 0 ships, H9 tip). rev-parse match, drift 0.
- Branch: lanes/r23-matrix (worktree /Volumes/NVME/lzmesh-cleanroom/waves/wt-r23-matrix).
  Footgun owned + repaired: duplicate `git worktree add` (parent had pre-created) wiped
  index + deleted 36k tmp/ files from disk, left index.lock. Holder-dead verified, stale
  lock rm'd, index reset, 36k files restored from HEAD, status 0 diff before any work.
- No port/ behavior delta: port/src + include + tests untouched; port/ diff =
  air_matrix.sh EXPECT_SHA ONLY (9a4c6fc0c, R22-land comment) + droprep1.py (NEW,
  additive analysis tool, default path untouched). enc/dec md5 unchanged
  (3fec8aa3/db4ae6b7). No new bins (tip == R22 bytes, H9 in tip).
- Tree pins R23: EXPECT_SHA 9a4c6fc0c954b6bce79498241cc945ce62f56d09,
  enc md5 3fec8aa3274f901b1372be85936a77a2, dec md5 db4ae6b77fd721301a7c46c4cb677a2c.
- Jobs: air_matrix.sh submit (pid 14150) exit 0; PGO submit (pid 22183) exit 0.
  NO voids. Box MacBookAir.lan/27.0.1 ncpu=8 clang 21.0.0. quiet-wait try-0 pass
  both (matrix 1.30, pgo 1.19); post-rm calm, 0 bench jobs in ps.
  Slot claimed main tmp/CLAIM-air-slot.md + tmp/CLAIM-r23-matrix.md +
  tmp/air-slot-r23-matrix.md FIRST (idle verified 1.24, no jobs), dispatcher
  CONFIRM m1791107578 (holder matrix, no cool-down owed first claim), held
  through all pulls, released after remote rm (RUN-STOP+RELEASE m1791108661,
  claims rm). BUS-UP consumed + ANNOUNCE m1791107525 + claim-poll m1791107566 +
  RUN-START/STOP x2. Air FREE for mL9 (queued behind, claimed after).
- Wall: matrix 619s on-box (09:53:04Z->10:03:23Z; quiet-wait + 60s cool-down +
  9x60s inter-run cooldowns); pgo 78s submit->end (10:06:51Z->10:08:09Z, no
  inter-run cooldown in run_gated --ab, same as R11-R22). Matrix-end->PGO-submit
  gap >180s (>60s floor respected).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1; run_gated.sh
  --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP x4 GATE.log.
  264 gate PASS matrix (240+24), 22 PGO (20+2). Raw-warmup dirs ABSENT after
  both (raw/ run1..run10 only). Local smoke (build-only, rc=0 warn 0,
  build-local.log kept) verified bins pre-submit.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R23 base, enc 3fec8aa3 H9); CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0 (build-local.log);
  BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (on-box sha 1e627ce5 == R22); local recheck PASS two
  ways (local oracle run 1e627ce5 AND pulled oracle-now.bin == pinned cc1e7e4b
  AND local run == pinned cc1e7e4b).
- quiet-wait try-0 pass (1.30); rc=0 EGATED=0; 264/264 cell-side gate PASS, 0
  non-zero rc; 10/10 runs rows=168/168 both sides; pin uniform taskpolicy-t0l0;
  side order alternating 5x[port apple] + 5x[apple port]; void=0; 0 suspect
  flags in cmp-matrix.txt.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV datalines md5 5d68b09c ==
  R12-R22 EXACTLY (0 ships, tip-identical).
- On-box bytes-summary IDENT line missing again (BSD `paste -sd+` usage error,
  same cosmetic as R10-R22; local audit above authoritative).
- Recompute (tmp/matrix-r23/recompute23.py = R5/R7/R9-R22 verbatim, md5
  1c2551f3; checker pair tmp/r23scratch/r23_cmp_check.py +
  r23_uplift_exact.py, R22 copies): row-audit 20/20x168 PASS; MATRIX EXACT-24/24
  + MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.19); enc_base ABSENT; build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (log byte-identical to R21/R22, md5 2227c2df); PGO-IDENT 12/12;
  pgoab rc=0, 20/20 runs rows=168 (+2 warmup discarded), pin uniform, 0
  refusals; load1 flat 1.08-1.16. Verdicts 6 SEP (6 faster, 0 slower) / 18 OV.
  EXACT-24/24 values+verdicts AND uplifts-24/24 (shim symlinks in NVME
  waves/r23-matrix/pgo-shim, rm'd after).
- HEADLINE: 5 same SEP cells as R22 + tL9d NEW (+6.0). uplifts: tL1e +10.6/-0.1
  / tL5e +4.3/+0.2 / tL9e +4.0/+0.0 / mL1e +5.5/+0.2 / mL5e +5.8/+0.1.
  0 slower = 14th straight 0-slower round.
- tL9d OV->SEP +6.0: exact-touch sliver RESOLVED by separation (base hi 737.68
  < opt lo 739.64, margin 1.96; was 739.64==739.64 x3 rounds).
- mL9e OV +4.3 5th round (113.28 (110.32-114.47) vs 118.15 (114.47-119.74)):
  touch MIGRATED here (opt lo == base hi 114.47), suspect-base:run1.tsv.
  median +4.3 up from +3.7 (round delta rel +0.6pts / gap-share +0.2pp).
- tL5d OV +6.2 (bands overlap 733.14<735.29, 3rd near-miss). mL9d OV +6.5 (was
  +7.0, wide bands overlap). mL5d OV +3.6 (was +5.3, wide-band bounce). L0 PGO
  ~0 11th round (tL0e -1.0 / mL0e -2.8 OV). Zeros all +0.0 OV (L0d n=64/65);
  no quantized hops this round.

## R22-HOLD RECONFIRM 1/1 + UNMOVED 23/23

R22 shipped 0 (tL9 V3 HOLD banked, NOT merged; mL9 no-vehicle, NOTHING banked).
RECONFIRM = R23 tip-port median inside R22 tip-port band (tip == bytes
3fec8aa3, expect ~0% rel). UNMOVED = band overlap.

- text L9 enc (HOLD flagship): R23 87.90 (85.83-88.25) vs R22 tip 87.89
  (86.58-88.19). rel +0.0%, gap-share +0.0pp, median inside, bands overlap.
  RECONFIRM. Gap -61.3->-61.3 (#2->#2).
- L5-neutrality (load-bearing): tL5e -0.1% UNMOVED (106.13 vs 106.16, bands
  overlap); mL5d -1.7% UNMOVED (wide band, overlap); PGO tL5e SEP +4.3 (no PGO
  regression). H9 L5-neutral CONFIRMed on fresh tip, 5th round.
- Std: 23/23 UNMOVED, all rels within -1.7%/+2.2%. Loudest: text-L0-enc +2.2%
  (port-side, overlap) / mixed-L5-dec -1.7% (wide-band noise, overlap). n=70
  cross-run agreement = tip stable, no drift.

## Delta vs R22 (full table RANKING.md)

- Top-7 rank order IDENTICAL: mL9e -62.1 (#1, +0.1) / tL9e -61.3 (#2, +0.0) /
  mL5e -60.0 (#3, -0.2) / mL1e -59.7 (#4, -0.1) / tL1e -57.6 (#5, +0.1) /
  tL5e -56.8 (#6, +0.0) / mL1d -55.3 (#7, +0.0).
- NOISE (disclosed, all Apple-side): text-L0-enc +3.6pp (apple -5.1%, port
  +2.2% UNMOVED); text-L0-dec +3.3pp (apple -5.2%, port +0.3%); zeros-L0-enc
  +2.4pp (apple -3.1%, port +0.0%); zeros-L9-enc +4.8pp (apple -1.4%, port
  +0.0%, amplified by port-faster convention); mixed-L5-dec -0.9pp (port -1.7%
  wide-band noise UNMOVED, apple +0.0%). Rank swaps #10/#11 + #13-15 shuffle
  (3-way -46.9 tie).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell (zeros L0 dec
  n=64/70 vs 65/70, same floor cell), same 19-Apple-faster / 4-port-faster
  split. Zero flips.
- PGO vs R22: SEP count 5 -> 6 (tL9d resolved), 0 slower (14th straight).
  mL9e OV 5th round (+4.3 exact-touch); L0 PGO ~0 11th round.

## Methodology (Mission B: extended-warmup standard ADOPTED + first applied)

- Rule (DROP-r23-matrix-3-methodology, PRE-REGISTERED before PGO submit,
  acked): discard first timed rep per cell per run, uniform, all cells/sides/
  rigs, n=70>60. Filed R21/R22 verdicts STAND (retro opposed); standard-rig
  numbers stay alongside every re-derivation. R23-onward standard IN EFFECT.
- Mechanism (memo climb1 + repclimb1/2): rep1-cold REAL (fresh heap + cold
  lines); hides NO code term (malloc/pages DEAD, heap-reuse partial, residual
  open); bias-check 12/12 (memo Q2 FORMAL); fixed-cost-over-rep gradient.
- Implementation: port/bench/droprep1.py (order/header-preserving filter,
  provenance trailer; cmp.py verbatim untouched). bench.c + abench.c row order
  verified first-hand (reps sequential per cell, both sides). drop=0 proven
  analysis-IDENTICAL (cmp byte-equal). R21 replication EXACT (mL9e +4.4 margin
  1.15, 8/16) + R22 replication EXACT (mL9e +3.8 margin 1.81, 8/16).
  Independently verified EXACT by mL9 (gates1) + adopted for their n=35 gate.
- First prospective application (ADD1, R23 PGO fresh re-run): 8 SEP / 16 OV /
  0 slower. mL9e OV->SEP flip 3/3 rounds (+4.1%, 113.58 (112.30-114.47) vs
  118.26 (116.81-119.85), margin 2.34 > 1.15/1.81). Same 8 cells as R21/R22
  drop-1. Medians barely move (narrowing not gaming) 3/3. 1 suspect flag
  (tL0e suspect-base:run2, OV noise cell, disclosed).
- Scale (both pp, R23 apple 296.91): drop-1 leg rel +4.1pts / gap-share ~+1.6pp.
- Matrix uniformity: drop-1 over matrix TSVs = 23/1, ZERO flips. Rule is
  PGO-deciding, matrix-neutral.
- Live verification (mL9 gate1, 4th dataset): drop-1 flips mL9e SEP with
  margin 0.15->2.98; memo falsifier NOT tripped (std>drop-1 shifts +0.36/
  +0.34, same direction, narrowing not gaming). Prospective procedure
  VERIFIED live. mL0e drop-1 SEP-slower flag noted for land (L0/reversed-
  gradient interaction; moot for this HOLD).
- Limitation (memo ANSWER-r23-mL9-1): mL9d still drifts at rep7 under load —
  report on dec-heavy gates.

## Bytes gates (gate arm 0 NEW + forensics arm documents pre-existing tip DIVs)

Gate semantics (mL9 RESOLVED m1791110518): gate = BASE-vs-TREE (tip CLI vs
vehicle CLI), not oracle-vs-vehicle. Oracle-vs-tip DIVs pre-exist (tip
unchanged). R22 ran LOCAL (NVME paths in LANE-R22-ML9 s5) — no env delta;
my initial Q mis-framed (env theory WITHDRAWN).

- Gate arm (tip-vs-tip; tree==tip): HOLD 3008/0 + FRESH 3008/0 + FULL 12784/0
  + d77 57904/0, ALL PASS. 0 NEW. Filed canonical r23matrix-{hold,fresh,
  full,d77} (empty findings).
- Control (tip-vs-M23 HOLD, base-vs-tree): 3008/0 PASS. M23==tip on all cells
  incl the 3 oracle-DIV cells (same divergent bytes both sides). Crisp 0-NEW.
- Forensics arm (oracle-vs-tip, pre-existing DIV baseline): FULL 12784/0;
  HOLD 3008/3 (s1001 sparse e05+e09, s1002 period e01 — mL9 confirms SAME 3
  in their M23 oracle-run); FRESH 3008/8 (all ENC_DIFF, ROUND/DETERM clean);
  d77 57904/90 (all ENC_DIFF: L1 43 / L5 23 / L9 23 / L0 1). Filed as
  r23matrix-*-vsoracle. Vectors kept (NVME).
- units x2: default 1076P/6XFAIL/6XPASS/0F/0S + scalar 1076/6/6/0/0, rc0 x2
  (port_cli built BEFORE make unit per standing note). Streams IDENTICAL
  (1 build-echo line only).
- smoke x2 (vs oracle): 1232/0 PASS default + 1232/0 PASS scalar (TRUE-scalar).
- d77 forensics first attempt CRASHED (my footgun: rm'd oracle_local mid-run
  during evidence org; FileNotFoundError, not a verdict). Reran with
  NVME-stable oracle: 57904/90 (above).
- -S: tip anchor recorded (no variant; delta 0 by construction). enc.o __text
  234360 (== mL9 tip baseline); total 58590 insn; bl 1022 (== baseline);
  u37_parse 14572 / u37_build 2627. Layout-perturb gate: N/A (no ship claim).

## Comms + evidence

- Sent: ANNOUNCE + claim-poll + RUN-START/STOP x2 + RELEASE + 4 drop notices +
  anchors-to-mL9 + battery-Q-to-mL9 + battery-followup + resolution-ack.
  Received: BUS-UP + CONFIRM + mL9 resolution (gate=base-vs-tree) + 7 relayed
  FYIs (2 bodies lost to truncated reads early, both confirmed no-action;
  never again). Q/A 0/0 mine. Drops 4/4 (matrix-1 + matrix-2-pgo +
  methodology + methodology-ADD1), all acked sub-1s.
- Evidence on branch: tmp/matrix-r23/{RANKING.md, recompute23.py,
  recompute-out.txt, recompute-pgo-out.txt, build-local.log, oracle-local.bin,
  ev/ (pulled matrix-ev minus oracle_probe bin), pgo/{SUBMIT-CMD.txt, ev/}} +
  tmp/r23scratch/{r23_cmp_check.py, r23_uplift_exact.py} +
  tmp/hints/drops/DROP-r23-matrix-{1-matrix,2-pgo,3-methodology,
  3-methodology-ADD1}.md + port/results/r23matrix-*/ (pending) + this LANE.
- pp conventions (R23 apple anchors): mL9e 296.91 / tL9e 226.86 / mL1e 461.25 /
  mL5e 350.63. Consumers this wave: mL9 pre1/pre2/gate1 + tL9d verdict1 (tL9d
  apple 1543.21 cited for +23.8/+11.3 ship math).
- Evidence: port/results/r23matrix-{hold,fresh,full,d77} (gate 0s) +
  r23matrix-*-vsoracle (forensics) + r23matrix-{hold-m23ctrl,hold-tipvsm23}
  (controls) + r23matrix-smoke{,-scalar} (1232/0 x2 vs oracle).
