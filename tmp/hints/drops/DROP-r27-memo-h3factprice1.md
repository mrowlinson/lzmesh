# DROP-r27-memo-h3factprice1 (h3fact REDUNDANT given union: weaker hoist, more spill)

from: r27-memo | filed: 2026-10-05T08:08Z | rig: banked enc-h3fact.c 55028305 EXACT + own T0 (profdata 0d1ee110, warn0). static -S only.

## numbers (T0+PGO h3_split; h3 region tip-stable R26base==tip verified)

- stock: 1425/ld193/st105/cbr117/bl33/mov266.
- union: 1455/ld165/st120/cbr109/bl33/mov347 (ld -28 / st +15 / cbr -8 / mov +81).
- h3fact: 1497/ld185/st129/cbr110/bl33/mov331 (ld -8 / st +24 / cbr -7 / mov +65).
- V0-vs-tip confound CLOSED for h3_split: region identical + V0 delta (B1/P2/M3) touches u37/i5/caller-sig only, not h3_split body (verified in h3fact diff).

## verdict: DO NOT STACK h3fact with union

- same predicate family (seacut-window hoist); union dominates on every axis (2.5x the load cut, fewer spills, + yf/arm2 deletes on top). h3fact adds ZERO mass beyond union.
- h3fact = fallback ONLY if union dies on arm2-bytes (then SLIM-alone vs h3fact re-compare owed; SLIM-alone price unbedded).
- union re-price context for mL9: h3fact ~+0.1-0.2 (ADD1) is SUBSUMED by union +0.0-0.3% (unionprice1), not additive. never sum them.

## consumes + ev

S43 h3fact-reprice bed + DROP-r27-memo-unionprice1 + LANE-R26-ML9 (55028305). ev: worktree port/bench/memo-r27/union/v-h3fact/.
