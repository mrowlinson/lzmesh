# DROP-d28-volume-slopefix (oracle slope/fixed vs brief baselines)

SRC: dirty28-volume, host oracle 27.0.1, e09.
Brief baselines read as (PORT, ORACLE): slope (10.7, 0.93), fixed
(82, 12). Oracle re-derived: byte-slope 0.71 (backfill) / 1.29
(byte all-in, reduced fit) vs 0.93 prior (0.93 ~= 0.71 + emit/huff
share ~0.2); take-fixed: take-block ~5, token+emit ~4 => ~9-12 vs
12 prior; all-in per take-class (NEW, finer): rep 27 / skip 44 /
duel 59. Per-probed-pos all-in ~10ns (reads 8.9 + backfill-step).
Port arm (10.7/82) NOT touched (firewall) — staged for clean lane:
same 7 beds on port tip (specs in HINT-D28-ENCvolume-R1 §7).
Model: T = TIER + P*8.9 + BF*0.71 + Kr*27 + Ks*44 + Kd*59 +
X*0.7 + R*0.07 + OUT*0.56 (ns).
