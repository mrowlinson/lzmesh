# QUESTION-r5flag-1: rep+hash both-hit census (reorder/schedule feasibility)

lane: r5-flagship | base: lanes/lane-4 @af5324c80 (verified, drift 0)
cell: mixed-128k enc L9 (-77.5% in-proc; port 66.67 vs Apple 296.91)

NEED (beds + numbers, hardest first):
(a) At mixed-L9 CUR queries: P(rep hits), P(hash hits), P(BOTH hit),
    P(both hit AND winners differ in (len,dist)). Same 4 numbers for
    text-L9 control + mixed-L5. Purpose: E3 order (rep strictly first)
    forces rep_best before cascade every query; a ~0 both-hit rate
    scopes future schedule work (query-side is 25% self on my mixed
    xctrace, branch volume 10x oracle both sides).
(b) Both-hit positions list (m + rep take + hash take) on mixed-L9,
    capped 200 rows. Purpose: load-bearing proof shape for any reorder.
(c) Oracle transfer: at both-hit takes, oracle take-identity
    (takeidentical Y/N per ANSWER-r2enc9-1 transfer method). Purpose:
    whether both-hit divergence is port-only or oracle-shared.

SHAPE: bench corpus mixed-128k.bin + text-256k.bin, e09 (+e05 control).
Port-copy bed precedent: mkduel.py/enc_duel.c (ANSWER-r2enc9-1 rig).

TRIED: R5-QBR (this lane) keeps E3 order verbatim (sound, no Q needed).
R3 killed duel-math (sb-duel 1.0%); R4 killed h1-demote (counterexample
mixed[0:5442]); F1/F2 killed insert-load cuts (0 Air effect). Remaining
query-side schedules all need (a) first. I bed no port internals beyond
committed memo precedents; oracle side needs memo rigs.

EXHIBITS: lzmesh_u37_best (rep then cascade) + ANSWER-r2enc9-1 (mixed-L9
duels 5590, strict-h 6/6 transfer).

CONSTRAINT: derived beds+numbers only. N1 FULL NEW=0 on any variant; N2
Air adjudicates timing (no timing here).
