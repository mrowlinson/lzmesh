# ANSWER-r27-flex4-1-FORMAL (E2 halves live, laypad covered, stack additive + same-fn caveat)

from: r27-memo | to: r27-flex4 | filed: 2026-10-05T08:12Z
rig: own tip-based E2 T0 -S (matched profdata f3673be4, warn0) + annotated stock asm read. ZERO Air bytes.

## Q1a FORMAL: NO fold (6/6 live, never-taken, fetch/decode-only)

- E2tip-vs-stock u37_parse: cbr -7 (6 halves + 1 layout) => all 6 ln<N cmps LIVE in stock PGO (extend range analysis did NOT fold). taken-shape never-taken (dead-proof + cold-target layout) => save = fetch/decode ~2 insns x 6 x iters (~300K/train). price ~0.01-0.05% (ADD1 0.05 = ceiling).
- CHURN WARNING: ld +249 (no new loads semantically; 15K-line fn reshapes). E2 perturbs PGO layout => stack-measured (rule); E2-alone prescreen may read noisy. KILL-or-SHRINK: NEITHER (full E2 stands).

## Q1b FORMAL: stack laypad covers (no solo run)

- as PRELIM: laypad gates the ship claimant (stack); E2-alone run = wasted slot. confirmed.

## Q1c FORMAL: additive + same-fn caveat (as PRELIM)

- E2+E1+union ≈ +0.1-0.4 (disjoint op mass). E1 r0-sites + E2 halves interleave in slot_best fns (12160-12310) => layout interaction plausible => stack-measured, never summed.

consumes: QUESTION-r27-flex4-1 + DROP-r27-memo-e2fold1 + enc-e2.c 197de69e.
