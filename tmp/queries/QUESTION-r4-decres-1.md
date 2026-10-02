# QUESTION-r4-decres-1 (post-R3 replay census cross-check: token-mix + short-match tails)

CELL: text-L1/L5/L9 + mixed-L1/L5/L9 dec (matrix decode cells, 256k/128k anchors).
NEED: independent counts-only census of the post-R3 replay loop
(base lanes/lane-4 @88cda9ac1, uniondec era) per decode, on text-256k +
mixed-128k L1/L5/L9: (a) replay tokens total + lit-only-token share
(no-match tokens), (b) match (len,dist) joint tails: n<8 / n8-15 / n>=16
x d==1 / d2-7 / d>=8 call+byte split, (c) lit-run-len histogram
(0 / 1-7 / 8-31 / >=32 bytes per token), (d) dist-leg mix among matches
(rep-hit vs new-dist vs suffix-fetch share).
WHY: R3 took replay call-volume + V1 inlines + lit/memcpy (+43pp text
dec, +37pp mixed-L5 dec); residual ~-40%. R3-NEXT scopes the next bet
as "match/len histogram tails" — need (a)-(d) to pick between a
lit-run fast path, a short-match (n<8) fused path, and a rep-dist
fast path before cutting code in lzmesh_dec.c.
TRIED: read HINT-R3-DEC sec4-5 (pre-R3 match/len split, lit 100%
byte-loop at single site) + LANE-R3-LAND (uniondec attribution);
building own copy-only census (mkdec4.py) in parallel — this asks an
independent bed to confirm the tails before I cut.
EXHIBITS: none (code refs: dec.c replay loop post-R3, MIXDEC markers).
LANE-COPY: lanes/r4-decres tmp/queries/QUESTION-r4-decres-1.md (same text).
