# GAP07B8 WAVE PLAN — E01-slice battery (P3)
Style: terse fragments. Order = gap-table B8 order. 5 waves, >=90 cells total. Flush each wave.
Harness: harness.py (own ctypes dlopen /usr/lib/libcompression.dylib + own S2/S3 parser + own H-dump).
Every cell: Decode+MOK. Every claim: pred=meas + bytes + transcript (logs/wN.log).

## waves
W1 multi-H + caps + 1M-text (items 1-3). 20 cells. file: w1.txt. pred: PRED_W1.md.
- 1a multi-H decode impl: E01 text/rand/per 8K..64K HUFFMAN-bearing blocks, huff_dump OK rate,
  sym counts vs footer counts, sha stability across rerun. 8 cells.
- 1b E01 tok/len caps: noisy large inputs push tc/lc toward 0x4000; record max tc/lc/dc seen,
  stop/recompute behavior. 6 cells.
- 1c E01 1M-text: 1M text seeds x3 + E05/E09 controls, block census, ratio ladder. 6 cells.

W2 hash-steps + estimator + fresh-22 (items 4-6). 20 cells. file: w2.txt. pred: PRED_W2.md.
- 2a hash-step sizes: L1/L5 totals around hb steps (2047/4095/8191/16383/32767/65535),
  byte-compare across step; E01 vs E05. 8 cells.
- 2b estimator formula: budget-spend fit, tokens vs literal/len/dist counts, spend/cell. 6 cells.
- 2c fresh-22 gate: n<=21 stored vs n>=22 compressed on pure run (E01 leg); 18..26 ladder. 6 cells.

W3 S5.5 + census + >1M + E00 edges (items 7-11). 20 cells. file: w3.txt. pred: PRED_W3.md.
- 3a S5.5-test3-vs-4: count<=10 RAW boundary (n=9/10/11 distinct-symbol carriers); HUFFMAN-vs-RAW
  size tie cells. 6 cells.
- 3b E01-vs-E05/09 byte-diff census: same inputs x4 gens, esha compare, ratio ladder E00<E01<E05<E09. 6 cells.
- 3c >1M inputs: 2M/4M text+rand E01, block count scaling. 4 cells.
- 3d E00-106B + E00-186: E00 n=106 ladder (100..112) + n=186 ladder (180..192); RAW-vs-COMP threshold. 4 cells.

W4 SM66E fringe + window-END + tot65186 (items 12-18). 20 cells. file: w4.txt. pred: PRED_W4.md.
- 4a SM66E rem<=39 cap: remainder-driven blocks rem 30..45, cap-at-39 check. 5 cells.
- 4b SM66E final!=full: final-block vs full-budget shape compare. 3 cells.
- 4c SM66E HUFFMAN-contents + step4-site + N1 lane-padding: content census, pad-zero check. 5 cells.
- 4d window-END 67/109/158 exact: end-ladder around 67/109/158 (matchdist + text tails). 5 cells.
- 4e tot65186-gap: totals around 65186 (65180..65192). 2 cells.

W5 term-2 + non-final-neg + tail-COMPRAW + tail-merge + raw-split (items 19-23). 20 cells. file: w5.txt. pred: PRED_W5.md.
- 5a term-2 mechanics: last-token len2 shape via H-dump tok bytes (rep0+escape census). 4 cells.
- 5b non-final negative: non-final blocks lack term-2 (same census, mid blocks). 4 cells.
- 5c tail-COMPRAW threshold: tail-merge tail 0..600 sweep, COMP-vs-RAW last block flip point. 5 cells.
- 5d tail-merge generality: tail-merge x gens/seeds, merge-or-split census. 4 cells.
- 5e raw-split sweep: rawsplit sizes 20K..200K, R/C/R pattern census. 3 cells.

Total: 100 cells. CLOSED/OPEN per item in GAP07B8.md. Evidence lines pred=meas + bytes.
