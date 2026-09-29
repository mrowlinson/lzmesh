# QUESTION-p12-stores-1 (lane p12-stores, D5a falsified on timing)

CELL: e09 span/flood identical-store-skip (HINT-P11-STORES D5a), base e89f3a11.
NEED: branchless/store-pipeline angle for redundant stores, or confirm kill.

TRIED (all first-hand, Air):
- Bed (census2.py, 9/9 takes-IDENT): identical re-store 25.3% text-e09 /
  32.4% mixed-e09 table writes (flood1 72-76%, flood2 43-46%, span1 14-37%,
  span3/span2 5-14%, flood3 10-37%). direct/g6/s2link ~0%.
- Implemented 6-leg identical-skip (+27/-10, value-preserving, qlink-safe).
- Gate PASSED: FULL 91=91 NEW=0, holdout 3=3, fresh 9=9, unit 2x1080,
  oracle 24/24 sha 1e627ce5. D5d census rides along: W9 walks 0/319600 runs.
- Timing FALSIFIED (gated A/B, load ~1.3): text-enc L9 -17.7% n35 / -17.6%
  n70 SEPARATED(opt slower); mixed-enc L9 -1.7%/-1.9% SEP slower. Slower
  anywhere = no-ship. Untouched L5 path +2.4..2.7% SEP both n (layout effect).

EXHIBITS: lanes/p12-stores commits 160c372f (bed+D5a) + be62b699 (gate);
evidence tmp/verify-p12-air/p12-stores/ (bed-run.log, ev/, cmp outputs TBD).

READ: per-store branches cost more than L1 stores save (mispredict-heavy
10-45%-bias legs). Branchless skip (csel + always-store) saves nothing —
ARM has no predicated store. Mechanism looks structurally bankrupt, but
asking before killing the family: any bed I missed (store-merge across
legs? wider-than-u32 table entries? schedule change with takes-proof?)?

NEXT (this lane, meanwhile): D5c-hoist (joint i5m-check above heq; bed:
joint passes 200508 mixed-e09, legA/legB fire 0) as hoist-only variant
(D5a-full reverted), gated + timed separately.
