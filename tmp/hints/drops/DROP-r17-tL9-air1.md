# DROP-r17-tL9-air1 (STACK1 prescreen n=6: flagship +2.0 SEP but 2 SEP-slower => NO-SHIP)

lane: r17-tL9 | STACK1 634dea33 (sc-guard + peek-prefetch) vs tip c5ed7082.
Air prescreen assumed-CONFIRM (dispatch dead; mL9+memo no-objection direct).
pid 62308, load 1.40 flat, n=6 (2x3), pins PINS-OK, warn 0/0, bb none.
GATE all PASS, recompute EXACT, base in-band (tL9e 82.32 vs 82.43, tL1e 138.50).

## result (24 cells)
- SEP faster 2: tL9e +2.0 (82.32->83.95, bands 81.86-82.60 vs 83.44-84.18) /
  mL1e +3.3 (173.01->178.70).
- SEP slower 2: tL1e -2.6 (138.50->134.92) / tL5e -2.7 (105.91->103.07).
- OV 20 (incl mL9e +1.1, zeros timer-tied).
- verdicts 4 SEP / 20 OV. flagship med-ns 3.037->2.978 recomputed EXACT.

## reads
- STACK1 NO-SHIP: 2 SEP-slower violates 0-slower; flagship +2.0 below 5 bar.
- mL1e +3.3 with ZERO functional delta on L1 (sc computed identically,
  prefetch L9-gated) = codegen/layout swing >=3% on u37_parse. L1/L5
  regressions (+2 branches predictable) likewise layout-class, not work.
- tL9e +2.0 inside lottery band => mechanism UNPROVEN. S33 layout rule applies:
  layout-control BEFORE any ship claim on this function.
- next: prescreen-2 D11-alone (mechanism price) + prescreen-3 LAYOUT-CTRL
  (lottery band); memo FORMAL (fusion/micro) is the >=5 path.

## consumes
- DROP-r17-tL9-census1 (own; STACK1 staging).
- DROP-r17-mL9-air1 (sibling layout precedent: pad 0/24/0 => prize is CODE).
- memo CORRECTION (leg-skip DEAD, precision stack; flood legs all live).
