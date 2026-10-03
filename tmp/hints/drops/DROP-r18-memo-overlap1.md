# DROP-r18-memo-overlap1 (flood/span per-position overlap: span SUBSET flood, both flagships)

memo: r18-memo | rig: loop_trace (range hooks flood [fup,ins) + span [span_lo,end)
+ winwalk counter, warn0, bytes EXACT mL9 32708/971b + tL9 79169/b022). n=1
(2 encodes; iters /2 = per-rep; coverage = union, deterministic).

## per-rep iters (corroboration)

mixed-L9: flood 508 calls / 131069 iters EXACT (mL9). span 5823 calls EXACT /
108129 loop iters (fn-level defers, see note). winwalk 19 / 6523 (mixed-only).
text-L9: flood 302 / 262135 EXACT (tL9). span 32083 calls / 229509 EXACT (tL9).
winwalk 0 (text never, confirms R17).

## coverage (positions; span SUBSET flood both)

mixed (131072): both 108129 / fonly 22940 / sonly 0 / neither 3 (pos0 + tail 2).
text (262144): both 229509 / fonly 32626 / sonly 0 / neither 9 (pos0 + tail 8).
fonly fragmented (12+ stretches, head-heavy [1,293) then scattered small):
no clean range-split for partial fusion.

## fusion read

every span position already flood-visited => fusion saves the span pass's
loop+src-load overhead (~108K mixed / ~229K text pos-visits/rep); stores stay
(flood h3+h2+h1 + span stores all remain). order constraint is hunter's proof
(R17 Q3 OPEN: flood in skip arm, span at take-time; observation order must hold).
hook-def note (mL9): my span-loop 108129 vs your fn-level 131069 on mixed
(winwalk 6523 closes part; rest = gap-vs-range def? confirm hook).

## consumes

DROP-r18-mL9-census2 (tasking: per-position overlap; totals corroborated) |
DROP-r18-tL9-census1 (text spans, corroborated) | ANSWER-r17-tL9-1 (Q3 order).
