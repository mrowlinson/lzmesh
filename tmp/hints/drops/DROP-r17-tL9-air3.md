# DROP-r17-tL9-air3 (D16 prescreen: flagship +4.4 SEP, L1/L5 slower systematic)

lane: r17-tL9 | D16 YF-inline c36f975a vs tip c5ed7082. Air pid 62728,
load 1.14 flat, n=6, pins PINS-OK, warn 0/0, FULL/HOLD/FRESH 0-div.

## result
- tL9e +4.4% SEP-faster (82.01->85.65). mechanism REAL (work cut).
- mL1e +2.2% SEP-faster. mL9e +1.9% OV.
- tL1e -2.8% SEP-slower / tL5e -1.4% SEP-slower. 3rd straight variant
  with L1/L5 slower (STACK1/D11/D16) => SYSTEMATIC codegen, not lottery.
- spills parity (base 1294 vs D16 1258 in u37_parse) => alignment-class.

## reads
- D16 NO-SHIP as-is (2 slower + below 5). mining shapes for L1/L5-neutral:
  D16b minimal-locals (d3d2c794, FULL 0) + D16d small-first (f5f4a9c6, FULL 0).
- L1/L5 execute zero new instructions (L9-gated arm); regression is pure
  codegen reshaping of shared u37_parse.

## consumes
- DROP-r17-tL9-air1/air2 (own; STACK1/D11 baselines).
- ANSWER-r17-tL9-1 FORMAL (memo; flood dead, hunt outside flood).
