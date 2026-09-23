# R4 FLUSH 4 — task3 done (fuzz: full battery on M25)

- B1..B9 rerun: 1158 keys / 2316 procs, wall-stripped logs byte-identical to R3, summaries identical.
- B10 lib huge-walk: 289-mutant corpus (byte-identical to R3) x {walk new+old, dec new+old+apple} = 1445 procs. 289/289 W-EQ, 289/289 D-EQ (M25 lib == R3 lib), 285 MATCH + 4 same-cell DIVERGE vs apple, 14 huge walks.
- B10a arg-caps: 35 keys / 65 procs. 16M/14FC/5PO, summary identical to R3.
- B11 CLI cap: 303 keys x {M25,R3 CLI} + 12 RT = 618 procs. 0 diffs, all CAP-OK, 12 RT-OK.
- B11b..g ladders: 45 keys (13+4+6+4+12+6, KEY-lists identical to R3; R3 report's "39" was an undercount, actual 45) x 2 CLIs = 90 procs. ALL 0 diffs — incl dec-compMAX/dec-MAXm1/dec-MAXm64/dec-MAXm256/dec-MAXm768/512/511 where R3-vs-R2 diffed: M17 full-MAX reach preserved in M25 (both exit0, byte-exact 2G-1 zeros, sha 25ba9187).
- B12-S1 SHAPE fixtures: 28/28 SHAPE-EQ (4 levels x 7 inputs, X_HEX byte-identical new vs old lib).
- B12-S2 SHAPE CLI matrix: 52/52 SHAPE-EQ (e00/e01/e05/e09 x 13 inputs, new vs old CLI byte-exact), 52/52 W-EQ, 52/52 D-MATCH3 (new==old==apple); RT 48 OK + 4 empty-input RT-FAIL proven harness artifact (dec(0xFF) exit10 0B on BOTH CLIs, all 3 libs ret 0 — pre-existing zero-output discipline, not a delta).
- Zero-class: no PORT-*/CLI-*/TIMEOUT/NORESULT/CHATTER/RSS-FLAG anywhere; CLI exits subset of {0,10} (180x0/516x10) in 800+ CLI runs.
- Total ~5006 worker/CLI procs.
- Next: task4 classify + task5 APIFUZZ-R4.md.
