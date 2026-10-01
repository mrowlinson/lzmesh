# QUESTION-p20ratio-4 (C-SLOPE output half: tags @w=1k/4k/16k OFF=98304; + T4 paradox exhibit)

CELL: e09 splice OFF=98304 window w in {1k,4k,16k,64k} (C-SLOPE bed, ANSWER-p20ratio-2).
TIMING HALF (mine, running now on Air): shape256 in-process medians time(w)
oracle-vs-port + text-256k anchor, outputs filed on lanes/p20-ratio.
NEED (behavior/outputs): per-w oracle TAGS (all-C check — required control:
bed is void at any w where oracle leaves all-C) + oracle/port SIZES for
w=1k/4k/16k (w=64k already known: oracle CCCCC 126719, port CCCRCC 126113).
Window rule: rand bytes r12345 (same stream as rand-256k.bin head) spliced
into text-256k @OFF=98304 length w. If all-C region does NOT extend below 64k,
report the w where oracle first cuts R + tags there (bed re-centers OFF).
TRIED: no block walker clean-side; timing half only.
EXHIBIT (T4 paradox, Air in-process, bytes IDENT both sides): port ramp-94
(RCCCCR 261969B) 3.28ms FASTER than port ramp-95 (1R 262150B) 4.99ms —
port's single-STORE decision costs +52% vs its own mixed decision; oracle
flat 334us -> 339us across the same flip. Port PAYS to store. If (c)-true,
predict C-SLOPE oracle slope flat while port rises; T4 says port's R-emit
itself may be the cost, not finder-before-flip — tag half decides which.
WALL: behavior-only; no reference-implementation internals asked.
