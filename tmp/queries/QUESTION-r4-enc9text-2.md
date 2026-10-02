# QUESTION-r4-enc9text-2: h1-tier prize census (query-first + store-mirror cost)

lane: r4-enc9text | base: lanes/lane-4 @88cda9ac1 | step: F3 scoping (post-F2)
need: BEHAVIOR beds + numbers, hardest first:
  (a) oracle takes with len>=7 (h1-class) on text-256k L9: count + share
      of takes + share of matched bytes. L5 same-shape control.
  (b) port h1-tier win census on text-L9 (lane beds locally; memo confirms
      + transfers): among slot_best wins (cur + peek), split h1/h2/h3 by
      tier + EMPTY-slot rate at the h1 tier. Oracle transfer at h1-win
      takes (take-identity — text IDENT expects 100%).
  (c) narrowest counterexample cell (any corpus/sel, L9): a take whose
      bytes change if the h1 tier is demoted below h2 (strict-cascade
      order load-bearing), or verdict "none found in roster".
shape: bench text-256k.bin e09 (+e05 control); roster sweep for (c).
tried: R3 xctrace (queries 21.7% self; every query hashes+loads h1 first;
  every store mirrors h1: span/flood/direct/skipback). Port-side tier
  counts beddable locally; oracle side + roster leg need memo. (c) is
  exactness scoping for F3, never a heuristic ask: no reorder ships
  without FULL NEW=0 + a bedded load-bearing proof.
exhibits: slot_best cascade (enc.c:11577: h1->h2->h3 strict); ANSWER-r2enc9-1
  (text-L9 hhave 99.0%, duels 31948).
constraint: answers derived (beds+numbers), never transcribed. NEEDS honored:
  N1 FULL NEW=0 byte gate on any variant; N2 Air medians adjudicate.
