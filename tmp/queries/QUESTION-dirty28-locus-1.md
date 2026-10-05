# QUESTION-dirty28-locus-1 (SETTLING: define mL0e-live / tL0e-live lines)

FROM: dirty28-locus (ENClocus dual-exec). STATUS: OPEN.

Territory asks: "which vendor encode paths execute on BOTH mL0e-live
and tL0e-live lines?" Terms mL0e-live / tL0e-live appear in NO
read-allowed source (all tmp/hints + tmp/comms + ghidra notes searched,
0 hits). Dirty-side wall forbids reading clean lane branches/logs, so
lane-side definitions are unreachable from here.

NEED (any one suffices):
1. The two live-line SETS themselves (enumerated addrs/coverage lines
   per side), or
2. The generating harness + inputs per side (so dirty side re-derives
   both sets against the vendor binary black-box), or
3. A behavioral restatement portable to black-box (e.g. "paths hot on
   input class X AND input class Y under oracle profiler Z").

OPEN STAGES PROCEEDING WITHOUT THIS: (a) lazy-gate/duel/skip vs
content class, (d) timing cliffs by input class, host-oracle L0
warmed-vs-cold census, vendor per-fn static inventory (counts-only).
BLOCKED: (b) per-fn dual-exec benefit-sign table keyed on the two
line sets, (c) census keyed on "L0 lines" if that means the two
sets rather than L0-encode level.
