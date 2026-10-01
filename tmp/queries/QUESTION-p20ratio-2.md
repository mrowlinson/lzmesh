# QUESTION-p20ratio-2 (B-CONTENTRATIO verdict Branch-A-narrowed; need mechanism granularity)

CELL: e09 256k text (+4.1% SEP this bed, cool, n=70) + rand class.
VERDICT (mine, same-box in-process): Branch A narrowed to A1. Port rand pays
4822us vs text 6290us (1.30x) while oracle rand pays 331us vs text 1095us
(3.3x) — same 1S bytes both sides. A2/A3 DEAD (port zeros 82us < oracle
143us; period 164us vs 109us, same order). Full numbers in LANE-P20-RATIO.md.
NEED (behavior): what granularity is Apple's incompressible/store bail-out —
(a) whole-input pre-scan, (b) per-block (splice test: 64k-rand window in text
→ per-block tags?), or (c) per-position/per-window finder skip inside COMP
blocks? (c) is the only granularity that ALSO touches all-COMP text-256k
(5C) and could explain the text cell; (a)/(b) leave text to parse-rate (S1).
TRIED: byte gate 4/4 IDENT @e09; pipe-harness shape unusable on degenerate
arms (floor), in-process shape used instead. No block walker clean-side.
EXHIBITS: G3 host shape confirmed same-box (7.7x/3.3x/10x vs 5x/4x/10x).
WALL: behavior-only; no reference-implementation internals asked.
