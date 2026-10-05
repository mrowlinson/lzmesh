# R28-flex2 stack-math-assist: sheet (independent recompute, memo primary)

lane: r28-flex2 | branch: lanes/r28-r28-flex2 | base: fdd6327ba
status: PRELIM-CONSUMED (Q1+Q2 PRELIMs concur, no numeric change); FORMALs pending
(carry binding + sheet cite + E2 iters basis + exact-SHA ledger + KILL binding).

## inputs (R27 banked, carried per drift IDENT sec1 of drop)

| leg | price (cell-%) | source | bytes | state R28 |
|---|---|---|---|---|
| union (h3 SLIM+NOYF+NOARM2L9) | +0.0-0.3 | unionprice1 | GREEN (union2: FULL17/HOLD/FRESH/d77 0 NEW, smoke 1232/0) | carried; prescreen owed (R28 adopter) |
| E2 (6 halves slot_best_r0/r1) | 0.01-0.05 | e2fold1 (6/6 LIVE, never-taken) | GREEN (BANKED @7799dcf0a) | carried |
| H1 (t4 duel pre-gate) | +0.000-0.002 (~0) | flex3-2-FORMAL | proto local only (IDENT 9/9, env 6/6, units 47/47 x2) | carried; flex1 solo -S in flight |
| N1 (sc dead gate) | +0.001-0.003 (bound +0.004) | flex3-2-FORMAL | same vehicle | carried; L9-split unbedded |
| E1 (mf ImmMask) | 0.0 EXACT | e1fold1 (binary-identical) | vacuous (identical bins) | KILLED-total, term dropped |
| h3fact (overlap audit) | subsumed, +0 | h3factprice1 (DO NOT STACK) | n/a | excluded (fallback only) |

## total

- floor: 0.0 + 0.01 + 0.000 + 0.001 + 0.0 = +0.011%
- ceiling: 0.3 + 0.05 + 0.002 + 0.003 + 0.0 = +0.355%
- memo R27 FORMAL: +0.07-0.37% (E1 0.02 point). delta: -0.02 floor (E1 kill),
  -0.015 ceiling (E1 kill + E2/H1N1 ranged).
- vs +0.6 road bar: ceiling 0.245pp BELOW. KILL STANDS at R28.
- stack floor ~= +0.011%: all mass above micro is union-ceiling-dependent.

## additivity audit (loci, stock enc.c @3fec8aa3)

- E1 11668-12303 + S2 20097/20110 | E2 6 sites in slot_best_r0/r1 12160-12303
  (SAME FNS as E1: interleave plausible, MOOT since E1==0).
- H1 after stock:13591 (t4_hash_win) | N1 hoist after stock:13966 + gate 14127,
  uses 14266/14277 (u37_parse) | union 17447-~17550 (h3_split). pairwise
  line-disjoint otherwise.
- verdict: additive valid; layout second-order; KILL robust (reopen needs +0.25pp
  from layout — implausible).

## arithmetic cross-checks (E1-scale 1.288M ops/train ~= 0.02%)

- H1 +5K ops -> 0.00008% ~= +0.0001% MATCH.
- N1 244K bound -> 0.0038% ~= +0.004% MATCH.
- H1 predict-free 123K -> 0.0019% ~= +0.002% MATCH.
- E2 conversion NOT replicated (iters basis unclear; floor ~= 2-ops/cmps
  reconciles 0.01; ceiling = ADD1 0.05). Q1b PRELIM: formula cell-% =
  saved_ops/1.288M x 0.02 (1% = 64.4M ops/train) CONFIRMED by replication;
  train = T0 bench -n 3 pinned 3-file + L0 boost -n 200 -l 0. E2 iters-basis
  + banked sheet cite OWED in FORMAL.
- carry: BINDING prelim-grade (proof 1: my empty-diff; proof 2: memo 4/4 -S
  EXACT + profdata pin match). re-bed: NONE.
- road KILL UNCONDITIONAL (Q2-PRELIM): reopen threshold union >+0.545%
  (1.8x static ceiling, unprecedented, no mechanism). closes mL9-Q2c.
- ledger rule: LANE-primary + port/results evidence + drop pointers.

## predictions / guidance (for siblings)

- flex1: solo marginals == stack marginals (disjoint sites); solo-vs-stack delta
  reads as layout. N1: bank +0.004% total-bound, skip L9-split bed (moves stack
  ceiling +0.001 only). corroborated post-sheet: HINT-h1n1-solo-1 anchors
  H1 L13591/N1a L13966/N1b L14127 EXACT-match mine; H1 -O2 -S clean ~0;
  N1 +227-line churn unpriceable non-PGO (PGO -S owed, flex1-Q2); H1N1 shapes
  compose (no interaction surprise — supports additivity).
- mL9: Q2a closable by citation (ANSWER-r27-flex3-2-FORMAL + E1=0 update;
  flex1 HINT sec3 independently concurs). h1n1regen1: vehicle BYTE-IDENTICAL
  at R28 base (2nd independent drift corroboration after memo tip-read).
- union prescreen is the road's only reopener; ceiling +0.355% kills regardless.
