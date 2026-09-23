# CKPT5 t1src
- DYNAMIC CONFIRMED (host Msh, own harness, 4 cells):
  L5 last16200: entry taken(pos2<16384); 39 loop-tokens (w27=mlen 3/4, w26=pos_old); exit pos=16192=stop NOT-taken; CUT p9=16201>16200 FINAL end=16200 (absorb8).
  L5 split16201: identical 39 gates (prefix-causal); exit same pos; CUT p9=size SPLIT C=16192=lit16149+rem43; blk1 stop=48960 (16192+32768 doubled ✓), lookahead-exit, FINAL end=16201.
  L1 last16402: entry taken; ZERO gates (zero-match parse); CUT p9=16403>16402 FINAL. pos_exit=16394 lit=1 stop=16384.
  L1 split16403: CUT p9=size SPLIT C=16385=1+16384; blk1 FINAL. T=18=9+(16394-16385) overshoot-9 ✓.
- spend model EXACT per token: run+lenbytes+1+(5 newdist), first literal free (gate2: 922+5+1+5=933 ✓).
- T = 9 + (pos_exit - C). C = lit+rem (gate: rem>39 && max(tok,len)<0x4000).
- todo: host bytes census, rem<=39-side sweep (bounded), decompile 1:1, T1SRC.md.
