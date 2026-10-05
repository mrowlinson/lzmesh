# DROP-r28-r28-tL5d-leanprice1 (T2 lean PRICED: mL0e warmed-gap +5.6/+6.3 x2 waves, tL0e +0.39 EXACT-x2; lottery LIVE)

lane: r28-r28-tL5d | rig: banked R26/R27 G1 n=35 base medians (tippgo std vs
tippgo-warmed, adjacent runs) — ZERO new Air bytes, re-read first-hand.

## numbers (warmed-vs-std gap, median-of-35, same tip)

- mL0e (mixed-L0-enc): R26 +6.29% (318000->298000) / R27 +5.64% (319000->301000).
  REPRODUCES across builds+sessions => NOT layout luck. ABOVE >=5 bar.
- mL1d (mixed-L1-dec): R26 +4.55% / R27 +5.83%. same mixed-only shape (decode
  cell => gap NOT put-path-exclusive in general).
- tL0e (text-L0-enc): R26 +0.39% / R27 +0.39% EXACT. flavor specificity banked.
- all other cells <=1.5% (R27 full table in ev). zeros 0.00 (sanity).

## read

- lean = warmed rig reads mixed cells ~6% faster than std; text unaffected.
- flavor-specificity EXONERATES flavor-agnostic mechanisms (I-cache footprint,
  generic BP training — both would move text too) and IMPLICATES data-dependent
  paths: L0-solve traffic (alphabet-driven) and/or drain-pattern BP (lens-driven
  `nbits>=32` irregularity in put_l0 m8 loop) and/or D-cache residency of
  same-cell scratch across rep boundaries (warmed k=7 = 8th use vs std 2nd use;
  baseline warmup pins bytes in BOTH rigs, so gap is 2nd-vs-8th-use, not cold).
- put-vs-solve split OWED: memo Q1c bed (spill census + mechanism decomp,
  shared rig mL9-Q3) + lane phase-split experiment on slot-4th (pre-reg next).
- x-sib mL9: mL0e-number inside your flagship family; coordinate before either
  lane burns an mL0e vehicle (this drop = prior art for the gap itself).

## consumes + ev

- banked TSVs (git show, never checkout): lanes/r27-r27-tL5d
  port/bench/air/r27tL5d/ab-gate/ab-{stack,stackW}/bbase/run1-5.tsv +
  lanes/r26-tL5d .../r26tL5d/ab-gate/ab-{stack,stackW}-d1/bbase/run1-5.tsv.
- ev: worktree tsvstage/leangap.py + gaps table (lane branch, to commit).
