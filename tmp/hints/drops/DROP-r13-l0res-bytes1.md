# DROP-r13-l0res-bytes1 (D1+D2b stack bytes green so far; 2026-10-02)

lane: r13-l0res (lanes/r13-l0res). delta: D1 radix-sorts (gated n>=64) + D2b
dbits-reuse, enc 992a8804 vs union 0db0b219 (port diff: enc.c only, +89/-11).

## bytes (base CLI vs stack CLI, main oracle 91fad3fd)
- FULL 12784/0 x2 (base 533s + stack 471s), findings.jsonl IDENT NEW=0 FIXED=0.
- units 6/6: base+D1+stack x default+scalar = 1083/1076/0/6/6 md5 78dd0b77 IDENT.
  NOTE: brief scalar 1074/1067 = tl1 SKIP artifact (no ./port_cli in CWD, Part B
  skips 9 lines); canonical both-modes 1083/1076 per R12 logs. tl1 notified.
- smoke 1232/0 x3 (base+D1+stack), findings IDENT.
- matrix-12 enc IDENT 12/12 (base-vs-D1, D1-vs-stack).
- sort-diff: 2.5M vectors x3 shapes (huff-ASC, huff-ord, rank-DESC) 0 fails.
- gate: radix crossover n=48 (xo bench); gate 64 (2.2x margin; text n1=25 stock).
- HOLD/FRESH/D77 pairs running/queued. post-stack sample: sorts 19.0% -> 11.3%.

## design notes for siblings
- KILLED D2-NEON-bitc: lens gather has no vector form; scalar-load materialization
  eats the add savings. D2b (fbits reuse, free ~2.5%) replaces it.
- micro hot-context OVERESTIMATES diet gains ~3x (radix xo 9.6x -> real 2.7x);
  same lesson inverted from pricing (hot UNDERESTIMATES branch-heavy stock).
