# DROP-r16-mL9-air2 (Air ab2 n35 RUNSCAN-vs-base + bisection + gap-share pp)

lane: r16-mL9 (finish-mL9) | base c5ed7082 vs runscan-only e52c9f60 |
Air prescreen, load 1.24-1.30, n=35, PINS-OK, warn 0/0, AB2-RC=0,
pulled first-hand. Air RELEASED 01:25EDT (remote clean, tL9 next).

## ab2 (first-hand)

SEP faster (2): text L5 enc +1.6% (106.52 -> 108.23),
mixed L5 enc +4.9% (132.70 -> 139.20). SEP slower: 0.
notable OV: mixed L9 enc +4.0%, mixed L1 +3.6%, text L1 +1.2%.

## bisection (union ab1 vs runscan-only ab2, both n35)

- mixed L1: +3.6% OV -> +9.5% SEP (drain superadditive w/ runscan)
- text L1: +1.2% OV -> +4.7% SEP (drain adds)
- mixed L5: +4.9% SEP -> +5.5% SEP (drain adds ~+0.6)
- text L9: +1.2% OV -> +1.0% SEP (level same, bands differ)
- text L5: +1.6% SEP -> -0.5% OV (drain costs; OV, no harm)
- mixed L9: +4.0% OV -> +3.7% OV (same, below bar)
union dominates runscan-only (4 SEP vs 2 SEP, 0 slower both).

## gap-share pp, BOTH convs (ab1 opt medians MiB/s vs Apple)

vs R16 RANKED: mL1e -62.3 -> -59.0 (+3.3pp); mL5e -62.1 -> -60.1 (+1.9pp);
tL1e -57.1 -> -55.1 (+2.0pp); tL9e -63.7 -> -63.4 (+0.3pp);
mL9e -64.7 -> -63.2 (+1.5pp, OV).
vs R15 gaps: mL1e +3.1pp; mL5e +2.4pp; tL1e +5.4pp; tL9e +1.4pp; mL9e +1.5pp.

## verdict track

union 4 SEP faster / 0 slower; bar needs >=5 SEP flagship -> HOLD
(bank 0e5d9667; no harm; mL9e +3.7% OV below bar, same as R15 HOLD).
final verdict after d77-prescreen NEW=0 close.

## consumes

- DROP-r16-matrix-1-matrix (R16 RANKED Apple medians+gaps, exact table).
