# DROP-r18-memo-census4 (level-dead matrix L1/L5/L9 dynamic + tL9 volumes EXACT + cross-level dead evals)

memo: r18-memo | rig: loop_cov arcs, n=1 (2 encodes: warmup+rep), mL1/mL5/tL9.
bytes EXACT all (mL1 34181/bf3f, mL5 32799/a38a, tL9 79169/b022).

## matrix (arc counts / 2 encodes; '-' = folded line, resolved via guard+body)

site: mL1 / mL5 / tL9.
S1 k2: 0 / 11424 / 0. S2 t4: dead / dead / LIVE (guard 63896 evals).
S3 k2: 0 / LIVE (guard 9868) / 0. S4 k2: 0 / 32658 / 0.
S5 t4: 0 / 0 / 1074. S6 k2: 0 / 11844 / 0.
S7 t4: 0 / 0 / 63678. S8 k2: 0 / 2 / 0.
k2 body: 0 / LIVE (67856 head) / 0. t4 body: 0 / 0 / LIVE (192814 head).
every site dead exactly where its guard predicts. L1 fully clean (bodies +
ALL guards 0, not trip-count).

## corroboration (per-rep, /2, vs tL9-census1 v1/v2)

S5 537 EXACT. S7 31839 EXACT. flood 302 EXACT (C14341 604). S2 31948 evals
EXACT (call folded; tL9: ~all fire, 298 empty). two independent rigs agree.

## new: cross-level dead-eval overhead (unswitch asymmetry)

L1 loop: zero guard evals (unswitched clean). L9 loop: S1 L5-guard evaluated
63896x, fires 0. L5 loop: S5 L9-guard evaluated 32658x, fires 0. predictable
branches (~free?) but fetch/decode overhead; guard-reform (b) / dispatch-hoist
candidate (PMU prices the br leg; hunter-side).

## consumes

DROP-r18-tL9-census1 (v1/v2 volumes, corroborated) | census1/2/3 (own chain).
