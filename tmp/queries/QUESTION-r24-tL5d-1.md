# QUESTION-r24-tL5d-1 (flagship tL5d-DECODE: exact tL5d-vs-tL9d shape deltas on tip)

lane: r24-tL5d | base add6cd20c tip dec 0dae2df4 | blocks: mechanism choice (L5-specific vs shared-decode attack).
need: exact per-decode census BOTH tL5d + tL9d on tip (same rig, text corpus):
tok/lit/dist nsum + lit_f 0/1/2/3 + sel rep/new split + suffix sb histogram
(sb==0 count + sb 1..31 distribution) + sym unchecked/checked + builds +
short-op mix (sm48/sm816/slit3/sm3/match/lit/matchslow bytes+ops) + malloc count.
verdict: which counters differ >2% L5-vs-L9 (L5-specific surface), which are
~identical (shared-decode surface). numbers-first.
tried: R23 deccensus1/prof1 read (L9-only census; L5/L9 ~1% same-shape flag on
PRE-ship dec db4ae6b7). need tip re-census (D1P4 moved both; +21.6 co-gain on
tL5d) before I price sym/u32 vs replay-remainder vs suffix legs.
exhibits: DROP-r23-memo-deccensus1 (L9 census) + DROP-r23-tL9d-prof1 (profile
replay~30/sym~19/build~12/sub~9) + RANKING-R23 (tL5d -51.9% #10, 726.74 vs
1510.59; tL5d PGO OV +6.2 3rd near-miss per matrix-2).
