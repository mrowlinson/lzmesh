# LANE-R25-MATRIX (Round 25: fresh ship-tip ranking + PGO reprice; SHIP-CONFIRM tL5d + HOLD reconfirm B1P2/mL9e)

- Base: lanes/lane-4 @7b4e78291 (R24 landed, tL5d pure-PGO SHIP +8.2 in tip). rev-parse match, drift 0.
- Branch: lanes/r25-matrix (worktree /Volumes/NVME/lzmesh-cleanroom/waves/wt-r25-matrix).
- No port/ behavior delta: port/src + include + tests untouched; port/ diff =
  air_matrix.sh EXPECT_SHA ONLY (7b4e78291, R24-land comment) + results r25matrix-*.
  enc/dec md5 unchanged (3fec8aa3/0dae2df4). No new bins (tip == R24 bytes, ship in tip).
- Tree pins R25: EXPECT_SHA 7b4e782912a6869871158107e5242c8df2857c7a,
  enc md5 3fec8aa3274f901b1372be85936a77a2, dec md5 0dae2df417bd56d06dc30f94fa0ebd31.
- Jobs: air_matrix.sh submit (pid 38717) exit 0; PGO submit (pid 46949) exit 0.
  NO voids. Box MacBookAir.lan/27.0.1 ncpu=8 clang 21.0.0. quiet-wait try-0 pass
  both (matrix 1.11, pgo 1.16); post-rm calm 1.06, 0 bench jobs in ps.
  Slot: queued SECOND (tL5d NEXT, still local hb1, no GO); dispatcher rule
  "first GO takes first slot". GO resent to r25-dispatch agent lane after 2
  own-bounces (daemon-lane + subject-tag footguns, owned). CONFIRM m1791142643
  (dispatcher idle first-hand 1.10/0 jobs); idle re-verified 1.13/0 jobs;
  3 claims filed atomically at CONFIRM-time; held through all pulls;
  released after remote rm (RUN-STOP x2 + RELEASE m1791143916, dispatcher
  VERIFIED m1791143934, claims rm). BUS-UP consumed + ANNOUNCE + claim-poll +
  GO + RUN-START/STOP x2. Air FREE on release (tL5d prereg1 filed, mL9 third).
- Wall: matrix 619s on-box (19:37:53Z->19:48:12Z; quiet-wait + 60s cool-down +
  9x60s inter-run cooldowns); pgo 78s submit->end (19:53:14Z->19:54:32Z, no
  inter-run cooldown in run_gated --ab, same as R11-R25). Matrix-end->PGO-submit
  gap 302s (>60s floor respected, dispatcher-verified first-hand).

## WARMUP (R10+ gate protocol, kept + logged)

- Same recipe: matrix_gated.sh full discarded pass before run 1; run_gated.sh
  --ab discarded base+new pair before run 1.
- Proof: WARMUP x24 GATE.log + x2 MATRIX.log matrix; PGO WARMUP x4 GATE.log.
  264 gate PASS matrix (240+24), 22 PGO (20+2). Raw-warmup dirs ABSENT after
  both (raw/ run1..run10 only). Local smoke (build-only, rc=0 warn 0,
  build-local.log kept) verified bins pre-submit.

## Gates matrix (all PASS)

- SLOT-OK; TREE-PIN-OK (R25 base, enc 3fec8aa3 + dec 0dae2df4 ship); CORPUS-PIN-OK.
- BUILD-MATRIX-OK rc=0 warnings=0; local rebuild same rc=0/0 (build-local.log);
  BUILD-ORACLE-OK.
- ORACLE-GATE-24/24-PASS (on-box sha 1e627ce5 == R23/R24); local recheck PASS two
  ways (local oracle run 1e627ce5 AND pulled oracle-now.bin == pinned cc1e7e4b
  AND local run == pinned cc1e7e4b; local 27.0.1/clang 21 == Air).
- quiet-wait try-0 pass (1.11); rc=0 EGATED=0; 264/264 cell-side gate PASS, 0
  non-zero rc; 10/10 runs rows=168/168 both sides; pin uniform taskpolicy-t0l0
  (load1 1.15-2.44);
  side order alternating 5x[port apple] + 5x[apple port]; void=0; 0 suspect
  flags in cmp-matrix.txt.
- Bytes IDENT=9 DIV=3 X-OK=12 XB=0 ALL 10 runs; DIV datalines md5 5d68b09c ==
  R12-R24 EXACTLY (ship dec, tip-identical enc).
- On-box bytes-summary IDENT line missing again (BSD `paste -sd+` usage error,
  same cosmetic as R10-R24; local audit above authoritative).
- Recompute (tmp/matrix-r25/recompute25.py = R5/R7/R9-R24 verbatim, md5
  1c2551f3; checker pair tmp/r25scratch/r24_cmp_check.py +
  r24_uplift_exact.py, R24 copies md5 f02f4474/4ac4d6c9): row-audit 20/20x168 PASS; MATRIX EXACT-24/24
  + MATRIX-UPLIFT EXACT-24/24 (no shim needed, native layout).

## Gates PGO (single run, all PASS, no voids)

- try-0 pass (load1=1.16); enc_base ABSENT; build-port rc=0 warn 0; build-pgo
  rc=0 warn 2 (log byte-identical to R21-R24, md5 2227c2df); PGO-IDENT 12/12;
  pgoab rc=0, 20/20 runs rows=168 (+2 warmup discarded), pin uniform, 0
  refusals; load1 flat 1.31-1.34. Verdicts 6 SEP (6 faster, 0 slower) / 18 OV.
  EXACT-24/24 values+verdicts AND uplifts-24/24 (shim symlinks in NVME
  waves/r25-matrix/pgo-shim, rm'd after).
- HEADLINE: R24 7 SEP - mL9e = 6 SEP. uplifts: tL1e +10.3 / tL5e +4.7
  / tL9e +4.1 / tL5d +8.4 / tL9d +8.4 / mL5e +5.4.
  0 slower = 16th straight 0-slower round.
- mL9e SEP->OV +4.2 (was +4.2 SEP sliver): base hi 114.18 > opt lo 114.14,
  overlap 0.04, suspect-opt:run2 (dropping opt run2 separates; single-run low
  tail; run7 min 105.40 deepest). noise mirror of R24 flip-up on 0.19 sliver.
  verdict OV stands on primary.
- tL5d SEP +8.4 EXACT (margin 10.98, was 8.42). tL9d SEP +8.4 (was +8.4;
  base 826.45, opt 896.06).
- mL1e OV +4.3 (was +4.6 OV). tL1d OV +4.0 (was +4.7). mL9d OV +7.7 (same).
  mL5d OV +8.6 (was +10.8, wide-band settle). L0 PGO ~0 13th round (tL0e -1.2 /
  mL0e -2.5 OV). zL0d n=65/66 floor; zL9e +2.5 OV std-rig hop (quantized,
  was +0.0; verdict OV unaffected).

## R24-SHIP-CONFIRM (tL5d) + R24-HOLD reconfirm (B1P2 + mL9e)

SHIP-CONFIRM = R25 PGO-stack arm (same artifact class pure-T0-PGO, Air T0) median inside
R24 gate bnew band. HOLD-reconfirm = R25 tip-port median inside R24 tip-port band.

- text L5 dec (SHIP flagship): PGO arm 897.67 (844.31-922.85) vs gate 896.06
  (842.89-924.56). rel +0.2%, gap-share +0.1pp, median inside. CONFIRMED.
- B1P2 HOLD: tip 825.08 (798.72-833.33) vs R24 tip 823.73
  (798.47-833.33). rel +0.2%, gap-share +0.1pp, UNMOVED (bands overlap, zero
  src delta). banked stack 877.19 (814.33-896.06, +6.3 OV n=35) still above
  tip band (877.19 > 833.33): HOLD stands, code unmerged.
- mixed L9 enc (mL9 HOLD flagship): R25 112.01 (107.28-113.96) vs R24 tip 111.51
  (106.19-113.75). rel +0.4%, gap-share +0.2pp, median inside, bands overlap.
  RECONFIRM. banked V0-warmed 119.05 (118.14-119.86, warmed rig n=14) above
  tip band: HOLD stands. Gap -62.3->-62.3 (#1->#1).
- L5-neutrality (load-bearing): tL5e +0.1% UNMOVED; mL5e +0.2% UNMOVED;
  tL5d +0.2% UNMOVED; mL5d +0.0% UNMOVED; PGO tL5e SEP +4.7 / mL5e SEP +5.4 /
  tL5d SEP +8.4 / mL5d OV +8.6 (no PGO regression). HELD, 7th round.
- tip stability: 24/24 UNMOVED (all rels within -0.2%/+2.3%, medians inside,
  bands overlap). tL9d median 818.33 EXACT same as R24.

## Delta vs R24 (full table RANKING.md)

- Top-6 enc rank order IDENTICAL: mL9e -62.3 (#1, +0.0) / tL9e -61.2 (#2, -0.0) /
  mL5e -59.7 (#3, +0.1) / mL1e -59.3 (#4, +0.1) / tL1e -57.6 (#5, -0.0) /
  tL5e -57.0 (#6, +0.0).
- NOISE (disclosed, all Apple-side): text-L0-enc +4.7pp (apple -7.7%, port
  +1.7% UNMOVED); text-L0-dec +5.4pp (apple -8.9%, port +0.3% UNMOVED);
  zeros-L9-enc +4.8pp (apple -1.4%, port +0.0%, amplified by port-faster
  convention, mirror of R24 -4.8pp); zeros-L5-enc +2.3pp (apple median
  quantized 5208.33->5008.01, port identical).
- Verdict pattern identical: 23 SEP / 1 OV, same OV cell (zeros L0 dec
  n=64/70 both rounds), same 19-Apple-faster / 4-port-faster
  split. Zero flips.
- PGO vs R24: SEP count 7 -> 6 (mL9e out on 0.04 noise), 0 slower (16th straight).
  mL9e suspect-opt:run2 tail-driven; L0 PGO ~0 13th round.

## Drop-1 secondaries (R23-onward standard: std primary + drop-1 secondary)

- PGO drop-1: 10 SEP / 14 OV (std 6 + tL1d +5.2 + mL1e +4.4 + mL9e +4.3 + tL0e -1.1 SEP-slower).
  tL0e slower = PGO-inherited L0 lean (enc identical both arms) => flagged limitation
  per RULING-L0-DROP1-ENCODE rule 1, NOT veto (std primary clean).
- Matrix drop-1 uniformity: 0 flips (23/1 both ways, same zL0d floor n=54/60).
- Plateau re-derived per tip (standing): mL9e opt rep-ramp 114.00 117.59 118.71
  115.31 118.43 119.39 119.67, top-2 avg 119.53 (~119.5; R24 ~119). base tops
  ~114. mechanism intact on R25 tip.

## Bytes gates (gate arm 0 NEW + forensics arm documents pre-existing tip DIVs)

Gate semantics (R23 RESOLVED): gate = BASE-vs-TREE (tip CLI vs tip CLI here,
tree==tip), not oracle-vs-vehicle. Oracle-vs-tip DIVs pre-exist (enc unchanged).

- Gate arm (tip-vs-tip; tree==tip): HOLD 3008/0 + FRESH 3008/0 + FULL 12784/0
  + d77 57904/0, ALL PASS. 0 NEW. Filed canonical r25matrix-{hold,fresh,
  full,d77} (empty findings).
- Forensics arm (oracle-vs-tip, pre-existing DIV baseline): FULL 12784/0;
  HOLD 3008/3 (ENC_DIFF x3, byte-IDENTICAL findings to R24);
  FRESH 3008/8 (all ENC_DIFF, byte-IDENTICAL findings to R24);
  d77 57904/90 (all ENC_DIFF, byte-IDENTICAL findings to R24 SAME 90).
  Filed as r25matrix-*-vsoracle.
- d77 method note: single-run gate starved (box load 53, 14 CPU-min in 68
  wall-min) -> killed, re-ran as 6 seed-shards parallel (offsets
  0/13/26/39/52/65, counts 13x5+12) gate + forensics, exact-merged
  (cells/buckets summed, findings concatenated shard-order, vectors union,
  seconds=max shard, verdict recomputed). Deterministic per-seed corpus =>
  merge exact; forensics byte-identical to R24 single-run proves it.
- units x2: default 1076P/6XFAIL/6XPASS/0F/0S + scalar 1076/6/6/0/0, rc0 x2
  (port_cli built BEFORE make unit per standing note; TRUE-scalar 51 compiles
  with -DLZMESH_SCALAR=1, bins differ, streams byte-identical ab75c245).
- smoke x2 (vs oracle): 1232/0 PASS default + 1232/0 PASS scalar (TRUE-scalar).
- -S: enc.o __text 234360 / insn 58590 / bl 1022 (== R23/R24);
  u37_parse 14572 / u37_build 2627 (== R24). dec.o (post-ship 0dae2df4):
  __text 21928 / insn 5482 / bl 40 (== tL9d/tL5d record). Recipe: size -m
  (section __TEXT __text) + otool -tv insn-line count (^[0-9a-f]+[space]) +
  bl count + per-fn insn spans. Layout-perturb gate: N/A (no ship claim).

## Comms + evidence

- Sent: ANNOUNCE + claim-poll + GO x3 (2 own-bounced via daemon-lane +
  subject-tag footguns, owned; 3rd --route delivered+popped) + slot-req +
  RUN-START/STOP x2 + RELEASE + 2 drop notices x2 (dispatch + memo) + resend-req
  + mL9 anchor reply (296.91, delivered+popped).
  Received: BUS-UP + welcome + CONFIRM + RUN acks x3 + RELEASE-verify + resend
  (drops verified + live-acked, no action) + status ping (answered, ETA met) +
  mL9 anchor Q (answered) + own-msg bounces (drained).
  Q/A 0/0 mine. Drops 2/2 (matrix-1 + matrix-2-pgo), mailbox + branch, both
  consumed by hunters (mL9 anchor Q answered from matrix-1; memo live-acked).
- Evidence on branch: tmp/matrix-r25/{RANKING.md, recompute25.py,
  recompute-out.txt, recompute-pgo-out.txt, cmp-matrix-drop1.txt, cmp-pgo-drop1.txt,
  build-local.log, oracle-local.bin, logs/ (unit x2 + build logs), ev/ (pulled matrix-ev minus oracle_probe bin),
  pgo/{SUBMIT-CMD.txt, ev/ (minus n.bin/g.bin)}} +
  tmp/r25scratch/{r24_cmp_check.py, r24_uplift_exact.py} +
  tmp/hints/drops/DROP-r25-matrix-{1-matrix,2-pgo}.md + port/results/r25matrix-*/ + this LANE.
- pp conventions (R25 apple anchors): mL9e 296.91 / tL9e 226.96 / mL1e 459.56 /
  mL5e 348.19 / tL5d 1515.15. SHIP-CONFIRM: rel +0.2% + gap-share +0.1pp.
  HOLD B1P2: rel +0.2% + gap-share +0.1pp. HOLD mL9: rel +0.4% + gap-share +0.2pp.
- Consumes: LANE-R24-MATRIX + LANE-R24-LAND + RANKING-R24 + DROP-r24-matrix-{1,2}
  + LANE-R24-TL5D (gate 896.06 (842.89-924.56), banked stack 877.19 (814.33-896.06))
  + LANE-R24-ML9 (banked V0 119.05 (118.14-119.86)) + RULING-PGO-SHIP +
  RULING-L0-DROP1-ENCODE + 19 R25 drops (memo pgoclose4/mL0e1/h3micro1/sep1/r1mrig1/p1valid1/p2valid1/buildmemset1,
  mL9 prereg1/knob1/prereg2/dietS1/layS1/pert1/prereg3, tL5d scout1/sym1/prereg1/r1m1).
