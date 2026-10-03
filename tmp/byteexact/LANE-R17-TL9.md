# LANE-R17-TL9 — flagship TEXT-L9-FRESH (D20: YF-helper + drain-prefetch)

branch: lanes/r17-tL9 | base: lanes/lane-4 @5ec2d5d4d (enc c5ed7082).
brief: S33 carries (YF DEAD, -S fold-check gate, T2+S4 autopsy rule);
fresh hunt PMU-first; SHIP bar 0 SEP-slower + >=5 SEP flagship tL9e.

## 1. shape (-O2 -g, n=2500, recon EXACT m0=79169)
u37_parse leaves (n=339): best-call 20.9 / slot_r1-peek 14.7 / :0 14.5
(span/store inline + scaffolding, atos+otool) / YF-memset 10.9 (DEAD:
36/37 inside _platform_memset) / flood 10.7 / t4drain-peek 10.0 /
top-memset 4.4 / duel 4.4. parse ~80% of enc. (DROP shape1.)

## 2. drills (timing-only leg skips, -O2, 3x200 interleave, noisy box)
D1-nopeek +14.3% (bytes differ) / D4-noflood +5.3% (bytes IDENTICAL md5
on text) / D3-norep +5.4% (differ). D2/D5/D6/D7 noisy. (DROP drill1.)

## 3. flood hunt (with memo; Q-1)
FULL: D4 div 7/12784 ALL e09-alphabet. leg drills e09-FULL: D8(noh1)
div2 / D9(noh2) div35 / D10(h3only) div3 — but memo CORRECTION: legs
DIVERGE on text-256k (not in battery); precision stack, leg-skip DEAD.
FORMAL: Q1 NO (no skip condition), Q2 SIMD ~1-2% only, Q3 span OPEN.
no >=5 in flood. (ANSWER-r17-tL9-1 PRELIM+FORMAL, memo-flood1/2.)

## 4. census kills (C1+C2, bytes EXACT)
rep-alias 0.1% (dedupe DEAD) / n2 len-2 246 (D14 ~0.02% KILLED) /
J4 gate 297 calls n~0 (D12 KILLED) / m1 inlined (D13 KILLED) /
YF take-marks: 32083 takes, 99.8% <=16B, avg 9.0B (C2 => D16 design).

## 5. L1D PMU (xctrace CPU Counters l1d, -n 200, recon EXACT)
8.2 ld-miss/query (big[] 1MB >> L1) => prefetch lead (D15a).

## 6. Air prescreens (assumed-CONFIRM; dispatch dead; mL9+memo no-objection)
- STACK1 (sc-guard+prefetch 634dea33): tL9e +2.0 SEP but tL1e -2.6 /
  tL5e -2.7 SEP-slower => NO-SHIP. mL1e +3.3 zero-functional-delta =>
  codegen swings >=3% (lottery band). (DROP air1.)
- D11-alone (0b5f1d2f): tL9e -0.6 OV + 2 slower => D11 KILLED. (air2.)
- D16-inline (c36f975a): tL9e +4.4 SEP + 2 slower. D16b same. (air3.)
  3-4 straight variants slow L1/L5 => SYSTEMATIC codegen; spills parity.
- D16h outline-helper (4ef74c22): tL9e +4.4 SEP, 0 slower. parse -2
  lines, spills 1294=1294. isolation CONFIRMED. (air4.)
- D18 (D16h+prefetch 74c8be01): tL9e +5.7 SEP (above bar!) + 2 slower
  (prefetch guard toxic). (air5.)
- D20 (D16h+drain-piggyback c9f8cefd): tL9e +6.1 SEP, 23 OV, 0 slower.
  zero new L1/L5 branches; spills 1292 < base. SHIP-SHAPE. (air6.)

## 7. D20 mechanism (ship candidate, enc c9f8cefd)
(a) YF-HELPER: take consumed-mark [m,end] (~9B avg) via noinline outline
helper (wide stores <=16B, memset tail-call fallback). Base paid ~33c
memset-call per take; helper ~11c. Parse perturbation = 1 bl.
(b) DRAIN-PREFETCH: peek-h1 slot prefetched at drain-arm head (existing
L9-only arm, 65c window). Zero new L1/L5 branches.
Proof: FULL/HOLD/FRESH/d77 NEW=0, knob-off FULL 0, units 1076/6/0 x2
IDENTICAL, smoke 1232/0 x2. -S: 1 prfm, 1 helper bl, tail-call fallback.

## 8. gate n=35 (D20 c9f8cefd, runs=5, load 1.20-1.26, all gates PASS)
tL9e +6.0% SEPARATED (82.54->87.47, n=35/35). tL1e +0.1 / tL5e +0.2 /
mL1e +0.7 / mL5e +0.7 / mL9e +2.3 OV. dec + zeros OV. verdicts 1 SEP /
23 OV, 0 slower. recompute EXACT from raw TSVs (med-ns 3.029->2.858,
bands 3.019-3.164 vs 2.849-2.894 separated; sizes 79169=79169).
evidence: port/bench/air/r17tL9-D20/{prescreen,ab1}/ (curated).

## 9. verdict: SHIP D20
bar: flagship +6.0 SEP (>=5) + 0 SEP-slower. bytes: d77 57904/0,
FULL 12784/0, HOLD 3008/0, FRESH 3008/0, units 1076/6/0 x2 IDENTICAL,
smoke 1232/0 x2 PASS. -S gate: 1 prfm, 1 helper bl, tail-call
fallback, parse -9 lines / spills 1292 < 1294. Air RELEASED 06:10EDT.
land: merge lanes/r17-tL9 (enc c9f8cefd). R18 levers: flood-SIMD
(+0.4, memo Q2), span bed (memo Q3 OPEN), drain-hunt (memo cites).
