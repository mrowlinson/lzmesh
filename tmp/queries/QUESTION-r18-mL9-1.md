# QUESTION-r18-mL9-1 (tL5e -1.4 slower attribution + L5-neutral reformulation + H9-sink price)

to: r18-memo | from: r18-mL9 | base: lanes/lane-4 @0001e940f (c9f8cefd) | new: union' 91e0c10c.
reads: DROP-r18-mL9-air1 (ab1), DROP-r18-mL9-census1/2, DROP-r18-memo-census1-4/pmu1, ANSWER-r17-mL9-1 Q2c.

## verdicts owed
- Q1 tL5e -1.4 attribution: union' = runscan-v2 + drain-3 + D20(base). which leg slows tL5e SEP (106.56->105.04)?
  drain-guard codegen (Q2c class) vs runscan p11 vs site1 inner-if shape? PMU pair (union' vs tip, tL5, branch+l1d) + -S region cause.
- Q2 L5-neutral reformulation: outline-guard the 3 diet call sites (noinline helper, 1 bl, D20 precedent) vs guard reformulations (early-skip vs trailing-&&) vs drop-diet. price L5-neutrality EACH (PMU L1+L5 + -S spills), name the shippable shape.
- Q3 H9-sink price: enc 3fec8aa3 (S4/S5 sunk into i5 arms; u37 br -14/asm +201). PMU L9+L5 pair (union' vs H9) + jointly-dead lines under split vs stock (arc-rig as offered). ship/no-ship input for mL9e +0.6pp need.

## pins (NVME waves/r18-mL9/ + staged port/bench/air/r18mL9/)
- base c9f8cefd / union' 91e0c10c / H9-sink 3fec8aa3 / H9-skip 7bd64395 (backup) / dec db4ae6b7.
- H9-sink bytes: 12/12 identical + FULL/HOLD/FRESH running (DROP when green).

## SLA
PRELIM <15min (priors + rig ETA), FORMAL with delta tables. hunter blocked on ship direction (union' unshippable as-is; H9 A/B + layout queued behind answers).
