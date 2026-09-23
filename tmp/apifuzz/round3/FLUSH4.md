# R3 FLUSH 4 — task3 done (fuzz: B10/B10a/B11/B11b-g)

- B1..B9 rerun: 1158 keys / 2316 procs, counts cell-identical to R2.
- B10 lib huge-walk: 289-mutant shared corpus (crafted RAW/COMP huge-ds,
  ds-flip of valid COMP+RAW, END-cut/trunc, garbage, valid high-ratio,
  multi-block sums) x {walk new+old, dec new+old+apple} = 1445 procs.
  14 mutants walk >= MAX32 from <=8KB inputs (max 214G from 8001B).
- B10a arg-caps: 35 keys (NULL dst/src/walker x {2^31-1..2^64-1}) = 65
  procs. 16M/14FC/5PO. Apple S6.5 entry gate lands exactly at 2^31.
- B11 CLI cap: 289 dec-corpus + 14 enc (8 selector forms + 6 big to
  256M) x {new,old CLI} + 12 RT = ~620 procs. Diffs = 0.
- B11b..g ladder: valid zeros-COMP {1G..MAX} + enc {1G..3G} + garbage
  mixes + old-boundary bisection (1Gp1,1.75G,MAX-1M..MAX-511) = 78
  heavy procs. 7 CLI diffs, one signature: new exit0-full vs old
  exit10-empty on valid walks in (MAX-1024, MAX]; old clean fail-closed.
- Zero crash/hang/OOM/chatter/RSS-flag on EITHER target in all R3 runs.
  Exits subset of {0,10} in 600+ CLI runs.
- Next: task4 classify (B10 4x END-cut cell + M17 delta + zero-class).
