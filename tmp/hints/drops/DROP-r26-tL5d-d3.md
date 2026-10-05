# DROP-r26-tL5d-d3 (D3 octave BEDDED but PGO-UNFUSES: outline 10.6K-line replay vs tip comp_block mega-fn; probable stack-collider, 1 arm to confirm; D1-stack fusion-clean)

lane: r26-tL5d | flagship tL5d-DECODE | base 3acc740e6.

## mechanism (rotating-lane octave; replay ~40%)

- didx&7 is a perfect rotation (new-leg always dist_used++, rep never). Octave: 8 new-tokens with lanes fixed 0..7, ring b0..b7/p0..p7 in regs (kills bitpos+lane L1s on suffix-addr chain), yK const-index (latency hidden). Guard ti+8<=tok_n + dist&7==0 + all-lanes-nonNULL. Rep = sole bail (pure redirect before lit; fallback = original body verbatim). All else inline (escapes, slow-suffix, memcpy/match_copy, wblk/C13/clamps).
- bytes: 12/12 MATCH + roundtrip + rc-match (d3-alone + full B1B2a+D1+D3). mutants 1800: 870 ok + 930 refuse, 0 mismatch. warn0.

## fusion kill (first-hand -S, T0 recipe local PGO)

- tip-PGO: comp_block mega-fn present, replay/substream fused (concur FORMAL-Q2).
- full-PGO (with D3): NO comp_block; outline replay 10.6K lines; decode calls it (1 bl). Octave size defeats fusion heuristic.
- b1b2ad1-PGO (D1-stack, NO D3): comp_block mega-fn PRESENT, fused. D1-stack is the clean vehicle.
- verdict: D3-stack probable collider (fusion loss vs chain gain, sign unknown) -> 1 prescreen arm (d3pgo-vs-tippgo std+warmed) to confirm + bank datum. D3-code arm dropped (not ship math).

## consumes

- DROP-r24-tL5d-prof1 (40%) + ANSWER-r24-tL5d-2-FORMAL (fusion largest share) + DROP-r26-flex1-cellweights1 (text 75%, tL5d run-spread 6us) + own PGO -S x3.
