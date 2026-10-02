# PMU-DISCARDED (r9-text1; cause documented, numbers NOT used)

attempted: xctrace CPU Counters branch mode, pmu_loop (1500/3000 reps,
text-256k L1), base vs e3e6 vs estack binaries (csums IDENTICAL across
all: 15105634819453721856 @3000).
observed run-to-run (same bin/input/reps): estack 1.30075e10 / 1.56051e10
/ 4.90242e9@1500 (= 3.27-5.20M br/rep); base 1.60727e10 / 1.68970e10;
e3e6 1.61458e10 / 1.62008e10. bucket counts vary 2-3x run-to-run.
taken ratios stable per binary (base 56.5 / estack 53.3 / e3e6 57.0).
causes: (1) kperf single-client races with sibling live lanes
(r9-memo 180s traces; `_lockKPerf` errors observed); guarded re-records
(ps-guard before/after) still diverge. (2) loaded box (3 lanes active).
verdict: absolutes unusable for pricing. DISCARDED. mechanism evidence =
objdump call-site elimination (exact) + census/gcov volumes + Air x2.
traces/xml in /tmp (deleted post-aggregation); rig kept (pmu_loop.c,
agg.py, prec.sh).
