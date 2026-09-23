# GAP-06 predictions addendum-3 — committed BEFORE round-4 probes run
Trigger: T2 MISS analyzed — ds=16 fills mid-tok2 with tok3 whole-remaining → C21
correctly fires (pred error, not model error). T6 tests clamp-3 inside LAST token.
R4-15 = one more raw-restore hunt (newD-before-RAW instance).

| cell | forge | pred ret | pred bytes | intent |
|---|---|---|---|---|
| T6 | 2-tok [07,07] lit1 len2 [05,05]: tok1→15, tok2 match14 →29. ds=26 (fill mid-tok2, overhang 3, none remain). fo=14 | 26 | 'A'*26 | clamp-3 last-token ACCEPT |
| T7 | same shape ds=15 (fills exactly after tok1, tok2 remains) | 0 | — | C21 exact-fill + remainder |
| R4-15 | enc('ABCD'×4000 + rand40K) E05; walk + roundtrip | roundtrip exact; mixed? | newD-before-RAW hunt |
