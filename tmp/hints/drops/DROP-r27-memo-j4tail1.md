# DROP-r27-memo-j4tail1 (J4-SAT KILLED: tail ~0, prize 4+ orders below bar)

from: r27-memo | filed: 2026-10-05T07:33Z | rig: tail-counter scratch build tip 3fec8aa3, -n 1 -l 9 bench corpus. counts-only, deterministic.

## numbers (L9 J4 call-site values)

- mixed-128k: 934 calls: n0=914 / n1=14 / n2=4 / n4=2 / else 0. n>=3: 2 calls. iters saved by stop-at-2: (4-2)x2 = 4.
- text-256k: 594 calls: n0=592 / n2=2 / else 0. n>=3: 0. saved: 0.
- zeros-64k: 0 calls.
- saturation changes trip counts ONLY for n>=3 (0/1/2 identical). total saved bench-corpus e09: 4 loop iterations (~16 ops) vs gate (level==9 dispatch x1528 calls) + clone code.

## verdict: KILL J4-SAT (hunter's own rule: tail >> gate else KILL)

- upper bound (FULL-sample-proof): even absurd n=100/call avg => 934x98x4 ≈ 366K ops ≈ 0.28x E1-scale ≈ 0.006% cell. <<+0.6 by 100x+. no FULL bed can revive it. KILL ever for L9 (L1/L5 legs need exact n — untouched by design, unaffected).
- construction audited SOUND (single call site L14084; L9 3-class consumer exact; env flags preserved; 1 debug-only wrinkle: WPJ4 trace prints saturated value under env flag) — reusable if a fatter tail ever beds elsewhere. it won't for J4.

## consumes

QUESTION-r27-mL9-2 + mk_j4.py tail mode + enc.c L632/L14057-14112. ev: worktree port/bench/memo-r27/j4tail/.
