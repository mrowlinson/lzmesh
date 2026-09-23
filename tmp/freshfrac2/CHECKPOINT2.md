# CHECKPOINT freshfrac2-2
- U2 CLOSED (E05 fresh-current vs fresh-next, ladder layouts, byte-verified):
  d1: LAZY L4..60 all-m (m>=0! defers at margin ZERO (d128-20 vs d1-20)). L3: Mp uneconomical (3 cheap-lits tie match: literal; NOT minlen).
  d8: LAZY L<=5, NOLAZY L>=6 (m=8): L* 5|6. (L6..14 orig-gap structural shadow; L6-8 via ladder2 NOLAZY.)
  d64: LAZY L<=7 (m=8; m-floor (1,8]@L7 (0,8]@L5), NOLAZY L>=8 (m to +48!): L* 7|8 + margin floors.
  d127-7: TAKE (m+9). d48-8: DEFER (m+1!). NO upper-L cutoff (d1->60). S5.8.3 (>39-take) REFUTED E05.
  Finder: prefers larger-d/older on ties+shorter (d48-8>d8-10, d127-7>d1-8, d48-3=d8-3 tie->d48); post-defer takes chain-head; rep3 never probed (new emitted for rep3-dist!).
- TODO: U3 rep minima, U4 d9..40, U5 gap2+costs, U6 E00/E01, U7 xblock.
