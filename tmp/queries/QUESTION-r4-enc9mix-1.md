# QUESTION-r4-enc9mix-1: mixed-L9 oracle take census + L9-vs-L5 take-identity

lane: r4-enc9mix | base: lanes/lane-4 @88cda9ac1 (verified, drift 0)
cell: mixed-128k enc L9 (-77.5%, #1 gap; port 66.67 vs Apple 296.91 in-proc)

NEED (oracle-side behavior beds + numbers, hardest first):
(a) oracle take census on mixed-128k L9: takes/B, take-length histogram
    (mean/p50/p90/max), rep-vs-fresh split, mean lit-run between takes.
    Same-shape L5 control (mixed-128k L5) for the L9-delta.
(b) oracle L9-vs-L5 take-identity on mixed-128k: share of takes with
    identical (pos,len,dist-class); list of non-identical take positions
    (m + both takes). Purpose: whether L9's extra index work changes takes.
(c) oracle take DISTANCE distribution (mixed-L9): p50/p90/max + share with
    dist<=19 / <=256 / <=4K. Purpose: sizes span/flood volume relevance
    (port eagerly indexes every pos; oracle reach decides the ceiling).

SHAPE: bench corpus mixed-128k.bin (sha per corpus pins), e09 + e05 sels.
COORD: text-256k twin is QUESTION-r4-enc9text-1 (same (a)/(b) on text);
bed both corpora in one rig if cheap, report mixed columns + mixed-vs-text
delta verdicts here.

TRIED: R3 xctrace is text-L9-only (flood 15.8 / peek-drain 13.4 / queries
21.7% self; LANE-R3-ENC9 §2). R2 duel census (ANSWER-r2enc9-1): mixed-L9
duels 5590 vs text-L9 31948 (5.7x fewer) — mixed parse profile differs
structurally; text-derived prizes do not transfer unbedded. Port-side
mixed counts I bed locally myself; oracle side needs memo rigs.
Do-NOTs respected: no store diets (P25-P28 dead), no duel-math shaves
(sb-duel 1.0%, R3-killed), no flood elision (take RED LIVE=266, CLOSED),
no runskip/narrow-peek re-bed (P29 dead).

EXHIBITS: u37_parse + i5_flood/i5_span drain window [fup,ins); LANE-R3-ENC9
(F1 flood-guard killed 0/24 — flood inner-loop load elision moved nothing).

CONSTRAINT: answers derived (beds+numbers), never transcribed. NEEDS honored:
N1 FULL NEW=0 byte gate on any variant (prescreen batteries committed);
N2 Air medians adjudicate timing (no timing here).
