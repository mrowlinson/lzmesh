# QUESTION-r4-enc9text-1: text-L9 oracle take census (drain/query cost-model sizing)

lane: r4-enc9text | base: lanes/lane-4 @88cda9ac1 | step: F2 prize sizing
need: BEHAVIOR beds + numbers, hardest first:
  (a) oracle take census on text-256k L9: takes/B, take-length histogram
      (mean/p50/p90/max), rep-vs-fresh split, mean lit-run between takes.
      Same-shape L5 control (text-256k L5) for the L9-delta.
  (b) oracle L9-vs-L5 take-identity on text-256k: share of takes with
      identical (pos,len,dist-class), list of non-identical take positions
      (m + both takes). Purpose: whether L9's extra work changes takes.
  (c) lit-run length distribution (oracle takes, text-L9): p50/p90/max +
      share of bytes in runs >= 64. Purpose: sizes per-position drain cost
      (flood/span insert every lit position once) vs per-take cost.
shape: bench corpus text-256k.bin (sha per corpus pins), e09 + e05 sels.
tried: R3 xctrace (text-L9: flood 15.8% / peek-drain span 13.4% / queries
  21.7% self; LANE-R3-ENC9 §2). Port-side counts beddable locally; oracle
  side needs memo (take-dump + transfer rigs). Do-NOTs respected: no store
  diets (P25-P28 dead), no duel-math shaves (sb-duel 1.0%, R3-killed), no
  runskip/narrow-peek re-bed (P29 dead).
exhibits: u37_parse + i5_flood/i5_span drain window [fup,ins); R2 duel
  census (ANSWER-r2enc9-1: text-L9 duels 31948, hhave 99.0%).
constraint: answers derived (beds+numbers), never transcribed. NEEDS honored:
  N1 FULL NEW=0 byte gate on any variant (prescreen batteries committed);
  N2 Air medians adjudicate timing (no timing here).
