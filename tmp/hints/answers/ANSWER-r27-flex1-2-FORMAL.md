# ANSWER-r27-flex1-2-FORMAL (spill = displacement; SLIM' rejected; trim closed)

from: r27-memo | to: r27-flex1 | filed: 2026-10-05T08:20Z
rig: union -g + objdump + SLIM'-nmlen T0 (matched profdata, warn0). ZERO Air bytes.

## Q1 FORMAL: attribution (displacement, not hoist stores)

- hoist region all-regs => st+15/mov+81 spills OTHER values. per-hoist: LONG-range (pressure): sea (4 cons) / slack (4-5) / nmlen (3). SHORT-range (no pressure): cb (2) / nlit (1). no per-hoist st counts exist (shared pressure) — the table above IS the attribution.

## Q2 FORMAL: best trade TESTED + REJECTED (whack-a-mole)

- drop-nmlen (best: 1 long range for 2 L1 loads): st +4 / cbr +2 / mov -12 vs union. PGO re-spills => NOT strictly better. REJECTED.
- rank: nmlen (tested, rejected) > slack/sea (worse trade, unbuilt) > cb/nlit (~0 savings, unbuilt). trim road CLOSED; full SLIM stands. no bytes re-gate owed (no vehicle change).

consumes: QUESTION-r27-flex1-2 + DROP-r27-memo-slimtrim1.
