# RES_W5 — flushed. 20 sweep + termcensus 8. logs/w5.log,term.log

5a/5b term-2 (last-token census, 8 multi/single-block streams, 17 COMP blocks):
- E00: ALL 8 blocks single c0 (newd=0 rep=0 len3=0, lit_short=3 esc). Universal term-2.
- E01 noise (rand-a8): b0 (NON-FINAL) + b1 both c0. Term-2 in non-final ✓.
- E01 text: lasts 0x3f (newd len5=31 esc) ×4, 0x2a (newd len5=10) ×1. NO term-2 — real-match endings.
- E01 matchdist + E05-final: last 0x47 (rep0 len-esc long match). Real-match endings.
- P1 X-as-stated → REFINED RULE (stronger): term-2 (c0-shape) emitted IFF block ends with uncovered literals (noise/E00); match-tiled endings (text/matchdist) end with the real last match, no terminator. S5.3.a's "if any source remains uncovered" is load-bearing.
- P2 P: term lit_short=3 esc (trailing lits ≥3 in all term cases).
- P3 P: per-block rule (non-final noise b0 = c0; text non-finals consistently match-tiled). Final-only theory REJECTED.
- P4 P: B2 esha=e599fb7f ✓, B4=25fa578ce4621f9b ✓.
- Items (19) CLOSED-as-refined, (20) CLOSED. Bonus: +2 OVER-clamp (W4) = term-2's len-2 match past ds, clamped. First-token note: E05b0 first=e1 (newd mlen=3!) vs E01b0 first=ff — E05 takes short newd matches E01 won't (parse diff).
- P-cap: 17/17 last-tokens classified, 0 unclassified.

5c tail-COMPRAW (tails 0/150/300/450/600 @500K):
- P5 P: nblk=2 const; b0 bytes identical all 5 (prefix-stable); finals COMP. P6 P: elen 12851→13450, slope +150/150 ≈ 1.0 (0.96..1.03); litc−tail = 4 const ×5.
- Item (21) CLOSED (≤600: no flip; threshold >600 or none).

5d generality: P7 P (litc−tail 341/341 s2, 339/338 s7; single COMP ×4). P8 P (0.08%, 0.24% <5%). Item (22) CLOSED.

5e raw-split: P9 1/3 X: E1 single COMP (no RAW); E2 has RAW b2 (ds=3852 = final rand tail); E3 all-COMP. Fallback fires only when trailing-rand block loses COMP-vs-RAW (E2), else absorbed (E1/E3). P10 P: ds 35512/60636/3852/103852 none 5000k — budget-driven, seg-blind. E2/E3 b0/b1 prefix-identical ✓.
- Item (23) CLOSED: fallback is per-block COMP-vs-RAW economics, not seg detection; splits budget-driven.
