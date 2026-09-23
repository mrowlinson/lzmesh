# WAVE F3 predictions (hash-vs-position, FINAL probe, pre-run)

F7b: reseed keeps vector (5,6 miss) → takeability = f(needle) or f(position)
(both same in F7b). F7c (3 cells): SWAP needles 0↔5 (heads+queries):
swap-take + swap-ko0 + swap-ko5.
P-F7c: NEEDLE-HASH: miss follows needle 5 to position 0 (swap-ko0 no-op
  Δ≤2B; swap-ko5 hurts >20B). If POSITION: miss stays at 5 (swap-ko5
  no-op). d=6 throughout (6/8 take either way).
All MOK=1 term=1.
