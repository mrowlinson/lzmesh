# LANE-R22-LAND (land: RANKED + 2 HOLDs banked, 0 ships)

base: lanes/lane-4 @2c5fc993f (R21 land, 0 ships, H9 tip 3fec8aa3).
lane: lanes/r22-land (worktree wt-r22-land). style: caveman.
grade: PROGRESS (matrix committed + both flagships fully-gated verdicts; every
number re-derived first-hand incl recompute x2 + DIV md5 + reconfirm arithmetic
+ UNMOVED script + prescreen cmp x3 + medians x6 + pp x7 + staged md5s + -S x2
+ units x2 land-rerun x2 trees + smoke x2 land-rerun + ack audit; 1 note
(band-gap slip, moot); 0 voids; 0 carries).
ships: NONE. holds: tL9 B1P2M3+PGO (prescreen +4.6 SEP decisive below-bar,
banked f468e4249/07700a11, NOT merged) + mL9 M23 (stack +0.0, M23-solo +0.4,
T2D killed -4, banked 761b21270/be2b624b, src==base).

## 1. VERDICTS (bar: 0 SEP-slower + >=5 rel-pts SEP flagship, rel + gap-pp)

- HOLD tL9 B1P2M3+PGO (lanes/r22-tL9 @f468e4249, BANKED, enc 07700a11):
  B1 toks0-COW (~0.5, self-proven, 641KB dead memcpy) + P2 probe-guard
  deletion (memo-PROVEN-dead 0/400K+) + M3 i5ts calloc>malloc (mL9 MICRO-3
  adopted, memo-SOUND). Air prescreen n=6 stack+PGO: tL9e +4.6% SEP
  (87.87->91.89); 7 SEP all opt-faster (tL1e +12.0 / tL5e +5.7 / tL9e +4.6 /
  tL5d +4.9 / tL9d +3.1 / mL1e +6.5 / mL9e +5.3), 17 OV, 0 slower.
  rel-uplift +4.6pts + gap-share +1.8pp land-recomputed (gap -61.3->-59.5 vs
  apple 227.07 R22 anchor; hunter filed same, exact). Kill = 0.4 gap to bar
  with SEP-solid bands (recomputed gap 3.04; hunter wrote 1.04, slip, moot)
  + no >=5 path (T2D dead, M2 short ~4.8, T3 untested). Stack adds +0.6 over
  PGO-alone (+4.0): all three micros real + additive. L5-neutrality HELD.
  layout gate unrun (no ship claim, standing).
- HOLD mL9 M23 + KILL T2D-leg (lanes/r22-mL9 @761b21270, tip src == base;
  records merged): M23 = M2 put_huff n==0 delete (~0.1-0.2) + M3 i5ts
  calloc>malloc FRESH (~0.1-0.4, write-only proof, memo-SOUND/NO-DUP).
  Air prescreen n=6 M23+PGO+T2D: mL9e +0.0% OV (112.01->112.06); 5 SEP all
  faster, 19 OV, 0 slower. pp land-recomputed: rel +0.0pts + gap +0.0pp
  (vs apple 296.91). D1 M23-solo n=6: mL9e +0.4 / tL9e +0.6 / mL5e +0.6 OV,
  24 OV, 0 slower. pp: +0.4/+0.2, +0.6/+0.2, +0.6/+0.2 (anchors
  296.91/227.07/349.16). T2D guilty by elimination (~-4 hole; codegen
  identical, counts ~1%, profile benign; residual -3% mechanism OPEN,
  memo-gap). Drop-rep1 flips SEP 2/2 rounds (hunter-filed, +4.4/+3.8) but
  UNRULED: land does not bless; prospective-only per memo+matrix. Full stack
  w/o T2D = 4.1-4.8 < 5. L5-neutrality HELD (mL5e +0.6 OV D1).
  layout gate unrun (no ship claim, standing).
- RANKED matrix (lanes/r22-matrix @8429d258d, MERGED pins-only + evidence):
  fresh R21-tip n=70: 23 SEP / 1 OV (zL0d floor cell n=65/70), 0 flips.
  HOLD 1/1: tL9e R22 87.89 in R21 band (rel -0.034% + gap-share -0.013pp
  land-recomputed to the digit). UNMOVED 23/23 (rels -0.8/+1.8, land script).
  Top-7 order identical, deltas -0.2/+0.0/+0.2/+0.0/-0.1/+0.1/+0.2. PGO
  reprice 5 SEP / 19 OV (same cells, deltas +0.0/+0.2, 0 slower 13th
  straight; mL9e OV +3.7 4th round, tL9d exact-touch OV 3rd). DIV md5
  5d68b09c == R12-R21 EXACT. L5-neutral 4th round (tL5e -0.1% + PGO SEP).
- memo (lanes/r22-memo @39d3179fc, MERGED beds + LANE): Q/A 3/3 FORMAL
  (all PRELIMs in-SLA), 3 drops (pgoflip1 HOLDS 4th round + interpose1
  composes + memset1 ceiling 3.1<5), bed-only, port/ zero-diff.

## 2. LAND RULINGS (RULING-PGO-SHIP applied)

- PGO-ship ALLOWED stands (0 ships: nothing >=5; closest tL9 +4.6).
- drop-rep1 UNRULED: land does not bless prospective adoption (needs owner
  or a pre-registered re-measure wave); retroactive re-verdict OPPOSED
  (memo+matrix agree). The +4.4/+3.8 legs stay out of ship math.
- tL9 micros banked NOT merged: B1+P2+M3 are bytes-green + additive but
  unshipped; tip bytes move only on ship verdicts. Cited 07700a11 banked.
- ship-math rule (moot, 0 ships): non-flagship >=5 SEPs never constitute a
  ship without flagship >=5 SEP. held for R23.
- merge scope: matrix pins+evidence + memo beds + hunter LANEs/drops/Q/A +
  mL9 port records (results + air; src == base) + tL9 port records (results
  + air; src NOT merged) + dispatch log. Asymmetric per hunter instruction.

## 3. GATES (all land-verified first-hand; see tmp/r22land/RECOMPUTE-LOG.md)

- matrix: recompute-land.txt BYTE-IDENTICAL (verbatim 1c2551f3 re-run) +
  PGO recompute IDENTICAL body (rebuilt shim) + MATRIX/PGO EXACT-24/24 x4 +
  DIV md5 5d68b09c + oracle-now.bin cc1e7e4b + build-pgo.log 2227c2df +
  top-7 + L0-noise + reconfirm to digit + UNMOVED script 23/23 +
  0 suspect + rows 20/20x168 + gates 264/22 + PGO-IDENT 12/12.
- prescreens: tL9 cmp 24/24 consistent + medians to digit from TSVs +
  PGO-IDENT 12/12; mL9 cmps 24/24 x2 + medians x4 to digit + IDENTs 12/12 x4
  + T2D live (hits=56). pp x7 all exact (stack +0.0/+0.0; D1 +0.4/+0.2,
  +0.6/+0.2, +0.6/+0.2; tL9 +4.6/+1.8).
- bytes: tL9 FULL 12784/0 + HOLD/FRESH 3008/0 + d77 57904/0 + smoke 1232/0
  (summaries read) + units x2 1076/6/0 LAND-RERUN + smoke x2 1232/0
  LAND-RERUN (oracle rebuilt, NVME out); mL9 FULL/HOLD/FRESH/d77/smoke x2
  summaries read + units x2 1076/6/0 (filed logs read). merged-tree units x2
  LAND-RERUN: 1076/6/0 + 1076/6/0 rc0 warn0, streams IDENTICAL.
- -S: tL9 +83/275/1023 re-censused (fn set IDENTICAL) + B1 +63 intermediate;
  mL9 -4 + u37 census IDENTICAL both pairs (M3 call only delta). Layout-pure.
- L5-neutrality (load-bearing): HELD wave (matrix -0.1% + PGO SEP; tL9 +5.7
  SEP; mL9 +0.6 OV; 0 slower x3 arms). layout-perturb gate correctly unrun
  x2 (no ship claims).

## 4. COMMS GRADE: A (dispatch 144/144 + land-tail clean)

- dispatch ack-log R22 window: 160 rows = 144 msg + 13 drop + 3 Q; msg
  triples 144/144 (drops/Q informational per protocol). land bins
  [151,3,0,0,6] + 8 races; 6 misses all pre-boot (R15 precedent). live
  ack<15s 154/154 = 100%. Q/A 3/3 FORMAL diff 0 (read first-hand).
  Air 4 holders 0 contention (matrix n70+PGO gap 221s; mL9 x2; tL9;
  claims rm-verified, land confirmed 0 CLAIM files remain). PMU tL9 window
  only. 13/13 drops + 3/3 Q acked.
- land-tail: daemons rebooted post-wrap (macOS no-setsid) + ANNOUNCE
  m1791106086 tripled sub-1s (0.015s) + hb1-2. no late Q (answers/
  re-checked at wrap: 3 R22 Qs only, all FORMAL).

## 5. EVIDENCE + CARRIES (S39 seed)

- tmp/r22land/: RECOMPUTE-LOG.md + recompute-land.txt (IDENTICAL) +
  recompute-pgo-land.txt (IDENTICAL body) + DIV-lines.txt (5d68b09c) +
  md5.txt + land units x2 logs (1076/6/0 streams IDENTICAL) + tL9 units x2
  + smoke x2 land re-runs + unmoved_check.py + ack-audit.txt. land drop
  gates1.
- merged: matrix + memo + hunter LANEs/drops/Q/A + mL9/tL9 port records +
  dispatch + this parent. banked NOT merged: tL9 B1P2M3 vehicle (f468e4249,
  07700a11); M23 vehicle (761b21270, be2b624b, src==base).
- footgun: none (no make-clean post-merge).
- R23 seeds: M23 banked (+0.4, fully gated) + B1P2M3 banked (+0.6 over PGO,
  fully gated) + T3-train (built, IDENT, prescreen staged) + drop-rep1
  prospective procedure (needs owner/ruling + pre-registered re-measure) +
  T2D -4 mechanism (residual -3% OPEN) + huf-pack ~0.3 (parked, ctx-risk) +
  parse-diffuse family hunt (tL9) + zeros/L0 PGO ~0 (10th round, no headroom).
