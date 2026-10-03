# DROP-r17-tL9-gate1 (D20 GATE n=35 SHIP: +6.0 flagship SEP, 0 slower)

lane: r17-tL9 | D20 c9f8cefd vs tip c5ed7082. Air gate runs=5 (5x7),
load 1.20-1.26, all gates PASS, pins PINS-OK, warn 0/0. commit 5b706d879.

## verdicts (24 cells, n=35/35)
- tL9e +6.0% SEP-faster (82.54->87.47). bar: >=5 + 0 slower => SHIP.
- tL1e +0.1 / tL5e +0.2 / mL1e +0.7 / mL5e +0.7 / mL9e +2.3 OV.
- dec + zeros OV. 1 SEP / 23 OV / 0 slower.
- recompute EXACT (med-ns 3.029->2.858, bands separated, sizes 79169=79169).

## bytes (D20 in tree)
d77 57904/0, FULL 12784/0, HOLD 3008/0, FRESH 3008/0, units 1076/6/0 x2
IDENTICAL, smoke 1232/0 x2 PASS. Air RELEASED 06:10EDT (load 1.69).

## consumes
- DROP-r17-tL9-air6 (own; prescreen baseline).
- ANSWER-r17-tL9-1 FORMAL (memo; flood exclusion => hunt outside flood).
