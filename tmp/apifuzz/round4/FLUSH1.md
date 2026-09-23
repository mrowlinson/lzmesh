# R4 FLUSH 1 — task1 done (R3 baseline read)

- R3 verdict GREEN contract, M17 cap PASS. 1158 legacy keys (B1..B9) + B10 289-mutant lib huge-walk + B10a 35 arg-caps + B11 303 CLI + B11b..g 39 ladder = ~4534 procs. 667 MATCH / 119 FAIL-CLOSED-OK / 61+2 PORT-ONLY-OK / 311 raw DIVERGE (same roots as R2: 289 bare-reject + 17 known-func + 3 apple-UB + 2 port-capable). Zero true defects. Zero-class clean on new build.
- R3 new-vs-old lib delta ZERO (1447/1447 EQ incl B10 289 W-EQ + 289 D-EQ). New-vs-old CLI: 7 diffs, single M17 signature (valid walk in (MAX-1024,MAX]: new exit0 exact, old exit10 empty). Invalid-huge to 214G: both exit10 <=2MB <0.2s.
- R3 triage flag: B10 END-cut cell (COMP END-cut ds>cap: port 90000 cap-prefix, apple 0; port==SPECFINAL S2.4/S4.8, pre-existing both libs).
- Harness R3: af_worker.c (W_STDIN/D_STDIN/X_HEX) + apifuzz.py B1..B9 + hugefuzz.py B10/B10a/B11/B11b-g. R3 frozen: lib 980bb5de, cli b083aea9.
- Live tree NOW: lib 525a0df3, cli 5b1a98b9 — BOTH differ from R3 frozen => new merge present (brief: M25 u21 SHAPE-R12). Non-git tree; version = md5 + M25 brief note.
- SPECFINAL-v2 read header (v2 = v1 + 37 query rulings; triage ref only). SHAPE-R12 API surfaces to probe per brief (no spec-source beyond triage).
- Next: task2 rebuild in round4/build/ copy + freeze (never touch portrepo tree or round3 files).
