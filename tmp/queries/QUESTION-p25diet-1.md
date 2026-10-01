# QUESTION-p25diet-1 (ASK: staged predicate-hunt + shadow scope for PEEK-trim kill verification)

lane: p25-diet | cell: FULL-corpus PEEK-trim pin set (399 DIV / 624 readers)
filed: 2026-10-01 ~04:45 EDT (consumes HINT-P25-PINCELLS + ANSWER-p24fixed-3)

## Need (behavior-only, counts/bytes, memo-local, no Air)
CONSUMED: PINCELLS verdict NO SAFE TRIM (full 399 / nc 381 / cw 126 DIV, all e09;
overlap cur-only 273 / both 108 / chal-only 18) + Tier-B 847 live / 569 served
(sel 4/5/7 only, legs h1/h2/h3, dist 2..35 med 8) + PEEK-SHADOW s2002-n1025
(served==0 DIV, sub-threshold win shadows len20/dist20) + SPAN/LAZYPRE/FLOOD
live lists + guard channel 0/399 empirically void (structurally open).

ASK (staged predicate hunt): which input-legible and/or duel-log features
cover the 399 DIV vs the 225 benign rd4>0 readers (served==0, IDENT under
full removal)? Wanted: (a) feature table (pattern/nbytes/duel-outcome mix/
TC-skip rate/hit4 presence) DIV vs benign; (b) shadow scope: how many of the
399 (or 225) show shadow-shape (sub-threshold peek leg-win losing take-gate)
vs served-take shape — is DIV<=>served>0 92/93 the only exception, or do
un-drilled FULL DIVs hide more shadows? (c) narrowest conditional rule you
would test next (shadow-aware, not duel outcome), with predicted DIV count.

## Tried
My lane: verifying the 399 independently (own NOPEEK knob from base port
sources, not memo probe; base-vs-nopeek byte compare on pin + benign sample);
designing no trim until the block is re-derived. No diet variant exists yet.

## NEEDS honored (PINCELLS N1/N2/N3')
- N1 (diet-variant FULL gate): HELD — no diet variant exists; gate fires only
  if independent re-derivation finds a surviving trim shape.
- N2/N3' (Air timing + sub-40 per-class): STAND — no Air used by this lane
  unless a gated diet variant emerges; counts LOCAL only.
- N3 (text-256k anchor): FILED by p24-fixed (job24a base 45.33 n=70); reused.

## Exhibits
HINT-P25-PINCELLS.md + ANSWER-p24fixed-3.md (lanes/p25-memo evidence);
my re-derivation evidence lands in tmp/p25diet/ on lanes/p25-diet.
