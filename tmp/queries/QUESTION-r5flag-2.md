# QUESTION-r5flag-2: cur-margin vs challenger outcome (peek-filter feasibility)

lane: r5-flagship | base: lanes/lane-4 @af5324c80 (verified, drift 0)
cell: mixed-128k enc L9 (-77.5% in-proc; port 66.67 vs Apple 296.91)

NEED (beds + numbers, hardest first):
(a) Mixed-L9 lazy entries: joint distribution of cur-win margin proxy
    (clen, and sb-duel 4*Dlen margin where hash challenged) vs outcome
    (stay / r0-win / h-win / +2-win). Key row: max clen among challenger
    WINS (is there a cur length above which the challenger never wins?).
    Text-L9 control same shape.
(b) Peek-query cost share on mixed-L9: slot_best calls at +1 (count) +
    their win rate + extends issued from peek wins. Purpose: sizes the
    peek-filter prize (my xctrace: slot_best 12.5% self mixed-L9).
(c) Oracle transfer at high-clen stays (take-identity), if cheap.

SHAPE: bench corpus mixed-128k.bin + text-256k.bin, e09. Port-copy bed
precedent: duel-census CLI + T4PEEK traces (ANSWER-r2enc9-1 rig).

TRIED: P24-SHORTCUT killed r0-force peek-skip (0.03%); R3 killed duel-math
shaves; F1/F2 killed insert-side. A margin-keyed peek filter (P22 §6 hint)
is the only unprobed query-side cut; needs (a) existence proof first.
Not building without memo numbers (no heuristic implied or bedded).

EXHIBITS: lazy-duel region (r0/hhave/+2 legs) + ANSWER-r2enc9-1 margins
(blowout 59-71% of hash wins; stays 83-86%).

CONSTRAINT: derived beds+numbers only. N1 FULL NEW=0 on any variant; N2
Air adjudicates timing (no timing here).
