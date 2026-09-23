# TWIN-BLESSED-R4 — blind pool prediction + corroborate-or-diverge (CLOSED)

Date: 2026-09-18. Lane: twin-pass. Wall honored.
Reads so far: TWIN-BLESSED-R2.md ONLY. Q38/R59/mailbox UNOPENED at lock time.

## 0. Rule source (R2 alone)

Band = tc 3..7; clean IFF nff<=1; nff>=2 smears. Emit path tc<=2
always clean; tc>=8 always smears. Standing counts: 289/289 fresh
band cells, nff<=1 clean 48/48 (incl tc5/6 crux-12), nff>=2 smear
241/241, 0 exceptions. Band PROBABLE (289 < 500-scale bar); tc7+nff1
cell unfilled (hunter Q29-or-later).

## 1. BLIND PREDICTIONS (locked before Q38 open)

- BP1 (pool total): Q38 pool reaches >=500 fresh band cells (>=211 new
  beyond 289), zero exceptions to the pool formula
  tc<=2-or-(3..7-and-nff<=1).
- BP2 (clean arm): nff<=1 arm stays 100% clean; grows modestly (nff<=1
  cells rarer than nff>=2). Predicted clean-arm total in 60..120 range.
- BP3 (smear arm): nff>=2 arm stays 100% smear; absorbs most new cells.
  Predicted smear-arm total = pool total minus clean-arm total.
- BP4 (split count): clean/smear split preserves R2 skew (clean small
  minority, roughly 1:4 to 1:6); no arm flips, no mixed cells.
- BP5 (nff0 cells): nff=0 is inside nff<=1 -> CLEAN, every fresh
  tc3-7+nff0 cell emits clean, zero smears.
- BP6 (tc7+nff1 cell): twin P1 implies CLEAN if filled; acceptable
  alternates: still-unfilled (hunter pending) — either way NOT a smear,
  NOT a counterexample.
- BP7 (verdict): POOL-CONFIRMED at >=500 with zero exceptions; band rule
  eligible for promotion consideration (grade call is owner's, twin
  predicts the numbers support it).

## 2. Q38 ACTUALS (opened after lock; U34-Q38-LOG.md 112L full)

- Pool: 519/500 (103.8%), 24 clean + 495 smear (class), 0 splits,
  0 counter-examples, 0 refuses, 0 gatefail. POOL-CONFIRMED.
- Q38 fresh tc7: 171 (2 clean + 169 smear), all full rows, dist-free.
  Pooled Q37+Q38 tc7: 519 (24C/495S class).
- Clean arm 24/24 PASS-clean (100%, bar >=95% MET). Q38's 2:
  E5-12693 nff1 PASS-clean, E5-12942 nff0 PASS-clean.
- Smear arm 495/495 PASS-smear class (100%, bar MET); in-scope
  493-494 (Q37 census-dist arm unrecorded carries; Q38 dist-free).
- Self 519/519 rt-ok; cross 1557/1557 EQ. Pins 2/2 CAT-EXACT.
- TWIN-G2 tc7+nff1: +1 (E5-12693); pooled nff1 = 35.
- G3 pool CLOSED 519/500; R2 lift leg-2 SATISFIED.

## 3. PREDICTION-vs-ACTUAL (corroborate-or-diverge per BP)

- BP1 (pool >=500, zero exceptions): 519/500, 0 splits, 0
  counter-examples. CORROBORATE on count + exceptions.
  POPULATION-NOTE (disclosed, non-fatal): twin framed 519 as
  ">=211 new beyond 289"; actual 519 is the Q37+Q38 tc7-only
  pool, while R2's 289 was the Q25-Q28 tc3-7 band pool. Same
  rule under test, different census population. Count bar
  (>=500) and zero-exception core hold as predicted.
- BP2 (clean arm 100%, total 60..120): rate 24/24 = 100% ✓
  but total 24, BELOW predicted range. SPLIT: rate
  CORROBORATE, quantity DIVERGE. Twin overestimated clean-arm
  yield; nff<=1 cells rarer than twin's model.
- BP3 (smear arm 100%): 495/495 class ✓. CORROBORATE, with
  carried caveat: in-scope 493-494 (Q37 §5c dist-arm
  unrecorded; Q38 cells fully in-scope).
- BP4 (split skew ~1:4 to 1:6): actual 24:495 = 1:20.6.
  DIVERGE (quantitative). Direction right (clean small
  minority, no flips, no mixed cells); ratio badly
  underestimated — steeper skew than R2's 48:241 (~1:5).
- BP5 (nff0 -> CLEAN): Q38 nff0 cell E5-12942 PASS-clean.
  CORROBORATE. Zero nff0 smears pooled.
- BP6 (tc7+nff1: clean if filled): E5-12693 FILLED and
  PASS-clean. CORROBORATE. G2 framing leg closes on the
  twin-predicted side (decoder grade still owed lane-side).
- BP7 (POOL-CONFIRMED >=500 zero exceptions, numbers support
  promotion): verdict POOL-CONFIRMED exactly as predicted.
  CORROBORATE. Grade went further than twin's hedged
  "eligible for consideration" (see §4).

Score: 5 corroborated (BP1/3/5/6/7), 1 split (BP2),
1 diverged (BP4). Both misses quantitative (clean-arm yield,
skew ratio), zero rule falsifiers: every cell lands on the
R2-rule side. No arm flips, no mixed cells, no exceptions.

## 4. R59 CROSS-CHECK (VERDICT-R59.md direct)

- R59 §1 Q38-fold numbers (519/500, 24/24, 495/495, 0 splits,
  pins 2/2, 517-518 in-scope caveat, G3-CLOSED, leg-2
  SATISFIED) match Q38 log EXACT. Converge, no fork.
  Twin CORROBORATES the fold arithmetic.
- R59 §2 TWIN-R3 fold (4/4 blind vs Q36, R55-flip-audit SOUND,
  bar-identity DIVERGE-NOTE G6): sibling-lane record,
  same-direction (blind corroboration holds); never re-graded
  here. G6 census leg CLOSED via Q38 pool — consistent with
  BP7. Twin-neutral on the bar-identity ruling, recorded.
- R59 §3 T5-R6: R2 STRUCK both legs; band already
  SELECT-CONFIRMED (R55-§1a). Verdict-lane scope ruling;
  twin's BP7 predicted numbers supporting promotion —
  actual outcome meets-or-exceeds. No twin tension.
- Mailbox tail (REFRESH152-156 + #111 staging): R152-R156
  rows split-3+0 intact, #111 records R59/Q38/TWIN-R3/G3
  same-substance, append-only holds, zero emission legs.
  Converges, no fork, no DEF-2-relevant new info.

## 5. POOL-VERDICT POSITION

POOL-CONFIRMED (519/500, both arms 100%, 0 splits):
CORROBORATE. Twin blind-predicted confirmation with zero
exceptions from R2's rule alone; actuals deliver exactly
that. Twin's quantitative misses (clean yield, skew) touch
only census shape, never rule substance.

## 6. Gaps / oweds

- G2 (narrowed): framing leg CLOSED (tc7+nff1 clean, +1 cell,
  pooled nff1 = 35). Decoder-lane grade of 24 clean
  candidates still OWED (lane-side, Q38 §5).
- G3 (pool leg): CLOSED 519/500. Dist-exclusion pass still
  owed lane-side (R59 §1e); twin-neutral.
- G4 (carried): mailbox verified through R156 zone (L5274+);
  later rows unseen. Zero emission legs, no DEF-2 impact
  expected.
- G5 (carried): (10,k)->SELECT values NOT twin-checked
  (band-rule scope only). Owed if twin lane extends.
- G7 (NEW, twin-owed): clean-arm yield model wrong (24 vs
  60..120, skew 1:20.6 vs 1:4-1:6). Twin owes a recalibrated
  yield prior if it predicts census shape again. Rule
  predictions unaffected (5/7 + split-rate clean).

## 7. Twin verdict

Band pool rule HOLDS at 500-scale on twin-blind predictions:
5/7 corroborated + 1 split-rate-corroborated, 1 quantitative
diverge, 0 rule falsifiers in 519 pooled cells. Second-vendor
claim EXTENDED to the pool verdict: POOL-CONFIRMED
CORROBORATED. No spec-edit tension; no G-gate implicated.

READS: R2 (pre-lock) + Q38-full + R59-full + mailbox-tail.
1 write (this file). No LZMESH/contact. TWIN-BLESSED-R4-CLOSED.
