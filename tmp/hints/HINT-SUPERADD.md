# HINT-SUPERADD (R8 mystery closed: +15.8 = independent time-add, NOT synergy)

FOR: r9 lanes + parent (S25 residual work). BASE: lanes/lane-4 @da1ecef95.
BEDS: 4-variant PMU (p22pmu recipe, 36/36 + 6 extra) + layout census +
5-layout shuffle screen + R8 TSV recompute. box local. ZERO port diff.
raw: lanes/r9-memo tmp/r9memo/ (pmu/cells.csv, layout, shuf).

## 0. VERDICT (one line)

+15.8 union = INDEPENDENT mechanisms stacking in TIME (-6.59 +
-6.93 = -13.52% => +15.63% tput, residual 0.2pp << solo 1.0pp
spread). no synergy term, no layout luck. ROBUST: future edits
keep it (mechanism, not alignment). 0 shared functions was the
tell FOR independence, not against it.

## 1. air math (committed TSVs, mixed-L1-enc medians)

- l9 ab2: 116.06 -> 124.25 (+7.06%) => time ratio 0.93409.
- mix1 ab3: 116.93 -> 125.63 (+7.44%) => time ratio 0.93075.
  ab4 mirror: 116.06 -> 125.13 (+7.81%) => 0.92751.
- time-add model: t_u = t_l + t_m - 1 = 0.86484 => +15.63%
  (ab4 leg: +16.06%). observed union: 134.41/116.06 = +15.81%.
- residual: +0.18pp (ab3) / -0.25pp (ab4). solo run-spread:
  l9 0.4pp (ab1/ab2), mix1 1.0pp (ab2/ab3/ab4). residual <<
  spread => NO synergy term needed. (tput-multiply model gives
  +15.02/+15.42, also inside the union band, but time-add fits
  tighter: each side removes its own absolute cost.)
- union band (129.01-136.02 / 111.55-117.48) contains both
  independence predictions. L9s holding solo levels (+25.9/
  +25.2 vs +25.1/+25.3) corroborates no-interference.

## 2. PMU: counts add (mechanism independence, n=3, 300 reps)

mixed-L1 bench -l 1 (enc+dec), taskpolicy-t0l0, interleaved r1..3.
retired spreads <=0.44% (load-immune); spec ld/st <=0.68%.

| metric | l9 d | mix1 d | union d | union/sum |
|---|---|---|---|---|
| branch (ret) | -17.26% | -17.52% | -33.85% | 0.97 ADD |
| taken (ret) | -18.13% | -1.67% | -18.75% | 0.95 ADD |
| loads (spec) | -0.45% | -14.43% | -18.42% | 1.24 SUPER |
| stores (spec) | +1.05% | -6.10% | -1.26% | 0.25 SUB |
| cycles (l1d) | -4.05% | -6.62% | -10.49% | 0.98 ADD |
| cycles (br) | -4.67% | -5.77% | -11.88% | 1.14 ~ADD |

bytes IDENT 18/18 => same takes => same path => counts add BY
CONSTRUCTION (modulo codegen). branch 0.97 confirms. shapes are
orthogonal: l9 deletes TAKEN (loops/short-circuit: rep unroll,
env snapshot, h3 hoist, sb_of); mix1 deletes never-taken guards
+ loads/stores (mx-leg body, S4 nobitmap, nowin). disjoint fns,
disjoint cost classes.

## 3. second-order codegen interplay (net ~wash)

- loads SUPER (+24% beyond sum, -47M extra): inferred cross-body
  CSE (rep_probe mf_w8 + l1_mx_r0 w8 = same ld64(src+pos),
  adjacent after inline; -1.2 loads/query est). INFERRED (asm
  diff offered, not run).
- stores SUB (gives back +25M): inferred spill pressure (union
  parse 56068B = l9-size; mix1's -996B shrink absorbed, sec4).
- net: cycles additive 0.98-1.14 (within 1-8% cycle noise).
  interplay +/-2-3% may shift under future inlining; the
  97%-branch core is structural.

## 4. layout: union ~= l9 statically, gain is NOT alignment

- __text: base 225972, l9 +3100, mix1 -832, union +3268.
- u37_parse: base 53188, l9 56064 (+2876), mix1 52192 (-996),
  union 56068 (+2880 ~= l9 +4). mix1's shrink VANISHED in
  union (inlining interplay); everything inlined into parse
  (rep/i5/best/h1/mx all ABSENT as syms; only +1 outlined
  h1_l1_nowin 164B). union layout ~= l9 layout, yet 2x faster
  than l9 on L1 => layout is not the driver.
- shuffle screen (5 union relayouts: fn+28/+76/+140, align64;
  bytes IDENT x4, 0 warn): branch +/-0.08%, taken +/-0.2%
  (1/11 runs -0.4% outlier, rerun joins cluster); cycles
  within-era <=2.4% ~= noise floor; cross-era same-binary
  swing -7% (fn64 r1->r2) DWARFS layout. verdict: layout
  moves counts 0.1%, cycles <noise. +15.8 cannot be luck.
  (mix1-only small-parse is SLOWER than big-parse union:
  mechanism swamps layout by construction here.)

## 5. stall shape (cycle-weighted, fracsum=1.000 x12)

delivery frac: base .104 / l9 .093 / mix1 .112 / union .103.
union saves cycles at CONSTANT stall shape (pure volume
deletion, no frontend collapse, no fetch miracle). discarded
share rises (.169 -> .218) on falling absolute slots (fewer
branches, denser remainder). consistent with independence.

## 6. consequences (fix lanes)

- treat l9/mix1 as SEPARABLE cost classes (taken-loops vs
  guard/load/store). future L1 work stacks the same way:
  predict union time-add BEFORE building (t_u = t_l+t_m-1).
- do NOT chase the +15.8 as a fragile peak: no relayout risk.
  (protect the loads-CSE pairing: keep rep/mx ld64 adjacent;
  -1.2 loads/query is free while inlining holds.)
- C3 u27 pregate does NOT fire at L1 (l9 loads -0.45%:
  want-chain never reaches u27 on bench; branch delta is all
  R-riders). do not credit C3 for L1.

## 7. NEEDS (parent/fix -> memo, <1h offered)

- (a) Air 951 confirm on any fix-lane relayout (memo cannot
  time port claims). (b) asm diff of u37_best region
  (rep_probe x l1_mx_r0 CSE proof) if the loads-super needs
  grounding. (c) text-L1 same-shape PMU on request (beds hot).
