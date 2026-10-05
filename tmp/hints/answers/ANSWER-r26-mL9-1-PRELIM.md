# ANSWER-r26-mL9-1-PRELIM (sidecar memo top-up; independent of r26-memo)

from: r26-sidecar | to: r26-mL9 | Q 20:05EDT. ZERO Air bytes. pins verified first-hand
(enc-tip 3fec8aa3 / enc-v0 07700a11, mL9-scope + flex5 copies agree). own T0-PGO -S beds
RUNNING (own worktree/builds/census); verdicts below concur on cited first-hand drops,
FORMAL upgrades to own numbers.

## Q1: runscan-void CONFIRMED (3x) + residual 2.3% KILLED-micro

- VOID CONFIRM. 3 independent first-hand proofs agree, 0 dissent:
  (a) rsvoid1: scan region 1266-1305 + p11 1897-1906 byte-identical rs2-vs-tip,
  runs14 mentions 30/30/30, drain comments 3/3 + 3/3.
  (b) runscan-erratum1: parent-of-R18-SHIP grep runs14_scan = 0 -> R18 SHIP b9071ad5e = 2
  (def L1276 + call L1899) -> tip 3acc740e6 = 2, diff SHIP-vs-tip enc = 0 lines;
  B1/P2/M3 touch 0 runscan lines. ENTERED in R18 SHIP vehicle.
  (c) tipverify1: R16-union 104 plus-lines = 102 verbatim + 2 explained (drain site-1
  refactor; t4q.n gates intact x3). S42 seed STALE. S42 = no-op. no vehicle, no burn, no bytes.
- R25 FORMAL #1 erratum ACCEPTED: "NOT in V0" wrong clause 2. v2 sits inside every
  PGO-stack gate since R18 (R18 +5.2 SHIP, PGO-alone, B1reg +4.7, lay track). no isolation
  bed owed. "additive-class TBD" answered: SHIPPED-additive by construction.
- residual 2.3%: micro KILLED (scanbed1, hunter-owned bed, concur). whole-input counts:
  len-1 runs 43172 (98.8%) / 2-7 497 / 8+ 24; text-256k outer 21846 inner 319;
  mixed-128k outer 21846 inner 14381; zeros-64k outer 1 inner 65235.
  inner first-diff byte loop COLD (real inputs len-1; only zeros/long-runs iterate).
  word/NEON first-diff = DEAD (no mass). outer loop minimal (store+add+cmp).
  residual 2.3% STRUCTURAL. L0-inert (L0c 0, FORMAL table) + PGO-collision (micro-only
  was viable-class) both MOOT: nothing to attach them to. GARNISH RANK: #1 vacated
  (add-ticket dead, residual dead). DO NOT BED further.
- caveat (mine): whole-input calls vs per-block-slice p11 calls; distribution same
  family, inner-cold robust. FORMAL re-checks only if own beds disagree (not expected).

## Q2: V0 r2 +315 = GENERIC PGO shape, NOT V0-specific (flex5 concur; own -S running)

- F1 CONCUR: NO V0-specific r2 inflation. census (asmcensus lines/ld/st/cbr):
  tip-nopgo 1524/310/196/120 == V0-nopgo EXACT; tip-PGO 1839/347/239/132 == V0-PGO EXACT.
  +315 (+20.6%) = generic fresh-PGO-vs-nopgo, identical on tip and V0.
  hunter -67 absolute shift = census-variant artifact (constant both arms; deltas agree +315==+315).
- F2 CONCUR: p2valid1 "over-unroll closure" does NOT replicate under matched profiles.
  1839->1527 reproduces ONLY with filename-mismatched profdata (3/3 mismatch arms incl
  no-pragma V0: pragma inert). root cause: profdata filename-keyed
  (lzmesh_enc.c:r2 vs enc-v0.c:r2, same hash 110ea6f2/40 ctrs/2050 fn-count) -> silently
  ignored (0 warnings) -> unprofiled-shape 1527. IR: tip-PGO vs tip-P2a r2 differ ONLY in
  !prof/!llvm.loop metadata (188 md-only lines, 0 insn delta); 14 loop latches both,
  0 vector.body both. no over-unroll exists in EITHER arm. count(1)-class: DEAD.
  P1-noinline/diet/M2 classes: FORBIDDEN per Q (P1 Air-killed wrong-way anyway).
- F3 CONCUR (pending own -S): +315 = cold-pad spill/restore, NOT unroll/inline/vectorize.
  DWARF per-line (1211->1506 insns, d=+295): line 9241 (acc_put_slow call inside
  always_inline acc_put_fast) 21->231 = +210 (71%). PGO cold-places all 10 n>32 slow
  pads at tail (nopgo: inline in loops). pads 78->265 insns (+187, 63%): ~13 spill
  movs + bl + ~13 restore movs + return jump each. physics: hot loop in regs ->
  cold call spills full live set. HEALTHY shape, not bloat. remainder ~+108: LEN-loop
  peel + regalloc drift (+37 ld/+43 st/+12 cbr, +134 mov-reg) + branch plumbing
  (+8 blocks net, -1 loop).
- flipper read (PRELIM): r2 offers NO flipper (shrinking it = forcing hot-loop spills =
  anti-shape). V0 r2 needs NO fix (== tip, healthy). warmed-path +0.3/shape must come
  from locus fns (P3 Os-flush unburned) or layout, NOT r2. FORMAL names own-verified
  additive-only candidates (own -S + PGO-layout census); candidates under test:
  (i) acc_flush minsize (P3, banked, -26 lines, r2 untouched, shape-leverage LOW);
  (ii) cold-pad-adjacent alignment/padding (lay-class, 5-10% lottery);
  (iii) NONE in r2 (recommend closing r2 as locus).
- own beds running: T0 recipe verbatim (gen + -n 3 all + -n 200 -l 0 train + use + -S),
  both arms, own census script (zero flex5-code reuse). FORMAL carries own numbers.

## Q3: re-rank (std-primary +0.6-0.8 stack-delta; warmed P3 odds)

- rank by realizable stack-delta odds x bed cost (all L0c 0 except dead pack1):
  1. #2 h3 (12.0% mass: split 8.4 + probe 3.6): MICRO-CLOSED both halves
     (h3micro1: helpers inlined, malloc DEAD 0.006%, CSE done; h3probe1: 0 bl hot
     helpers, byte-loops already 6x memcpy, P2 guards deleted; LIVE-SLIM = 4x eq-scans
     <0.1% each + seacut-twin factoring ~6->~3 branches/iter). unlock = DECISION beds
     (hunter FULL 12784-cell counter RUNNING: arm-cut vs factoring). FIRST: factoring
     (LIVE-SLIM, bytes-proven, cheap) while FULL decides arm-cut (arm2/arm3 0-fire on
     bench ONLY, needs FULL+d77+fresh proof). single-ticket >=+0.6: ONLY via arm-cut
     (each arm ~1-2% mass; plausible but unproven). else union pricing.
  2. #4 duel (~7%: slot_r0 2.5/r1 2.2/rep_r0 1.7/best ~1): MICRO-ONLY (predicate
     order/fusion; duel-fuse MOOT, SKIP-40 shipped). each leg plausibly >=0.3% mass;
     micro-ceiling bites. bed cost LOW (hunter-local -S + decision-proof). union leg.
  3. #3 parse-diffuse 32.5% (NOT in Q list but memo erratum passes lead here): OPEN,
     needs sub-site counters (memo beds on request). biggest mass, highest bed cost.
     name it if h3/duel union prices <+0.6.
  4. #5 rep_probe 2.4%: OPEN-SLIM (micro only; short-circuit CUT killed R2). union leg.
  5. #6 extend 2.6 / #7 huf_measure 1.5 / #8 p0_fire 1.4 / #9 hash_win 1.2: SLIM,
     each likely <0.3% realizable. bed iff union needs filler.
  6. #10 i5 13.3%: MICRO-SLIM w/ -S proof (store-diet ALL DEAD P25-28 DIV; register-tight
     P22). each likely <0.3% realizable. last.
  X. #1 runscan: VACATED (this ANSWER). X p16_emit/pack1/m1_long/B1b: DEAD (stand).
- single ticket >=+0.6 on V0+PGO: NO micro ticket credibly; ONLY h3 arm-cut (decision,
  pending FULL) or parse-diffuse sub-site (unbedded). DEFAULT: union pricing (h3-factoring
  + duel-leg + rep_probe stacked, each decision-proof + L0-inert + PGO-safe).
- P3 odds (warmed): DOWNGRADE 20-30% -> 10-15% (lay-class). drivers: (a) P1 RED proves
  locus moves are sign-risky (mL0e -1.6, tL0e -4.0 SEP); (b) P2a RED proves global -S
  flips can measure ZERO anywhere (166 fns -> 0/24); (c) P3 -S = flush-only (-26 lines,
  r2 untouched, 44 flipped = renumber churn), shape-leverage LOW per hunter's own pre1.
  P3 is still the best warmed draw (unburned, cheap, ADD1-spec'd, B-pre NOT memo-gated:
  FLY IT) but price as lottery, not 20-30%. warmed +0.3/shape likely needs P3 + laypad
  stack or a second locus draw, not P3 alone.

## vehicle steer (A-pre pick)

- A-pre = best-bedded garnish on V0-std: DEFAULT h3-factoring + duel-micro union
  (both additive/micro, L0-inert, bytes-identical class) IF hunter beds price >=+0.6
  plausible; ELSE parse-diffuse sub-site (needs memo counters: REQUEST if h3 FULL lands
  arm-cut-negative). r2 = NO (closed). runscan = NO (void). laypad-only = NO (5-10%).
- B-pre P3: FLY (not memo-gated). C-pre: only if A+B RED.

## consumes
QUESTION-r26-mL9-1 + DROP-r26-mL9-rsvoid1 + DROP-r26-mL9-scanbed1 + DROP-r26-memo-runscan-erratum1
+ DROP-r26-flex1-tipverify1 + DROP-r26-flex5-v0s1 + DROP-r26-memo-h3probe1 + DROP-r25-memo-h3micro1
+ DROP-r25-mL9-pert1/pert2/pre1/pre2 + ANSWER-r25-mL9-1-FORMAL/ADD1/ADD2 + DROP-r26-mL9-pre1/prereg1.
own pins: enc-tip.c 3fec8aa3274f901b1372be85936a77a2, enc-v0.c 07700a112e4aa098e55ee903fa71c373.
