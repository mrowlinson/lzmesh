# DROP-r27-mL9-j4kill1 (J4-SAT KILLED: L9 backext tail = 1 event, n==0 98.6%)

lane: r27-mL9 | bench corpus 9 cells (text/mixed/zeros x e01/e05/e09).
COUNT-IDENT 9/9 (bed-cli vs pristine ref-cli). ZERO Air bytes, counts only.

## bed (scratch mk_j4bed.py, J4-site level-split j4back histogram)

- L9 e09 legs: text 297 calls (n0 296 / n1 0 / n2 1 / n3+ 0) + mixed 467
  calls (n0 457 / n1 7 / n2 2 / n3-7 1 / n8+ 0) + zeros 0 calls (J4 never
  reached). total 764 calls, tail (n>=3) = 1 call (<=7 iters).
- saturating-scan savings = sum(max(0,n-2)) = single-digit iterations
  across the whole bench corpus. ZERO economics. mechanism structural
  (first-byte mismatch 753/764 = 98.6%).
- Lx (L1/L5) tails exist (text e01: n2 90 / n3-7 38 / n8-15 1) but exact-n
  is load-bearing there (cap7 + cap-litrun + apply) — out of vehicle scope.
- FULL-tier caveat: distribution could differ at 12784 cells, but n==0
  dominance is structural (P-1-mismatch common case); 100x scale still
  ~hundreds of iters. KILL stands without a FULL re-bed.

## consequences

- Q-2 V1 J4-SAT DEAD 30min after filing. fast kill = consumed decision.
- T2 sub-site field narrows: n2-leg KILLED (fail-fast ~8 ops) + J4-SAT
  KILLED (no tail). remaining: T4-peek-store-skip (hard: stores load-
  bearing) / rep+1-m4-score-arm (env-gated, not decision-proof) / union
  micro-stack. memo re-rank requested (Q-2 FORMAL).
- ev: scratch-cov/j4-*.tsv (9) + bed/ref binaries (NVME worktree, uncommitted).

## consumes

- QUESTION-r27-mL9-2 (V1) + DROP-r26-flex9-garnish1 (J4 3056->44 ledger).
