
#### CR-925 — L6-miss: skip-ahead parity, odd-only visits
- Step: w9=pos-anchor; w19=pos+(w9>>8); w28=w19+1. I.e. step 1+(pos-anchor)>>8.
- Anchor init 1 (first byte literal). Anchor=match end after take.
- From 257 step 2, odd positions only. Pos 500 never visited.
- E1 (L6 P500 n1506): visits 495,497,499,501,503,505,507. 499/501 buckets empty (cand 0), eor nonzero -> skip. Zero verify-pass at test. Only take (507,999,rep0) tail.
- Neighbors' 6B windows straddle test/tail (guard-forced 6th-byte mismatch) or random bytes. No fitting window visited.
- x6 analog: L8 P1000 visits 991,995,999,1003,1007 (step 4). Windows 1000,1001,1002 unvisited. Miss.
