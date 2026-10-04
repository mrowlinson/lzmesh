# LANE-R24-MATRIX (Round 24: fresh ship-tip ranking + PGO reprice; SHIP-CONFIRM tL9d + HOLD reconfirm mL9e)

- Base: lanes/lane-4 @add6cd20d (R23 landed, tL9d D1P4+PGO SHIP +23.8 in tip). rev-parse match, drift 0.
- Branch: lanes/r24-matrix (worktree /Volumes/NVME/lzmesh-cleanroom/waves/wt-r24-matrix).
- No port/ behavior delta: port/src + include + tests untouched; port/ diff =
  air_matrix.sh EXPECT_SHA ONLY (add6cd20d, R23-land comment). enc/dec md5 unchanged
  (3fec8aa3/0dae2df4). No new bins (tip == R23 bytes, ship in tip).
- Tree pins R24: EXPECT_SHA add6cd20d43e3cde2a0479a169151df65743db33,
  enc md5 3fec8aa3274f901b1372be85936a77a2, dec md5 0dae2df417bd56d06dc30f94fa0ebd31.
- Jobs: air_matrix.sh submit (pid 26086) exit 0; PGO submit (pid 34135) exit 0.
  NO voids. Box MacBookAir.lan/27.0.1 ncpu=8 clang 21.0.0. quiet-wait try-0 pass
  both (matrix 1.11, pgo 1.18); post-rm calm, 0 bench jobs in ps.
  Slot claimed main tmp/CLAIM-air-slot.md + tmp/CLAIM-r24-matrix.md +
  tmp/air-slot-r24-matrix.md FIRST (idle verified 1.13, no jobs), dispatcher
  CONFIRM m1791123588 (holder matrix, idle first-hand 1.29, 60s+ gap scoped),
  held through all pulls, released after remote rm (RUN-STOP x2 + RELEASE
  m1791124583, claims rm). BUS-UP consumed + ANNOUNCE + claim-poll + RUN-START/STOP x2.
  Air FREE on release (no queued holder observed).
- Wall: matrix 619s on-box (14:20:08Z->14:30:27Z; quiet-wait + 60s cool-down +
  9x60s inter-run cooldowns); pgo 78s submit->end (14:34:34Z->14:35:52Z, no
  inter-run cooldown in run_gated --ab, same as R11-R24). Matrix-end->PGO-submit
  gap 247s (>60s floor respected).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1; run_gated.sh
  --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP x4 GATE.log.
  264 gate PASS matrix (240+24), 22 PGO (20+2). Raw-warmup dirs ABSENT after
  both (raw/ run1..run10 only). Local smoke (build-only, rc=0 warn 0,
  build-local.log kept) verified bins pre-submit.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R24 base, enc 3fec8aa3 + dec 0dae2df4 ship); CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0 (build-local.log);
  BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (on-box sha 1e627ce5 == R23); local recheck PASS two
  ways (local oracle run 1e627ce5 AND pulled oracle-now.bin == pinned cc1e7e4b
  AND local run == pinned cc1e7e4b; local 27.0.1/clang 21 == Air).
- quiet-wait try-0 pass (1.11); rc=0 EGATED=0; 264/264 cell-side gate PASS, 0
  non-zero rc; 10/10 runs rows=168/168 both sides; pin uniform taskpolicy-t0l0
  (load1 1.12-1.92);
  side order alternating 5x[port apple] + 5x[apple port]; void=0; 0 suspect
  flags in cmp-matrix.txt.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV datalines md5 5d68b09c ==
  R12-R23 EXACTLY (ship dec, tip-identical enc).
- On-box bytes-summary IDENT line missing again (BSD `paste -sd+` usage error,
  same cosmetic as R10-R23; local audit above authoritative).
- Recompute (tmp/matrix-r24/recompute24.py = R5/R7/R9-R23 verbatim, md5
  1c2551f3; checker pair tmp/r24scratch/r24_cmp_check.py +
  r24_uplift_exact.py, R23 copies md5 f02f4474/4ac4d6c9): row-audit 20/20x168 PASS; MATRIX EXACT-24/24
  + MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.18); enc_base ABSENT; build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (log byte-identical to R21/R22/R23, md5 2227c2df); PGO-IDENT 12/12;
  pgoab rc=0, 20/20 runs rows=168 (+2 warmup discarded), pin uniform, 0
  refusals; load1 flat 1.30. Verdicts 7 SEP (7 faster, 0 slower) / 17 OV.
  EXACT-24/24 values+verdicts AND uplifts-24/24 (shim symlinks in NVME
  waves/r24-matrix/pgo-shim, rm'd after).
- HEADLINE: R23 6 SEP + tL5d NEW + mL9e NEW - mL1e = 7 SEP. uplifts: tL1e +10.4 / tL5e +4.9
  / tL9e +4.0 / tL5d +8.4 (NEW) / tL9d +8.4 / mL5e +5.2 / mL9e +4.2 (NEW).
  0 slower = 15th straight 0-slower round.
- mL9e OV->SEP +4.2 after 5 OV rounds (112.92 (110.39-114.16) vs 117.70 (114.35-119.39)):
  sliver margin 0.19 (was exact-touch 114.47==114.47 std).
- tL5d OV->SEP +8.4 (was +6.2 near-miss; base hi 833.33 < opt lo 841.75, margin 8.42).
  ship-tip base lifts PGO leg.
- mL1e SEP->OV +4.6 (was +5.5 SEP; overlap 189.71>189.11 by 0.60, flip down on noise).
- tL9d SEP +8.4 (was +6.0; ship-tip base 825.08, PGO leg +2.4pts bigger).
- tL1d OV +4.7 (was +2.6, overlap). mL9d OV +7.7 (was +6.5, wide bands overlap). mL5d OV +10.8 (was
  +3.6, wide-band bounce, overlap). L0 PGO ~0 12th round (tL0e -1.0 / mL0e -2.7 OV). Zeros all +0.0 OV (L0d n=64/66);
  no quantized hops std-rig (drop-1 zL1e/zL5e +2.5/+2.4 OV hops).

## R23-SHIP-CONFIRM (tL9d) + R23-HOLD reconfirm (mL9e)

SHIP-CONFIRM = R24 PGO-stack arm (same artifact class D1P4+PGO, Air T0) median inside
R23 gate bnew band. HOLD-reconfirm = R24 tip-port median inside R23 tip-port band.

- text L9 dec (SHIP flagship): PGO arm 894.46 (850.34-929.37) vs gate 902.53
  (850.34-924.56). rel -0.9%, gap-share -0.5pp, median inside. CONFIRMED.
  opt lo 850.34 == gate opt lo EXACTLY.
- code leg (matrix arm): tip 818.33 (769.23-836.12) vs R23 tip 728.86
  (708.02-737.46). rel +12.3%, gap-share +5.8pp, SEP-faster (bands disjoint).
  Gap -52.8->-47.0 (#9->#10).
- mixed L9 enc (HOLD flagship): R24 111.51 (106.19-113.75) vs R23 tip 112.51
  (107.63-114.26). rel -0.9%, gap-share -0.3pp, median inside, bands overlap.
  RECONFIRM. banked 118.26 (114.62-119.96) above tip band: HOLD stands.
  Gap -62.1->-62.3 (#1->#1).
- L5-neutrality (load-bearing): tL5e -0.5% UNMOVED (105.62 vs 106.13, bands
  overlap); mL5e -0.1% UNMOVED; tL5d +13.3 SEP-faster; mL5d +12.0 OV-faster;
  PGO tL5e SEP +4.9 (no PGO regression). HELD, 6th round.
- enc 12/12 UNMOVED (all rels within -1.4%/+0.2%, medians inside, bands overlap).
- dec ship cells: tL5d +13.3 SEP / tL1d +10.9 SEP / mL9d +12.0 OV-wide /
  mL5d +12.0 OV-wide / mL1d +6.5 OV-wide / mL0d +2.0 OV / tL0d -0.5 UNMOVED
  (L0 raw, no huffman; consistent).

## Delta vs R23 (full table RANKING.md)

- Top-6 enc rank order IDENTICAL: mL9e -62.3 (#1, -0.2) / tL9e -61.2 (#2, +0.1) /
  mL5e -59.8 (#3, +0.2) / mL1e -59.4 (#4, +0.3) / tL1e -57.6 (#5, +0.0) /
  tL5e -57.0 (#6, -0.2).
- NOISE (disclosed, all Apple-side): text-L0-enc -5.0pp (apple +9.5%, port
  -1.4% UNMOVED); text-L0-dec -5.4pp (apple +9.5%, port -0.5% UNMOVED);
  zeros-L9-enc -4.8pp (apple +1.5%, port +0.0%, amplified by port-faster convention).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell (zeros L0 dec
  n=63/70 vs 64/70, same floor cell), same 19-Apple-faster / 4-port-faster
  split. Zero flips.
- PGO vs R23: SEP count 6 -> 7 (tL5d + mL9e NEW, mL1e out), 0 slower (15th straight).
  mL9e sliver margin 0.19; L0 PGO ~0 12th round.

## Drop-1 secondaries (R23-onward standard: std primary + drop-1 secondary)

- PGO drop-1: 10 SEP / 14 OV (std 7 + tL1d +4.7 + mL1e +4.6 + tL0e -1.2 SEP-slower).
  tL0e slower = PGO-inherited L0 lean (enc identical both arms) => flagged limitation
  per R23 land rule, NOT veto (std primary clean). tL9d drop-1 opt 902.53 == gate
  median EXACTLY.
- Matrix drop-1 uniformity: 0 flips (23/1 both ways).
- Memo plateau1(d) noted: drop-rep1 lifts PGO arms differentially (steeper climb ->
  bigger lift); pre-registered same-rule-both-arms, bar on PRIMARY. Unaffected.

## Bytes gates (gate arm 0 NEW + forensics arm documents pre-existing tip DIVs)

Gate semantics (R23 RESOLVED): gate = BASE-vs-TREE (tip CLI vs tip CLI here,
tree==tip), not oracle-vs-vehicle. Oracle-vs-tip DIVs pre-exist (enc unchanged).

- Gate arm (tip-vs-tip; tree==tip): HOLD 3008/0 + FRESH 3008/0 + FULL 12784/0
  + d77 57904/0, ALL PASS. 0 NEW. Filed canonical r24matrix-{hold,fresh,
  full,d77} (empty findings).
- Forensics arm (oracle-vs-tip, pre-existing DIV baseline): FULL 12784/0;
  HOLD 3008/3 (s1001 sparse e05+e09, s1002 period e01 — SAME 3 as R23);
  FRESH 3008/8 (all ENC_DIFF, ROUND/DETERM clean); d77 57904/90
  (all ENC_DIFF: L1 43 / L5 23 / L9 23 / L0 1 — SAME as R23). Filed as
  r24matrix-*-vsoracle.
- units x2: default 1076P/6XFAIL/6XPASS/0F/0S + scalar 1076/6/6/0/0, rc0 x2
  (port_cli built BEFORE make unit per standing note). Streams IDENTICAL
  (byte-identical after build-echo strip).
- smoke x2 (vs oracle): 1232/0 PASS default + 1232/0 PASS scalar (TRUE-scalar).
- -S: tip anchor recorded (no variant; enc delta 0 by construction). enc.o __text
  234360 (== R23); total 58590 insn; bl 1022 (== baseline);
  u37_parse 14572 / u37_build 2627 (== R23). dec.o (post-ship 0dae2df4):
  __text 21928 / insn 5482 / bl 40 (== tL9d record). Recipe: size -m (section
  __TEXT __text) + otool -tv insn-line count (^[0-9a-f]+ ) + bl count + per-fn
  insn spans. Layout-perturb gate: N/A (no ship claim).

## Comms + evidence

- Sent: ANNOUNCE + claim-poll + RUN-START/STOP x2 + RELEASE + 2 drop notices x2
  (dispatch + memo) + mL9 anchor reply (295.51, delivered+popped) + tL5d anchor
  FYI x2 (BOTH bounced home undelivered, dispatcher race; moot: tL5d consumes
  drops direct, pivot1 cites matrix-2). Received: BUS-UP + CONFIRM + 2 memo
  drop-FYIs (bodies via mailbox re-read after filtered-pop footgun, owned) +
  mL9 anchor Q (answered) + own-msg bounces (drained).
  Q/A 0/0 mine. Drops 2/2 (matrix-1 + matrix-2-pgo), mailbox + branch, both
  consumed by hunters (mL9 anchor Q answered from matrix-1; tL5d pivot1 triggered
  by matrix-2).
- Evidence on branch: tmp/matrix-r24/{RANKING.md, recompute24.py,
  recompute-out.txt, recompute-pgo-out.txt, cmp-matrix-drop1.txt, cmp-pgo-drop1.txt,
  build-local.log, oracle-local.bin, ev/ (pulled matrix-ev minus oracle_probe bin),
  pgo/{SUBMIT-CMD.txt, ev/ (minus n.bin/g.bin)}} +
  tmp/r24scratch/{r24_cmp_check.py, r24_uplift_exact.py} +
  tmp/hints/drops/DROP-r24-matrix-{1-matrix,2-pgo}.md + port/results/r24matrix-*/ + this LANE.
- pp conventions (R24 apple anchors): mL9e 295.51 / tL9e 226.55 / mL1e 457.88 /
  mL5e 348.19 / tL9d 1543.21. SHIP-CONFIRM: rel -0.9% + gap-share -0.5pp.
  HOLD: rel -0.9% + gap-share -0.3pp. Code leg: rel +12.3% + gap-share +5.8pp.
- Consumes: LANE-R23-MATRIX + LANE-R23-LAND + RANKING-R23 + DROP-r23-matrix-{1,2,3(+ADD1)}
  + LANE-R23-TL9D (gate 902.53 (850.34-924.56)) + LANE-R23-ML9 (banked 118.26 (114.62-119.96))
  + RULING-PGO-SHIP + DROP-r24-memo-{plateau1,deccensus-L5,pgoclose3}
  + DROP-r24-tL5d-{census1,prof1,stack1,verdict1,verdict2,pivot1}
  + DROP-r24-mL9-{prereg1,prereg2} (FYI, no matrix action).
