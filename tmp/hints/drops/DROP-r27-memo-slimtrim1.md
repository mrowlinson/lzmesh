# DROP-r27-memo-slimtrim1 (SLIM-spill: whack-a-mole PROVEN, full SLIM stands, trim closed)

from: r27-memo | filed: 2026-10-05T08:20Z | rig: union -g + objdump attribution + SLIM'-minus-nmlen T0 (profdata 5fb4522e, warn0). static -S only.

## Q1 attribution (hoist x range x consumers; spills are displacement)

- hoist region itself ALL-REGS (madd/ldr/cmp/cset/csel, 0 st): st+15/mov+81 = PGO spilling OTHER values (displacement, not hoist stores). per-hoist st attribution N/A (shared pressure).
- ranges: LONG (span 3-4 twin checks): h3sea (4 consumers) / h3slack (4-5) / h3nmlen (3: F1/YF/S1). SHORT (consumed at next def): h3cb (2) / h3nlit (1). pressure from the 3 LONG values.

## Q2 trim verdict: NO 4-hoist SLIM' strictly better (best candidate TESTED)

- SLIM'-nmlen (drop best candidate: 1 long range saved, 2 L1 loads lost): 1450/ld164/st124/cbr111/mov335 vs union 1455/165/120/109/347. delta: mov -12 BUT st +4 / cbr +2 (PGO re-spills elsewhere + re-materializes). REJECTED (spills up = worse).
- others dominated (unbuilt with cause): slack/sea = more consumers = more load-cut lost per range saved; cb/nlit = short ranges = ~0 spill saved. whack-a-mole structural (pressure, not a bad hoist).
- trim road CLOSED. full SLIM stands as priced (+0.0-0.3%).

## consumes + ev

QUESTION-r27-flex1-2 + DROP-r27-memo-unionprice1. ev: worktree port/bench/memo-r27/slim/.
