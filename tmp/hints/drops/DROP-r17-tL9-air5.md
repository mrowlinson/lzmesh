# DROP-r17-tL9-air5 (D18 prescreen: flagship +5.7 SEP, L1/L5 slower — piggyback D20)

lane: r17-tL9 | D18 (D16h+prefetch) 74c8be01 vs tip. Air prescreen, n=6,
pins PINS-OK, warn 0/0, FULL 12784/0.

## result
- tL9e +5.7% SEP-faster (82.08->86.75). ABOVE BAR.
- tL1e -2.9% SEP-slower / tL5e -1.1% SEP-slower (6th straight inline
  variant; prefetch guard +8 lines re-dirtied; spills +13 warned).
- D18 NO-SHIP (2 slower).

## reads
- prefetch marginal confirmed (+1.3 over D16h 4.4): REAL gain, toxic guard.
- 6/6 inline-parse patches slow tL1 (-2.6..-3.1 tight): systematic.
- D20 = D16h + drain-piggyback prefetch (c9f8cefd, FULL 0, 1 prfm):
  zero new L1/L5 branches (existing L9-only arm), parse -9 lines,
  spills 1292 < base 1294. prescreen submitted. SHIP SHOT.

## consumes
- DROP-r17-tL9-air4 (own; D16h +4.4/0 baseline).
