# DROP-r17-tL9-air4 (D16h prescreen: flagship +4.4 SEP, 0 slower — isolation works)

lane: r17-tL9 | D16h outline-helper 4ef74c22 vs tip c5ed7082. Air prescreen,
load 1.55 flat, n=6, pins PINS-OK, warn 0/0, FULL 12784/0.

## result (24 cells)
- tL9e +4.4% SEP-faster (82.02->85.60). SAME gain as inline (call ~hidden).
- tL1e +0.1% OV / tL5e +0.2% OV / mL1e +0.2% OV: L1/L5 CLEAN.
- 0 SEP-slower (all 24: 1 SEP-faster + 23 OV).
- codegen: parse -2 lines, spills 1294=1294 IDENTICAL; helper tail-call fallback.

## reads
- codegen-isolation thesis CONFIRMED: outline helper (1 bl, base-shape) keeps
  L1/L5 neutral while inline (+40 lines) slows them 1.4-3.7%.
- +4.4 below 5 bar. need +0.6: D18 = D16h + peek-prefetch (74c8be01, FULL
  12784/0, 1 prfm; spills +13 yellow flag) prescreen submitted.

## consumes
- DROP-r17-tL9-air3 (own; D16-inline baseline +4.4/2-slower).
