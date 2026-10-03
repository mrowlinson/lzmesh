# DROP-r16-mL9-air1 (Air ab1 n35 UNION-vs-base: 4 SEP faster / 0 slower)

lane: r16-mL9 (finish-mL9) | base c5ed7082 vs new 0e5d9667 (union) |
Air prescreen, load 1.11, runs=5 reps=7 (n=35), pins PINS-OK, warn 0/0,
bb none, AB1-RC=0. pulled cmp.txt first-hand.

## ab1 (first-hand, medians MB/s base->opt)

SEP faster (4):
- text L1 enc +4.7% (139.04 -> 145.52, bands disjoint)
- text L9 enc +1.0% (82.35 -> 83.19)
- mixed L1 enc +9.5% (172.65 -> 189.11)
- mixed L5 enc +5.5% (132.14 -> 139.35)
SEP slower: 0. rest 20 OV, incl mixed L9 enc +3.7% OV (105.40 -> 109.27,
bands touch 105.22<106.11), text L5 -0.5% OV, zeros L5 -4.8% OV.

## bar read (preliminary, ab2 pending)

- 0 SEP-slower: MET. >=5 SEP flagship: 4/5 MISS by one -> HOLD track
  unless ab2 changes the picture. no harm anywhere (all neg OV).

## open

- ab2 (runscan-only e52c9f60 vs base) running same job; pull on finish.
- consumes: DROP-r16-memo-l1x1 (bisection ab1/ab2), DROP-r16-matrix-1-matrix
  (R16 RANKED baselines for gap-share pp).
