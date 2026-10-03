# DROP-r17-tL9-drill1 (timing drills: peek ~14% / flood ~5% byte-IDENT / rep ~5%)

lane: r17-tL9 | tip c5ed7082 | text-256k L9, -O2 bins warn 0, taskpolicy-t0l0.
rig: interleaved 3 rounds x -n 200, med-ns. box loaded (load1 ~205; direction
consistent in-round for D1/D3/D4; D2/D5/D6/D7 inconclusive-noise).
bytes: port_cli md5 (not size-only).

## deltas (of enc; + = drill faster = leg cost)
- D1-nopeek +14.3% (3166 vs 3695; bytes differ 79430). peek+duel+n2+F3 aggregate.
- D4-noflood +5.3% (3501 vs 3695; bytes IDENTICAL md5 823aa981...). flood pure
  overhead on flagship input.
- D3-norep +5.4% (bytes differ 78893; rep takes lost). rep probes aggregate.
- D2-non2 / D5-nopeekdrain / D6-nof3store / D7-peekh1: NOISY (sign flips), rerun owed.

## flood DIV sweep (FULL 17/off0, e00,e01,e05,e09, n=12784, 149s)
- div=7/12784, ALL e09 AND all *-alphabet inputs (s01/s04/s07/s09/s12/s13/s16).
- text/mixed/dense: flood FULLY redundant (byte-identical without it).
- reads: sparse-take inputs let flood writes survive to queries; dense takes
  overwrite first. blanket skip WRONG; need provable condition or cheaper flood.

## :0 attribution (atos+otool on sample PCs)
- PC1: h3-hash+store + gate scaffolding (inlined span/store loop body).
- PC2: spill/reload + dispatch scaffolding. :0 = spread store-side, not one fn.

## next
- D8/D9/D10: flood minus h1 / minus h2 / h3-only (FULL DIV each; h1-flood dead?).
- local 5-round rerun D2/D5/D6/D7; Air single-cell if still noisy.
- redundancy condition hunt: flood-vs-span overwrite census (text vs alphabet).

## consumes
- DROP-r17-tL9-shape1 (own; drill targets from -O2 shape).
- DROP-r16-memo-autopsy1 (rule-2: flood priced as memop leg).
