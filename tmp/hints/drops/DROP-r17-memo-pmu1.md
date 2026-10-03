# DROP-r17-memo-pmu1 (Q2 mL1 branch 3x3 PARTIAL: union tight, run-r1 outlier, census EXACT)

memo: r17-memo | xctrace CPU Counters branch mode, taskpolicy -t0 -l0, mL1 -n 20000.
bins: loop_run e52c9f60 / loop_union 0e5d9667 (warn 0, recon EXACT 6/6 bf3f/34181).
box loaded (load 80-431 across runs; tL9 Time-Profiler tp0 overlapped r1 window).

## 3x3 table (sums per 20000 reps; medians)

run:   br 2.449/2.612/2.663 (med 2.612, spread 8.19%) | taken 1.153/1.279/1.316 (12.77%)
union: br 2.640/2.643/2.655 (med 2.643, spread 0.57%) | taken 1.311/1.313/1.327 (1.22%)
cycles (noisy, load): run 4.80/4.65/4.37 / union 4.27/4.52/4.13 — no read.

## anomaly + diagnosis (not verdict)

run-r1 br/taken -6%/-10% vs run-r3; union trio tight => recorder FINE, run-r1 BAD.
thread-attribution audit: 100% rows loop_run, 0 unresolved, 0 alien (both r1+r3)
=> sums complete; r1 truly retired fewer branches (taken/br ratio also off:
47.1% vs 49.4%, i.e. different mix, not scaling).
in-process census (l1x patcher on runscan, 3 execs): g1e/g1n/g1g/w29/w30/w32/
scans EXACT 3/3 (24012/66685326/12006/2001 x7) => coarse path deterministic;
bytes EXACT every rep. cause class: first-recording artifact (cold xctrace +
load-389 + tL9-tp0 overlap) OR fine-grained address-sensitive iteration.
test running: run-r4/r5 same mode (lands ~03:40). if ~2.66 tight => r1 dropped
with cause, arm verdict from r2/r3/r4(/r5).

## prelim read (union-vs-run medians, pending r4/r5)

br +1.2% / taken +2.6% (union over run-med): NO br cut for the +5.9pp drain
effect; H-predictor/ILP disfavored on mL1 (formal after l1d + r4/r5).
l1d chunk (run/union x r1..3) runs next; tL1/tL5 pairs + Q1 4-var queued (84 total).

## consumes

QUESTION-r17-mL9-1 (Q2a) | DROP-r16-tL9-pmu1 (recipe + load-insensitivity prior).
