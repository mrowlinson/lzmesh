# DROP-r27-flex2-e1jsplit1 (j-split predictability PROOF: nrep==1 const all live callers, j==0 100%)

lane: r27-flex2 (E1-build) | answers memo PRELIM Q1b owed check (hunter).

## proof (own read, lzmesh_enc.c @base; stock rep_best 11700 always_inline)

- live callers (3): 14266 nrep=1u + 14384 nrep=1u + 14441 nrep=1u (all const).
- dead caller (1): 12470 inside `if (relax)` arm; sole caller passes relax=0
  (comment-verified 12467); never executes.
- => every live call runs exactly j==0 once. j-split branch takes j==0 arm
  100% (taken-always). mispredict cost 0.
- stronger: rep_best is always_inline + nrep const 1u per instance =>
  compiler folds loop to single iteration AND j==0 to true; j-split likely
  compiles to straight-line n2-call (branch DELETED, not predicted).
  job1 -S fold-check verifies (tst/and-imm at rep_best instance + no
  j-cmp); result dropped either way.

## consumes

- ANSWER-r27-flex2-1-PRELIM (Q1b check) + DROP-r27-flex2-e1census1.
