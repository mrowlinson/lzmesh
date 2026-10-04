# LANE-R21-LAND (land: RANKED + HOLD + HOLD/KILL banked, 0 ships)

base: lanes/lane-4 @5947e2456 (R20 land, 0 ships, H9 tip 3fec8aa3).
lane: lanes/r21-land (worktree wt-r21-land). style: caveman.
grade: PROGRESS (matrix committed + both flagships fully-gated verdicts; every
number re-derived first-hand incl recompute x2 + DIV md5 + reconfirm arithmetic
+ prescreen cmp x2 + pp x3 + staged md5s + -S x2 + bytes tiers + ack audit +
merged-tree units x2; 0 voids; 0 carries).
ships: NONE. holds: tL9 V3 (3rd-prescreen kill, banked 550938e4f, NOT merged) +
mL9 no-vehicle (M1 Air-killed, datum 812a784d0, records merged, src untouched).

## 1. VERDICTS (bar: 0 SEP-slower + >=5 rel-pts SEP flagship, rel + gap-pp)

- HOLD tL9 V3 separate-TU+attrs (lanes/r21-tL9 @550938e4f, BANKED, enc 8ad7aabe
  + t2alloc 7470a305): R20 best-fit policy verbatim in new TU + malloc/alloc_size
  (memo FORMAL SOUND). Air prescreen n=6 V3+PGO: tL9e +0.5% OV (87.92->88.34);
  5 SEP all opt-faster (tL1e +10.6 / tL5e +3.9 / tL5d +5.9 / tL9d +5.3 / mL5e
  +4.3), 19 OV, 0 slower. rel-uplift +0.5pts + gap-share +0.2pp
  land-recomputed (gap -61.3->-61.1 vs apple 227.17; hunter filed same, exact).
  kill = T2+PGO drag UNDIMINISHED by attrs (series V1-inline +0.3 / V1-noinline
  +0.8 / V3 +0.5 OV; codegen -81% moves nothing => drag BINARY not graded) +
  ceiling +4.3 < 5. dust exhausted (q-floor DEAD, radix 0.06, canon 0.3,
  split-fusion KILLED 32082/32083, mblk 0.4 parked-risky). L5-neutrality HELD.
  layout gate unrun (no ship claim, standing).
- HOLD mL9 no-vehicle + KILL M1 (lanes/r21-mL9 @aaf0c6e66, tip src == base;
  records merged): MICRO-1 (13 dead post-extend floors, enc e028f916, proof
  SOUND, memo-FRESH + 17/17 sweep EXHAUSTED) Air prescreen n=6 M1-solo: mL9e
  -5.8% OV (102.34->96.41) + mL5e -3.5% SEPARATED-slower (135.14->130.40, bands
  134.26-136.02 vs 124.66-134.20 disjoint). pp land-recomputed: mL9e rel
  -5.8pts + gap -2.0pp (vs apple 296.91); mL5e rel -3.5pts + gap -1.4pp (vs
  351.12). BAR VIOLATED + L5-neutrality FAILED by M1 (vehicle dead, 0 debt
  ships). diet-codegen-shape, 4th instance. run-2 M1+PGO cancelled (bar
  discipline). M2 priced-unbuilt ~0.1% (sister-caution, not built).
- RANKED matrix (lanes/r21-matrix @9e8fa90c3, MERGED pins-only + evidence):
  fresh R20-tip n=70: 23 SEP / 1 OV (zL0d floor cell), 0 flips. HOLD 1/1:
  tL9e R21 87.92 in R20 band (rel -0.057% + gap-share -0.022pp land-recomputed
  to the digit). UNMOVED 23/23 (rels -0.4/+2.9). PGO reprice 5 SEP / 19 OV
  (same cells, deltas -0.1/+0.1, 0 slower 12th straight). DIV md5 5d68b09c ==
  R12-R20 EXACT. L5-neutral 3rd round (tL5e +0.1% + PGO SEP +4.1).
- memo (lanes/r21-memo @f48d51ae3, MERGED beds + LANE): Q/A 2/2 FORMAL + 1 ADD1
  (both PRELIMs in-SLA), 5 drops (septu1 DOWNGRADE 171/12 + septu2 interpose
  LIVE + micro1sweep CONFIRMED/EXHAUSTED + pgoclose1 + v3killread), bed-only,
  port/ zero-diff.

## 2. LAND RULINGS (RULING-PGO-SHIP applied)

- PGO-ship ALLOWED (owner, effective R21): S37 CLOSED. changes shippability,
  not physics: T2+PGO stays KILLED as measured (+0.5, ceiling +4.3<5); PGO
  +3.9 needs +1.1 no stack provides. no re-open (tL9-DONE 27s pre-ruling is
  moot: ruling cannot revive a physics kill; recorded, owner-visible).
- ship-math rule (moot, 0 ships): non-flagship >=5 SEPs never constitute a
  ship without flagship >=5 SEP. held for R22.
- merge scope: tL9 port/ stays ON BRANCH per hunter instruction (cited
  lanes/r21-tL9 + NVME digests in tmp/r21land/); mL9 port records merged per
  hunter request (results + air; src verified == base). asymmetric by hunter
  instruction, both honored.

## 3. GATES (all land-verified first-hand)

- matrix: recompute-land.txt BYTE-IDENTICAL (verbatim 1c2551f3 re-run) +
  PGO recompute IDENTICAL (rebuilt shim, WARN 8=8) + MATRIX EXACT-24/24
  (recompute-vs-cmp programmatic, 0 mismatch) + gaps 24/24 + PGO uplifts +
  verdicts 24/24 (5 SEP all faster) + DIV md5 5d68b09c + oracle-now.bin
  cc1e7e4b + build-pgo.log 2227c2df (R20-identical) + R20 refs confirmed in
  base RANKING + 0 suspect flags + rows 20/20x168 + gates 264/22 (filed,
  re-derived counts match).
- prescreens: tL9 cmp 24/24 internally consistent (uplift+verdict from bands,
  5 SEP faster / 0 slower) + PGO-IDENT 12/12 (filed); mL9 cmp 24/24 consistent
  (0 faster / 1 SEP-slower) + flagship medians re-derived from raw TSVs to the
  digit (102.34/96.41, 135.14/130.40) + NEW-IDENT 12/12 (filed). tL9 raw TSVs
  not committed (cmp-only arm; noted).
- bytes: tL9 FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0 + d77 57904/0 + smoke
  x2 1232/0 (default on branch, scalar NVME, both PASS summaries read) +
  units x2 1076 PASS / 0 FAIL (NVME logs counted); mL9 FULL2 12784/0 + HOLD2
  3008/0 + FRESH2 3008/0 + d77 57904/0 + smoke x2 1232/0 (branch) + units x2
  1076/0 (NVME logs counted). merged-tree units x2 RE-RUN by land: 1076/0 +
  1076/0 rc0 warn0, PASS/FAIL streams IDENTICAL to hunter tip baselines.
- -S: tL9 V1vsV2 171/12 re-diffed to the digit + clean 69566/69993/69834/69647
  (V3 == memo-V3 EXACT) + fn 275==275 + staged md5s 8ad7aabe/7470a305; mL9
  census re-read to the digit (-319 file/parse, +38ld/+19st/-24br, bl 332==332,
  frame 928>912) + M1 md5 e028f916 + base 3fec8aa3.
- L5-neutrality (load-bearing): HELD wave (matrix +0.1% UNMOVED + PGO SEP;
  tL9 +3.9 SEP; mL9 M1 failed but KILLED, nothing ships). layout-perturb gate
  correctly unrun x2 (no ship claims).

## 4. COMMS GRADE: A (dispatch 106/106 + land-tail clean)

- dispatch ack-log R21 window: last 123 rows, 106/106 msg triples; land epoch
  audit 105/105 scored sub-15s (104 sub-1s, 1 in 1-2s, 0 neg, 0 over).
  dispatch's 112/112 adds 7 mtime-scored Q/drops (method owned, consistent).
  Q/A 2/2 FORMAL + 1 ADD1 diff 0 (read first-hand). Air 3 holders 0 contention
  (matrix n70+PGO gap 261s; tL9 + mL9 prescreens; claims rm-verified, land
  confirmed 0 CLAIM files remain). PMU FREE whole wave. 14/14 drops triaged.
- land-tail: daemons rebooted post-wrap (macOS no-setsid) + selftest A/B/C
  PASS + Part-D FAIL (known watch.sh gap, same as R20) + ANNOUNCE m1791090462
  + hb1. no late Q (queries/ re-checked at wrap: 2 R21 Qs only).

## 5. EVIDENCE + CARRIES (S38 seed)

- tmp/r21land/: RECOMPUTE-LOG.md + recompute-land.txt (IDENTICAL) +
  recompute-pgo-land.txt (IDENTICAL body) + DIV log + md5.txt + land units x2
  logs (1076/0 IDENTICAL hunter-tip) + tL9 smoke-scalar summary (NVME rescue)
  + ack-audit note. land drop gates1.
- merged: matrix (825f) + memo (6f) + hunter LANEs/drops/Q/A/RULING/mL9 beds +
  mL9 port records + dispatch + this parent. banked NOT merged: tL9 V3 vehicle
  + Air kill (550938e4f); M1 datum (812a784d0, src reverted at tip).
- footgun owned: `make clean` in land worktree deleted merged port/results/*
  (tracked); restored via git checkout, tree verified clean. never clean post-merge.
- R22 seeds: mblk ~0.4 risky + M1-inherit (dead: M1 killed, inherit moot) +
  PGO-ship ALLOWED (mL9e PGO OV 3rd needs SEP-flip) + interpose-additivity
  UNTESTED-doubtful + tL9d sliver 2nd round + mL9e OV tail 3rd round.
