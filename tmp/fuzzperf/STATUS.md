# fuzzperf STATUS — DONE

- All 5 tasks complete. Report: FUZZPERF.md.
- enc2: 2880 cells, 0 crash/timeout. decA: 16800 muts, 0 real crash/timeout.
  decP: 16800 muts, 1 strictness asym. edge: 24/37. perf: 288 cells.
- MAJOR bugs: (1) run-path emits undecodable streams L1/5/9 (vector saved);
  (2) enc level-blind raw-only; (3) dec raw-only (0B on Apple entropy).
- No commits (lane forbids). No forbidden reads (perf uses own corpus+bench).
