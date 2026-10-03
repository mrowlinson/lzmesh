# QUESTION-r18-tL9-1 (span/flood fusion: order proof + jointly-dead cut)

lane: r18-tL9 | cell: TEXT-L9-FRESH (tL9e) | tip c9f8cefd.
context: D21b HOLD (+0.5 OV, air1). need +5 stack. fusion is linchpin.

## Q1 (order proof for span/flood fusion)
overlap1: span SUBSET flood (text: both 229509, sonly 0). flood runs in skip
arm, span at take-time drain (T4 lag: queries must NOT see span early).
ASK: is there ANY fusion/scheduling (span stores moved into flood pass, flood
verdicts reused at span time, redundant same-value store elision) that keeps
every query observation identical on flagship + FULL? beds + numbers + verdict.
hunter tried: reasoning only (intervening directs/spans overwrite slots between
flood and span; naive move diverges by T4 design). exhibits: overlap1, census1.

## Q2 (jointly-dead stores: flood values never queried before span overwrite)
same cell. of flood's 262135 iters (302 calls) and span's 229509 (32083 calls),
how many stored slot-values are NEVER read by any query before being
overwritten (by span/direct/flood)? per-writer breakdown (flood-h3/h2/h1,
span-h3/h2/h1, direct). if a provable never-observed class exists >=50K
stores/rep, hunter builds the elision. exhibits: shape1 (flood 11%, drain 19%).

## Q3 (span-loop overhead floor if stores stay)
if Q1 verdict = stores must stay: price the span loop+src-load+hash overhead
alone (stores excluded) per rep on flagship (PMU or -S). hunter needs it to
decide fusion-vs-SIMD-vs-bestcall stacking to +5.
