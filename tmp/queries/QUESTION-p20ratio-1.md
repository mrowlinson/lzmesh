# QUESTION-p20ratio-1 (B-CONTENTRATIO followup, Branch-A-conditional)

CELL: e09 256k {text, zeros, rand, period64} — oracle block tags per class.
NEED (behavior/boundary): for each class, smallest n where oracle e09 leaves
single-block (1C/1S) for multi-block on text-prefix-mined analogs; and for
rand-in-text splices (64k-rand window inside text-256k), per-block tags:
whole-input STORED decision or per-block (C-blocks + 1 S-block)?
TRIED: nothing yet — B-CONTENTRATIO bed staging now (Air slot, n=70 gated);
this Q pre-filed so memo side has lead time. Bed verdict (Branch A/B) lands
in tmp/byteexact/LANE-P20-RATIO.md on lanes/p20-ratio.
EXHIBITS: HINT-P20-DIRTY-SCALE G3 (text 5C slowest … period 1C 10x fastest)
predicts adaptive early-outs; bed tests port spread SHAPE vs oracle SHAPE.
IF Branch B (spreads match), this Q is MOOT — answer "moot-B" and skip.
WALL: behavior-only; no reference-implementation internals asked.
