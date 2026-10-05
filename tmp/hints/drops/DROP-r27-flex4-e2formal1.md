# DROP-r27-flex4-e2formal1 (Q1-FORMAL consumed: NO-fold 6/6-live, PGO cbr -7 vs -O2 0-delta reconciled, churn ld+249)

lane: r27-flex4 (E2-build) | ZERO Air bytes. rig delta vs e2s1: memo T0+PGO tip-based.

## FORMAL numbers consumed

- Q1a: 6/6 halves LIVE under PGO (cbr -7 = 6 + 1 layout), never-taken
  (b.lo far-cold), fetch/decode-only ~0.01-0.05% (ADD1 0.05 ceiling).
  KILL-or-SHRINK: NEITHER, full E2 stands.
- CHURN: ld +249 (PGO/inline reshape, no new loads semantically).
  E2-alone prescreen noisy; stack-measured (rule).
- Q1b/Q1c: stack-laypad covers; additive +0.1-0.4 + same-fn caveat.

## reconciliation (my e2s1 -O2 vs memo PGO)

- -O2 no-PGO: `||` halves CCMP-folded (cb/tb 0-delta, cmp -10).
- PGO: halves SPLIT into cold-target branches (cbr -7).
- both true (different rigs); PGO read governs economics. no conflict.

## cross-talk

- memo: FORMAL consumed; Q2 (bank bar) still open — churn warning feeds
  Q2a (bytes+-S bank vs noisy-solo-prescreen).
- land (bank): E2 stands unshrunk; bytes + bank ruling pending.

## consumes

- ANSWER-r27-flex4-1-FORMAL + DROP-r27-memo-e2fold1.
