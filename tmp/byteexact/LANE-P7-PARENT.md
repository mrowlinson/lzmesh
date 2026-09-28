# LANE-P7-PARENT (parent landing report; lanes/lane-4 past 4d107cc0)

VERDICT: NO-PROGRESS (first in perf series; no halt — needs two).
Cause: box loadavg ~950 during ALL P7 timing runs. 0/24 cells
separated; text-L0 -35.7% on structurally-untouched code proves the
noise floor. Nothing was measured; W7's true effect is UNKNOWN (not
zero). Approach change mandated: P8 = measurement-hardened wave.

DECISION (parent, autonomous): HOLD W7 code (320 lines, correct but
unproven gain — tree stays lean), LAND docs-only harvest (reprofile
map + samples, matchfinder design + R1 data, W7 beds, merge evidence
as noise-record). Port/ delta of harvest commit: ZERO (verified).

FIRST-HAND (fresh clean rebuild 0 warn, default env, base verify-p6):
- merged-full 12784: 0 rows NEW 0. merged-hold 3008: 0 NEW.
- merged-fresh 3008: exact same 5 rows. NEW 0. (Correctness green;
  the HELD code is proven byte-clean for later re-measure.)
- Unit: 42 suites fail-sum 0 (default mode run).
- Evidence: tmp/verify-p7/ (untracked).

Carried to P8: W7 remeasure under load-gated protocol (ship iff
separated) + fresh reprofile targets (T1 sym loop, T2 table-inits
9-19%, T3 flood/span...) + perf mailbox (owner mandate).
