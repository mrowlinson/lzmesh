# LANE-R25-ML9 (FINAL: HOLD — B1reg double-red + P1/P2a RED; pert track exhausted; 0 ships)

branch: lanes/r25-mL9 | base: lanes/lane-4 @7b4e78291 (R24 land, tL5d pure-PGO SHIP tip).
verdict: HOLD (fully gated, 3 burns, cap 5 respected). laypad correctly UNRUN.
pp (flagship mL9e, R25 anchor 296.91): B1reg rel +4.7pts / gap-share +1.8pp.
B2pre deltas are pert-vs-veh (rel only, no anchor math).

## 0. HEADLINE

- B1reg (V0-warmed n=35 k=7): mL9e +4.7 SEP std / +4.6 SEP drop-1, falsifier clean,
  BUT DOUBLE-RED: flag <5 AND mL0e -2.8 SEP + tL0e -1.5 SEP PRIMARY vetos.
- B2pre-P1 (pert1 n=14): mL9e DELTA +1.0 OV (passes gap-closing +0.3) BUT mL0e
  DELTA -1.6 wrong-way + tL0e -4.0 SEP = RED. P1 KILLED as shape fix (call overhead).
- B2pre-P2a (pert2a n=14): 0/24 all-OV NULL (mL9e -0.7, mL0e -0.3) = RED. P2a KILLED.
- P1+P2a RED -> HOLD per PRE-REG v4 (no gate, no ship claim). vetos stand.
- mechanism banked: diet/lay = zero PGO decisions (dietS1/layS1); mL0e lean robust
  (-2.5%, SEP-vs-OV = band lottery); P1 locus move real-but-negative; P2a V0-vs-tip
  non-transfer (memo over-unroll closure is tip-only); V0 global flips perf-neutral.

## 1. AIR (3 burns, all exit 0, serial via dispatcher, holder m1791145980)

- CONFIRM m1791145980 (idle 1.18, 0 claims). claims filed/rm-verified (CLAIM-air-slot.md
  + CLAIM-r25-mL9-B1reg.md). RUN-START/STOP x3. 60s+ gaps. RELEASE + remote-clean verified.
- B1reg (20:34:15Z, load 1.29): V0 n=35. mL9e +4.7/+4.6 SEP. mL0e -2.8 SEP veto,
  tL0e -1.5 SEP veto. L5s held (+5.5/+6.1 SEP, +8.2 SEP, +10.1 OV). tL9e +5.1 SEP.
  IDENTs 12/12 x2, warn0/0/0/2-known, profdata 5bacbc10... (prefix-MATCHES R24 V0-train:
  cross-wave same-box retrain EXACT to 8). inheritance: mL0e -2.8 vs PGO-alone -2.5
  (D0.3), tL0e -1.5 vs -1.2 (D0.3) = PGO-driven x2.
- B2pre-P1 (20:40:34Z, load 1.26): pert1 n=14. mL9e +1.0/+1.0 OV (passes +0.3).
  mL0e -1.6 OV/-1.6 SEP wrong-way (need +1.5). tL0e -4.0/-4.1 SEP. falsifier clean.
  PERT-IDENT 12/12. P1 KILLED.
- B2pre-P2a (20:44:57Z, load 1.42): pert2a n=14. 0/24 OV (mL9e -0.7, mL0e -0.3).
  falsifier clean (drop-1 mL9e -0.7 OV; 1 SEP = tL0e +0.7 opt-faster secondary-only).
  PERT-IDENT 12/12. P2a KILLED.
- NO B2gate/B3 (HOLD; laypad correctly unrun). bytes status at RELEASE in sec 2.

## 2. BYTES (status at LANE-final; d77 supplement to follow)

- V0 (ship-config PGO binary): units x2 1076 PASS / 0 FAIL (pgo-unit default + TRUE-scalar
  REDO; first scalar VOID caught by empty-list inspection — rm glob deleted sources too —
  sources restored + rerun rc0; 0-cc check 3+7 lines, distinct bin md5s) + smoke x2
  1232/0 + 1232/0 vs Apple oracle + FULL/HOLD/FRESH x2 (default+scalar) 12784/0 + 3008/0
  + 3008/0 ALL PASS + d77 x2 57904/0 PASS (supplement verified).
- P1: IDENT 12/12 + warn0 + PGO rc0 + units x2 1076/0 rc0 + smoke-default 1232/0 PASS +
  FULL/HOLD/FRESH x2 12784/0 + 3008/0 + 3008/0 PASS + d77 x2 57904/0 PASS +
  smoke-scalar 1232/0 PASS (supplement verified; full x2 record complete).
- P2a: IDENT 12/12 + warn0 + PGO rc0 + units x2 1076/0 rc0 + smoke-default 1232/0 PASS +
  FULL/HOLD/FRESH x2 12784/0 + 3008/0 + 3008/0 PASS + d77 x2 57904/0 PASS +
  smoke-scalar 1232/0 PASS (supplement verified; full x2 record complete).
- u2/u4: superseded pre-tiers (pro-inflation; never burn; bytes: IDENT 12/12 + PGO rc0 only).
- -S gates: P1 166 fns (r2 -217 + inline flips bzero 8->6); P2a 166 fns (r2 IDENTICAL,
  globals flipped); diet 1 fn (p16 regalloc); lay 0 fns (pad only). knob default-identical
  x4 (row md5 3d3833a3 x4, rc0 x4, stderr empty x4).
- port/results/r25mL9-{v0,p1,p2a}/: COMMITTED (supplement): 10 summaries each
  (smoke/full/hold/fresh/d77 x default+scalar), 30/30 PASS, findings empty x30,
  unit logs 1076/0 x6. NVME waves/r25-mL9/bytes-v0 + pert-gate/ hold full logs.

## 3. CODE (all HOLD-reverted/never-merged at tip; recipes + vehicles staged)

- P1 (enc-pert1.c 490c6504): put_l0 drain -> noinline helper (mk_pert1.py). bytes SOUND,
  timing KILLED (wrong-way -1.6 on mL0e). banked as datum (locus moves exist, sign matters).
- P2a (enc-pert2a.c abea388d): unroll_count(1) both m8 loops, memo spec verbatim
  (mk_pert2a.py). bytes SOUND, timing KILLED (total null on V0). banked as datum
  (V0-vs-tip non-transfer proof).
- P2u2/u4 (725cecbf/6d7edb81): SUPERSEDED pre-burn (pro-inflation r2 +493/+971, opposite
  of anti-bloat). never burn. files stay for record.
- twins (mk_pertlay.py): pert1-lay 76a21978 + pert2a-lay bfea5ef6 (UNRUN, HOLD).
  u2/u4-lay twins orphaned.
- laygate (r25ab-laygate.sh 7c65df9b, v2): retained for record, never burned (v3/v4
  superseded lay-pre with pert track; lay = address-only per layS1).
- bench.c BENCH_INNER_WARMUP knob: USED on Air (k=7, all 3 burns), REVERTED at tip (HOLD).
  recipe: tmp/r25mL9/patch/bench-warmup.diff (R24-verbatim, pin 553c853d at burn).
- L0-inertness: V0/lay per DROP-huf1 (static dispatch, stands). P1/P2a are LOCUS vehicles
  (touch L0 BY DESIGN, memo-blessed ADD1; v4 carve-out: gated by measurement, never proof).

## 4. COMMS

- filed: ANNOUNCE + hb1-7, PRE-REG v1+v2+v3+v4 (all pre-data, all WITNESSED: prereg2
  f2acae1b, v3 67c02ed7, v4 16fd6ea2) + Q-1 (memo) + Q-2 (land-gated; burn withdrawn v3,
  stays on record) + DROPs x9 (prereg1/2/3/4, knob1, layS1, dietS1, pert1, pert2, b1reg,
  pre1, pre2 = 12) + claim-poll/CONFIRM/RUN x3/RELEASE + 4 commits.
- consumed: BUS-UP + dispatch CONFIRM/witnesses + matrix-1/matrix-2 (PGO-alone -2.5/-1.2,
  plateau 119.5, anchor 296.91) + ANSWER-1 PRELIM/FORMAL/ADD1/ADD2 (tickets, locus L1+L2,
  P1/P2/P3 battery, L2-noise erratum) + p1valid1/p2valid1 (validations; p2 tip-only
  corrected by my V0 -S) + Q-2 memo-opinion (long odds, no position) + tL5d/matrix lane
  traffic (decode-side, N/A noted).
- Q/A: 2 filed / 1 answered (memo FORMAL+ADD1+ADD2, in-SLA) / 1 open land-gated (Q-2,
  burn withdrawn, R26 methodology). memo L9mass ask: moot post-HOLD (unanswered at wrap).
- footguns owned: worktree-bus avoided (main bus only, R24 lesson) + staged-script md5
  rotation vs R24 prereg pins (caught pre-submit: R24 post-filing OUT-fix; content-verified
  + pinned-at-burn per v1 sec1, disclosed in RUN-START) + easy-ssh pull nesting (restructured
  same-turn) + P2u2/u4 wrong-way build (caught by V0 -S pre-burn, superseded in v4, zero Air cost).

## 5. R26 SEEDS

- V0-warmed bank (+4.7 SEP n=35, mL0e -2.8 SEP veto, tL0e -1.5 SEP veto): needs flag +0.3
  AND dual-L0 shape fix. warmed rig validated 3rd time (falsifier clean x3).
- runscan-v2 forward-port (R14 3fcff538, 19 hunks onto V0; deletion-class PGO risk, needs
  PGO-stack isolation prescreen). h3 decision-beds (arm2/arm3/twins redundancy vs FULL;
  h3micro1 fire table). P3 Os-flush (ADD1 rank 3, unburned). memo V0-locus re-bed (V0's
  +22% r2 inflation mechanism OPEN: not over-unroll).
- lean physics: robust -2.5%, band-lottery SEP-vs-OV (std OV through n=70, warmed SEP from
  n=14). any warmed-rig ship needs a decision-flipping shape fix (locus) or luck x2.
- collision rule extended: hot-loop CALL-STRUCTURE changes (P1 noinline) join DELETIONS
  as PGO-shape poison on emit-bound cells (P1 -1.6/-4.0). additive-only rule stands.

## 6. VERDICT: HOLD lane (0 ships)

- bar: 0 SEP-slower anywhere + >=5 rel-pts SEP flagship (Air n=35 A/B). best measured:
  B1reg +4.7 SEP + vetos; P1 flag +1.0/shape-negative; P2a null. no ship claim.
  layout-perturb gate UNRUN (correct: no claim). L5-neutrality HELD (all arms, all burns).
- land: tip port/src == base (md5 3fec8aa3/0dae2df4 verified; bench.c reverted).
  merge records only: LANE + Qs + drops + tmp/r25mL9/ + port/bench/air/r25mL9/ (vehicles +
  scripts + twins) + port/bench/air/r24mL9/ab-gate/ + port/results/r25mL9-*/ (supplement).
  vehicles NOT for merge (V0/P1/P2a banked in staged files + patchers; P1/P2a KILLED).
- pp conventions (flagship mL9e, R25 anchor 296.91): B1reg rel +4.7pts + gap-share +1.8pp.
