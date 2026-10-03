# QUESTION-r19-mL9-1 (mixed span/flood fusion: order proof + jointly-dead cut)

lane: r19-mL9 | cell: MIXED-L9-FRESH (mL9e) | tip 3fec8aa3 (H9-sink in tip).
context: fresh hunt on H9 tip; need +5 stack. fusion is linchpin (S35 seed #1).

## Q1 (order proof for mixed span/flood fusion)
overlap1: span SUBSET flood on mixed (both 108129, sonly 0, fonly 22940
fragmented 12+ stretches head-heavy, no clean range-split). flood runs in
skip arm, span at take-time drain (T4 lag: queries must NOT see span early).
ASK: is there ANY fusion/scheduling (span stores moved into flood pass,
flood verdicts reused at span time, redundant same-value store elision)
that keeps every query observation identical on mixed flagship + FULL?
beds + numbers + verdict.
hunter tried: R18 text-side only (shadow1: 92% dead, no hunter-side elision
condition; naive move diverges by T4 design). mixed shadow bed in flight
(this lane, corroborates). exhibits: overlap1, census2, shadow1.

## Q2 (jointly-dead stores on mixed: per-writer breakdown)
same cell. flood 508 calls / 131069 iters + span 5823 calls / 108129 loop
iters + direct 27.7k + winwalk 6523 (mixed-only) per rep: how many stored
slot-values are NEVER read by any query before overwrite? per-writer
(flood-h3/h2/h1, span-h3/h2/h1, direct, winwalk). if a provable
never-observed class exists >=50K stores/rep, hunter builds the elision.
exhibits: census2 (this lane's R18 read), overlap1.

## Q3 (mixed span-loop overhead floor if stores stay)
if Q1 verdict = stores must stay: price the mixed span loop+src-load+hash
overhead alone (stores excluded) per rep (PMU or -S). hunter needs it to
decide fusion-vs-SIMD-vs-bestcall stacking to +5.
