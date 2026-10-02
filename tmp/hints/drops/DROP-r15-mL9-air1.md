# DROP-r15-mL9-air1 (ab1: flagship +3.2 OV; L1s +9.7/+6.6 SEP unpriced; 0 slower)

lane: r15-mL9 | 3-layer d4060747 (runscan-v2 + G1 + empty-drain) vs tip 992a8804 | Air ab1 n=35 (pid 41215, prescreen).
gates: GATE 12/12 (10+2 warmup), rows 168/168 x12, load1 1.04 flat, pin t0l0, warn 0/0, bins base 2d588534 (== tl1 base bin: same staged tip bytes, expected) / new c0afce8f, CMP-EXACT local, sizeDIV 0/840, all bases in-band vs R15 matrix.

## numbers (rel% within-run; flagship gap-pp vs R15 apple 296.91? recompute at land)

- mL9e FLAGSHIP: 104.95 (100.76-105.66) -> 108.32 (104.62-109.46) = +3.2% OVERLAP (bands touch).
- tL1e: 128.80 -> 141.32 = +9.7% SEP (35/35, tight bands). mL1e: 175.32 -> 186.85 = +6.6% SEP.
- mL5e: 131.86 -> 137.97 = +4.6% SEP (medians EXACT == R14 v2-alone: G1/drain add ~0 here).
- tL9e +2.0 SEP / tL5e +1.0 SEP. rest 19 OV (zeros/dec ~0, mL9d -3.0 OV noise).
- verdicts: 5 SEP all opt-faster / 19 OV / 0 SEP-slower.

## read

- L9/L5 ~= R14 v2-alone levels (+3.2/+4.6/+2.0/+1.0 vs +3.6/+4.6/+1.4/+1.4): G1+drain add ~0 on flagship path (drain +0.5-1.0 price NOT visible; g1 +0.4-0.6 NOT visible).
- L1s jumped (tL1e +0.9OV -> +9.7SEP / mL1e +3.2OV -> +6.6SEP): UNPRICED (7x over g1 price). superadditive/fetch-interaction suspected (same wave as tl1 T2+S4 6-10x-over).
- decomposition ab2 (G1-alone 3f930821 vs tip, corpus 12/12 + FULL 12784/0 green) submitted to attribute L1 (G1-mech vs interaction/layout).
- verdict PENDING ab2 (flagship below bar either way; L1 story decides HOLD-note vs land-union input).
