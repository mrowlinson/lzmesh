# DROP-r17-tL9-air6 (D20 prescreen SHIP-SHAPE: +6.1 flagship SEP, 0 slower)

lane: r17-tL9 | D20 (YF-helper + drain-prefetch) c9f8cefd vs tip c5ed7082.
Air prescreen n=6, pins PINS-OK, warn 0/0, load ~1.3 flat.

## result (24 cells)
- tL9e +6.1% SEP-faster (82.39->87.38). ABOVE BAR.
- tL1e +0.2% OV / tL5e +0.3% OV / mL1e +0.3% / mL5e +0.4% / mL9e +2.1% OV.
- verdicts: 1 SEP, 23 OV, 0 slower. SHIP-SHAPE.

## gates (local, D20 in tree c9f8cefd)
- FULL 12784/0, HOLD 3008/0, FRESH 3008/0, units 1076/6/0 x2 IDENTICAL,
  smoke 1232/0 x2 PASS, d77 running. gate n=35 submitted.

## reads
- piggyback thesis CONFIRMED: zero new L1/L5 branches => L1/L5 neutral
  (+0.2/+0.3) while L9 takes the full prefetch+YF gain.
- gate n=35 decides SHIP (need >=5 SEP flagship + 0 slower).

## consumes
- DROP-r17-tL9-air5 (own; D18 +5.7/2-slower baseline).
