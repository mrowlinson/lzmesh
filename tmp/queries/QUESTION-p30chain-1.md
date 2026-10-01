# QUESTION-p30chain-1: g6big-interior store readability (oracle take-source decode)

lane: p30-chain | base: lanes/lane-4 @e4d30839 | step: G6BIG adjudication
need: BEHAVIOR beds + numbers, hardest first:
  (a) does any ORACLE take (e05/e09) consume a big-tier (5B/7B) resident
      written at a dist-1 run interior (src[i]==src[i-1], runlen>=2)?
      take-dump cells + take#s, or a bedded NEVER.
  (b) duel-cover: do such big-interior residents ever PARTICIPATE in a
      random->periodic boundary duel (the DIV67 emb-periodic shape) on
      either side — even when the take itself is duel-decided elsewhere?
shape: e05/e09 cells with dist-1 runs len>=2; big-tier slot resident R
  written at run interior; later query Q reads slot(R); oracle TAKE@Q
  with dist == Q-R (read proven) vs MISS/other-dist; duel @Q with R as
  a compared leg (participation proven).
tried: ANSWER-p29mf-1 sec3 mask drill: g6big-only skip 0/758 DIV
  (knob predicts, never ships; lane FULL-gates first-hand). HINT-P29-
  MFCHAIN sec3: DIV67 <=> EMBEDDED periodic, diverge ONLY at boundary
  duels L>=128 — any skip needs duel-cover proof, not take-IDENT alone.
  Port-side take inventory is lane-bedded (take-trace knob, local).
exhibits: g6_store_big = H1 big-only lit-gap-window stores (small
  untouched); g6-full 26/758 e05 load-bearing vs g6big 0/758.
constraint: answers derived (beds+numbers), never transcribed. NEEDS honored.
