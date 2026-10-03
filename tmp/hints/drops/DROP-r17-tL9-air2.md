# DROP-r17-tL9-air2 (D11-alone prescreen: L9 -0.6 OV + 2 slower => D11 KILLED)

lane: r17-tL9 | D11-alone 0b5f1d2f (sc-guard only) vs tip c5ed7082.
Air prescreen pid 62526, load 1.11 flat, n=6, pins PINS-OK, warn 0/0.

## result
- tL9e -0.6% OV (82.21->81.73). NO flagship gain (inlined score ~free).
- tL1e -3.1% SEP-slower / tL5e -3.7% SEP-slower (codegen, +1 branch).
- D11 KILLED (pure loss). STACK1's +2.0 decomposes as D15a/interaction.

## reads
- ~1-2% effects on u37_parse are uninterpretable (codegen swings >=3%;
  mL1e +3.3 zero-functional-delta precedent in air1). lottery band rules.
- only >=5%-class work cuts can ship. next: D16 YF-inline (~+6% priced).

## consumes
- DROP-r17-tL9-air1 (own; STACK1 decomposition baseline).
