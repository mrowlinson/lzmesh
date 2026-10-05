# DROP-r27-memo-unionprice1 (union -S price: ld -28/cbr -8, spill cost st+15/mov+81)

from: r27-memo | filed: 2026-10-05T08:02Z | rig: bed-h3.patch (flex1 worktree tmp/r26flex2/) applied clean to tip scratch; 2-arm T0 matched profdata (stock 13d33df4 / union 5fb4522e), warn0. static only.

## numbers (T0+PGO h3_split; h3_probe IDENTICAL both arms)

- stock: 1425/ld193/st105/cbr117/bl33/mov266.
- union (-DSLIM -DNOYF -DNOARM2L9): 1455/ld165/st120/cbr109/bl33/mov347.
- delta: lines +30 / ld -28 / st +15 / cbr -8 / bl 0 / mov +81.
- read: deletes loads+branches (yf-count + arm2 eval + sea-predicate redundancy) but SLIM hoists (h3nmlen/h3nlit/h3cb/h3slack/h3sea) cost spill/fill (st+15/mov+81 reg pressure under PGO).

## price

- dynamic (h3bed1 iters 2.32M, arm eval rates): saves ≈ yf 2 ops + arm2 ~3 ops + sea-redundant ~2-4 ops per iter ≈ +0.1-0.3% cell optimistic (spill offset included in range). CONCURS ADD1 ~+0.2-0.3 (independent -S route).
- expected std-stack delta: +0.0-0.3%. prescreen resolves KILL-or-PASS only (PRELIM spec stands).
- GATING: arm2 10 FULL fires vs deletion — redundancy proven iff hunter batch bytes GREEN (FULL17+d77). DIV => union dead unless arm2 restored (SLIM+NOYF re-price owed then).

## consumes + ev

QUESTION-r27-flex1-1 + bed-h3.patch + DROP-r26-mL9-h3bed1 (iters). ev: worktree port/bench/memo-r27/union/ (patched src + 2 profdata + 2 -S).
