# QUESTION-p20ratio-3 (MICRO: p128 timing cliff — distance-gated? text census?)

CELL: e09 period-p sweep (T3 timing half, Air in-process, bytes IDENT all p).
FINDING: port period time CLIFFS 3.6x at p=128 (p64 183us → p128 592us,
flat ~590us to p4096; outputs 97→161→289 1C IDENT both sides). Oracle flat
142-146us ALL p (B-EXTENDCOST PREDICT confirmed). Same one-long-match
structure every p ⇒ cliff is DISTANCE-gated (p = match distance), not
length-gated. Bytes-identical ⇒ timing-only slow path for distance ≥128.
NEED (behavior): (a) is p/distance 128 a known structural threshold class
(window/distance coding)? (b) match-distance census of text-256k e09 output:
what FRACTION of text matches sit at distance ≥128? If large, this slow
path is a text-cell suspect (S1-adjacent: bytes/position jump at d≥128).
TRIED: T3 slope only; no match census clean-side (outputs available:
period .e09 + text 79169B filed on lanes/p20-ratio).
WALL: behavior-only; no reference-implementation internals asked.
