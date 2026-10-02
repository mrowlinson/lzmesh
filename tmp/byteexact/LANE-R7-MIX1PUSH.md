# LANE-R7-MIX1PUSH (S23: mix1 rebase + deletions; KILL with proof)

- Base: lanes/lane-4 @aa28097f8. rev-parse match, drift 0.
- Branch: lanes/r7-mix1push (local-only). Cell: mixed L1 enc.
- Verdict: KILL (L1 wins +6.5/+6.7 SEP over bar, but L5 enc
  SEP-slower x3 runs x2 binaries = regression with proof;
  layout-class, survives redispatch; E3-minimal prices below
  bar). Mechanism CORRECT (bytes banked); ship BLOCKED. Carry
  below, not silent.

## 0. Decomposition (what mix1's +4.7 was vs R7 base)

- R7 base holds QBR (elig-once + rep_r0 + cutlive incl ZE01):
  banked ~3.8pts of mix1's -16.9% L1 branch cut (mix1-stock
  7.03035e8 -> R7-base 6.76384e8 br/200rep mixed-L1).
- E1 rebase (non-redundant remainder, verbatim): r0 fork (rep
  unroll + mx_r0 dead-proof drops; heq via QBR's identical
  mf_head_eq_r0) + store razor (NULL-drop, nowin-span, span/gap
  hoist, mx_link_ng). -13.39% br vs R7 base (5.85841e8).
- Deltas PMU-priced BEFORE building (xctrace CPU Counters
  retired, P22 rig rebuilt): D1 S4-nobitmap -8.03% (confirm
  -0.06%); D2 short/loss+w8hoist -0.82%; D3 K5 SKIP (memo
  prize ~0 + static +0.03% + J4-comp risk); D4 hide-inline
  SKIP (load-bearing leg, prize <=+0.1, D1 sufficient).
- Stack E1D1D2-fork @2f8255bb4: -20.97% br, 25.80->20.39
  br/B mixed-L1; text-L1 -17.52% (33.63->27.74).

## 1. Built (port/src/lzmesh_enc.c)

- fork @2f8255bb4 (enc b671c349, CLI 053d17a7): r0 fork +
  razor + D1 (4 L1 sites) + D2. ab1/ab2/ab3 binary.
- E2 @d395ecf6a (enc f3027d31, CLI f8f1a882, TIP): L1-leg r0
  pair, zero added branches off-L1 (fork-shape killed the
  L5 SEP? NO — ab4 says still slower). -20.65% br (+0.40%
  vs fork; loop-intermed +1.95% proved the unroll matters).
- E3-minimal (UNCOMMITTED, reverted): hoist+nowin+ng out,
  r0 pair + deletions kept. PMU -9.65% (projects +2.7,
  below bar) => ABORTED (hoist load-bearing for prize).

## 2. Byte gate (LOCAL; base CLI ce084c77)

- fork: FULL 12784/0 + HOLD 3008/0 + FRESH 3008/0 = 18800
  DIV=0; NOWIN=0 FULL 12784/0; pins 9/9 IDENT (34181/32799/
  32708, 82232/79704/79169, 27x3 = mix1's pins); units
  1076/0 x2 parity EXACT (scalar byte-ident); smoke PASS.
- E2: same shape 18800/0 + NOWIN0 12784/0 + units 1076/0
  x2 EXACT + pins (loop-verified 34181/82232/79704).
  Rebuilds reproduce gated md5s EXACT (scalar round-trip
  contamination caught once + cleaned; F2 clean-between).

## 3. Timing prescreen (Air M1, Air-built, gated A/B)

- Builds: base blob ac44f320 + dec 5fa2dea5 + corpus 3/3
  OK, warn 0/0 both; base bin 83969b28 BIT-IDENTICAL
  across rebuilds; new fork ded9c9b0 / E2 5ed90540.
  Slot claimed throughout; load1 1.13-1.37; Backblaze
  absent (idle); pin taskpolicy-t0l0 uniform; EGATED=0.
- ab1 (fork, L1, RUNS=3 REPS=5, n=15): mixed-L1 +7.0% OV
  (suspect-opt:run1), text-L1 +1.4% OV. 0 SEP / 6 OV.
- ab2 (fork, 951, RUNS=5 REPS=5, n=25): mixed-L1 +6.7% SEP
  (115.96 [113.72-117.50] -> 123.76 [120.80-126.21]);
  text-L1 +1.1% OV; text-L5 -1.4% SEP-SLOWER (86.09 ->
  84.86); mixed-L5 -1.5% SEP-SLOWER (108.13 -> 106.47);
  L9s/dec/zeros OV. 3 SEP (1 faster, 2 slower) / 15 OV.
- ab3 (fork, SWAPPED bins new-first, 15, n=15): mixed-L1
  mirror +6.5% SEP; L5 mirror -1.3%/-1.6% SEP-slower.
  Order-bias EXCLUDED (swap changes nothing).
- ab4 (E2, 951, n=25): mixed-L1 +5.6% OV (noisy run1,
  suspect-opt:run1); text-L5 -2.0% SEP-SLOWER (clean
  bands 85.70-86.49 vs 83.63-84.69); mixed-L5 -2.1% OV
  (noisy); text-L9 +1.2% SEP (untouched level = layout
  witness). 2 SEP (1 faster, 1 slower) / 16 OV.
- Matrix cross-check (r7-matrix n=70 tip, independent):
  my base abss EXACT (mixed-L1 115.96=115.96, text-L5
  86.09 vs 86.13, mixed-L5 108.13 vs 107.85, text-L1
  94.23 vs 94.11). Base NOT outlier; L5 opt values fall
  OUTSIDE matrix tip bands => regression REAL. (PGO on
  tip gives L5 +3.0% SEP => layout headroom exists; my
  motion anti-optimized it.)

## 4. Kill proofs (each independently load-bearing)

- K1: L5 enc SEP-slower in 3/3 verdict-grade runs (ab2 x2
  cells, ab3-mirror x2, ab4 text-L5) across 2 binaries
  (fork + E2). Sign unanimous, magnitudes -1.3..-2.0%.
- K2: order-bias excluded (ab3 swap mirrors EXACT).
- K3: base corroborated by n=70 matrix (<0.3% all cells).
- K4: mechanism = layout-class (text-L5 PMU: branches
  -3.62% yet time -1.4%; executed-path strictly fewer/
  equal branches; E2 zero-added-branches still slower;
  untouched-L9 SEP in ab4 = layout witness).
- K5: minimal-diff escape priced below bar (E3 -9.65%
  branches => ~+2.7 < 5; hoist load-bearing).
- Rule: KILL iff NEW/regression with proof. No NEW
  (18800/0 x2 binaries); REGRESSION proven (K1-K3).

## 5. Carry (R8 revival conditions; bytes banked)

- L1 mechanism CORRECT + prize-proven: r0 pair + D1 + D2 =
  +6.5/+6.7 SEP (fork, n=25+n=15) / +5.6 OV noisy (E2).
  PMU -21%. Bytes 18800/0 x2. SHAs: 2f8255bb4 (fork),
  d395ecf6a (E2 tip).
- Blocker: L5 layout conflict (parse bloat from hoist
  duplication + inlined r0 copies). Revive iff: (a) a
  code motion keeps the L1 prize with L5-neutral layout
  (prove by Air 951, matrix-corroborated base), or (b)
  parent accepts L1/L5 tradeoff explicitly (gate change).
- Do NOT retry: E3-minimal (below bar), order-bias
  theories (excluded), redispatch alone (tried, failed).

## 6. Mailbox

- No QUESTION filed (no give-up on missing info; verdict
  reached on first-hand evidence). ANSWER-r6-mix1-1 +
  HINT-P23-DIRTY-LAZY consumed (pricing + L1-greedy).
- answers/ re-checked at land: nothing for this lane.

## 7. Files (this branch; local-only, never push)

- port/src/lzmesh_enc.c @d395ecf6a (E2) + this LANE.
- tmp/r7mix1push/prescreen_full.py + {full,hold,fresh,
  nowin0}/{summary.json,div.tsv} + units-{default,scalar}
  .log + pmu-cells.csv + prescreen/{ab1..ab4/GATE.log+
  bbase+bnew TSVs+logs, cmp1..4.txt, build-new/base.log,
  build-pins.txt (E2; fork pins: enc b671c349 bins
  83969b28/ded9c9b0 observed)}.
- Scratch NOT committed (/tmp/r7pmu rig+loops+traces,
  /tmp/r7base blob tree). Air outputs surgical-rm'd.
