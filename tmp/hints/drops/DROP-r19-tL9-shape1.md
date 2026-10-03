# DROP-r19-tL9-shape1 (H9-tip -O2 -g shape: best 22 / :0 19 / S2-drain 17 / flood 12 / peek 12 / duel 5)

lane: r19-tL9 | tip abdcc25b9 (H9-sink in tip) | text-256k L9 enc.
rig: -O2 -g bench warn0 NVME shape/, sample 10s/2500reps, recon EXACT 2500/2500 m0=79169.

## shape (parse leaves under u37_build, n=5315; enc 6903, parse 77%, build-tail/huff 16%)
- 14050 u37_best-call 1167 (22.0%)
- :0 unattributed 988 (18.6%; inlined span/store bodies + spill scaffolding per drill1)
- 14161 S2 t4-drain (peek-drain, inlined body) 925 (17.4%)
- 14409 i5_flood-call 662 (12.5%)
- 14199 slot_best_r1 (peek) 614 (11.6%)
- 14276 t4_hash_win duel 280 (5.3%)
- 14013 parse-top-memset 204 (3.8%)
- YF-mark ~85 (1.6%; residual outline-call floor, no hunt)
- 14175/14294 rep_best_r1 (peek n1) 82 (1.5%; best-internal rep leg inside best-call)
- rest: O4-cond/toks/directs/malloc tails.

## reads
- STABLE vs R18 D20-shape (best 23.7 / drain 18.8 / :0 16.0 / flood 11.0 / peek 10.8 /
  duel 5.0 / memset 4.0 / YF 2.7): H9-sink reshapes shared codegen but tL9e live order
  UNMOVED (all within sample noise). stack math carries over.
- build-tail 1112 (16%: h3_multi + p16_huf_emit): shared-emit, all-levels, pack-wave
  territory; PARKED (flagship-specific levers live in parse; L5-neutrality risk).
- next: context censuses on the three load-bound aggregates (rep-hit ctx / duel-win ctx /
  peek-flip ctx) hunting S7-class skip conditions + SIMD -S probe + memo Q3 span floor.

## consumes
- DROP-r18-tL9-shape1 (D20 shape; repriced here on H9 tip) | DROP-r17-tL9-drill1 (:0 + D1/D3).
