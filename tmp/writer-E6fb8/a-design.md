CR-1191 gap07b8 design (114 cells, wave decks, harness). [MEASURED]
||- 114 cells Decode+MOK 114/114 walk-exact dssum==n: W1 22 (20+2 rerun) multi-H/caps/1M-text; W2 20 hash/estimator/fresh22; W3 32 (20+12 XYZ-bisect) S5.5/census/>1M/E00-edges; W4 20 (19+lldb) SM66E-fringe/window/tot; W5 20 (+termcensus-8) term/tail/split.
||- preds locked pre-wave PRED_W1/W2/W3/W3X/W3Y/W3Z/W4/W5.md; results flushed RES_W1..W5.md; transcripts logs/{w1..w5,w3x,w3y,w3z,w4s,w4s2,replay,pad1,pad2,term}.log.
||- harness own ctypes-dlopen libcompression + own S2/S3 parser + own H-dump (harness.py-14452B); replay.py-7932B own-full-decoder; padcheck2.py-2007B; termcensus.py-1755B; w4census.py-499B; w4s_enc.py-147B.
||- order = gap-table-B8 items 1-23; decks w1..w5(+x/y/z).txt + w4s.cmds-251B + w4s2.cmds-172B + termcells.txt-218B.
||- verdicts GAP07B8.md-5744B; plan WAVEPLAN.md-2931B. no-commits.
