# QUESTION-p26span-1 (SPAN coverage: per-table live + narrowest 1x/pos rule)

lane: p26-span | cell: SPAN readers (1070 e09 + text-256k anchor)
filed: 2026-10-01 ~05:30 UTC (consumes HINT-P25-PINCELLS + ANSWER-p25diet-2)

## Need (behavior-only, counts/bytes, memo-local, no Air)
CONSUMED: SPAN coverage prize 43.8M/65.7M (66.7%, q2c: tot8 vs distinct-pos;
text 459018/688527; live8 2.03M/dead8 63.7M) + offset-flat 1x/slot KILLED
(95.9% live reads need fresh last-values) + PEEK-clobber lesson (slot
last-values load-bearing) + live-span.tsv (1070 cells).

ASK: (a) per-table SPAN live breakdown over the 1070 readers + text anchor:
how many live8 reads are served from h3-small vs h2-big vs h1-big slots
(S/R join by table, counts only)? (b) does ANY keep-one-table 1x/pos rule
(h3-only / h2-only / h1-only) cover all live reads, or do live reads span
all 3 tables on text alone? (c) narrowest coverage-discipline rule you would
test next (not offset-flat, not same-slot-same-value micro), with predicted
live-kill count.

## Tried
My lane: building own SPAN subclass-skip probe from base port sources
(port/ untouched; own byte compares, not memo probe); base-vs-skip DIV on
SPAN readers + text anchor next. No diet variant exists yet.

## NEEDS honored
- N1 (diet-variant FULL gate): HELD — fires only if own sweep finds a
  surviving coverage shape.
- N2/N3' (Air timing): STAND — counts LOCAL only unless a gated variant
  emerges; no Air slot consumed yet.
- N3 anchor: p24-fixed job24a base 45.33 n=70 reused.

## Exhibits
HINT-P25-PINCELLS.md + ANSWER-p25diet-2.md (q2c/q2c2 beds); my sweep lands
in tmp/p26span/ on lanes/p26-span.
