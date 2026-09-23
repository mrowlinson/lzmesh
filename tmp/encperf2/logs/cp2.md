# cp2 CHECKPOINT — anchors reproduced (own inputs, 7 trials, min ns)

## verdict matrix (E05 vs E09, own seeds)
| input | E05 out | E09 out | delta | trat | verdict | ENCPERF.md cell |
|---|---|---|---|---|---|---|
| alpha2_64K | 12082 | 12019 | -63 | 1.54x | DIFFER | DIFFER -38 1.59x MATCH |
| alpha4_64K | 20108 | 19978 | -130 | 1.83x | DIFFER | DIFFER +9 REGRESS 1.45x (sign flips w/seed!) |
| alpha8_64K | 30419 | 29983 | -436 | 1.81x | DIFFER | DIFFER -423 2.26x MATCH (biggest win) |
| alpha16_64K | 38131 | 38056 | -75 | 2.05x | DIFFER | DIFFER -140 1.53x MATCH |
| alpha32_64K | 42736 | 42741 | +5 | 2.00x | DIFFER | DIFFER +8 REGRESS 1.69x MATCH (regress reproduces) |
| alpha64_64K | 49774 | 49774 | 0 | 2.04x | DIFFER (same size, diff bytes) | IDENT (boundary shifts w/seed: 64 flips) |
| alpha128_64K | 57529 | 57529 | 0 | 2.37x | IDENT | IDENT MATCH |
| alpha256_64K | 65542 | 65542 | 0 | 2.20x | IDENT (single RAW n+6) | IDENT MATCH |
| textwords64K | 18606 | 18738 | +132 | 1.56x | DIFFER REGRESS | DIFFER -14 1.74x (sign flips w/seed!) |
| textwords256K | 71867 | 71523 | -344 | 1.22x | DIFFER | DIFFER -48 1.04x MATCH |
| code64K | 17385 | 17335 | -50 | 1.54x | DIFFER | DIFFER 0 2.36x MATCH |
| code256K | 65810 | 65537 | -273 | 1.25x | DIFFER | DIFFER -6 1.41x MATCH |
| sparse256K | 259307 | 259307 | 0 | 1.81x | IDENT | DIFFER -4 (own sparse construction differs; noted) |
| sparse1M | 1036742 | 1036742 | 0 | 1.47x | IDENT | DIFFER -151 (same) |
| mix_1M | 264207 | 264207 | 0 | 1.50x | IDENT (own mix: fresh rand/chunk) | IDENT 62323B MATCH verdict |
| zeros64K | 27 | 27 | 0 | 6.43x | IDENT | IDENT MATCH |
| rand4K | 4102 | 4102 | 0 | 3.43x | IDENT | IDENT MATCH |
| text64K | 116 | 116 | 0 | 5.45x | IDENT | IDENT-class MATCH |

Repro: 12/12 DIFFER-or-IDENT verdicts match except sparse pair (construction differs)
+ alpha64 (boundary seed-shift) + 2 sign flips (alpha4, textwords64K: DIFFER both, sign seed-dependent).
Regress cases now 3: alpha32 +5, textwords64K +132, (ENCPERF alpha4 +9 not reproduced at own seed: ours -130).

## chosen anchors
- IDENT-A: alpha256_64K (trivial: single RAW 65542B, incompressible)
- IDENT-B: mix_1M (nontrivial: multiblock COMP 264207B IDENT on complex content)
- DIFFER-A: alpha8_64K (-436 biggest win)
- DIFFER-B: textwords64K (+132 E09-REGRESS; opposite direction from DIFFER-A)
- BONUS minimal: alpha64_64K (delta 0, diff bytes — most minimal flip)
- BONUS natural-small: code64K (-50)

Roundtrip: 1 all 36 cells. Walk term=ok all (see logs/anchors.log).
Next: (a) size sweep 10 sizes x 5 families (alpha8, textwords, alpha256, mix, +alpha64).
