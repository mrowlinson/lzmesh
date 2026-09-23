# HASHWORD — matchfinder hash-word probing (0xE05)

Claim S3.9.c: hashes 8B words + needs 9B look-ahead, hence encoder min-match 9. UNPROVEN. Tested live host codec 0xE05, own C harness + scripts. [MEASURED] = observed token bytes/counts. [INFERRED] + chain. [APPLE-DOC] = lazy parser per KICKOFF/03.

## Framing walk (own, verified first)

- 0B -> `ff`, 1B. [MEASURED]
- 16xA -> RAW 22B. 21xA -> RAW 27B. 22xA -> COMP 23B. Threshold 21 stored / 22 compressed. [MEASURED]
- 100+ encodes N=0..313, RAW+COMP single-block. All: sum decoded_size == inlen, FF lands final byte, zero trailing. [MEASURED]
- Token parse per 02 S3.9/S3.10/S3.12 (allowed read). RAW/REPEAT only. HUFF cases noted, tokens still RAW. [MEASURED]

## 1. Early-divergence lattice P32=0..31, N=64, D=32, XOR FF at k

- k=1: enclen 61. tc1 litc33 dc1. t0 fd lit32 NEW mlen31. Prefix 0 miss, suffix 31 hit. [MEASURED]
- k=2: 62. tc1 litc34. t0 fc lit33 NEW 30. Prefix 1 miss, suffix 30 hit. [MEASURED]
- k=3: 63. tc1 litc35. t0 fb lit34 NEW 29. Prefix 2 miss, suffix 29 hit. [MEASURED]
- k=4: 63. tc2 litc33. t0 e1 lit31 NEW 3. t1 47 lit1 rep0 28. Prefix 3 hit. [MEASURED]
- k=5: 63. t0 e2 NEW 4. t1 47 rep0 27. [MEASURED]
- k=6: 63. t0 e3 NEW 5. t1 27? 26. t1 rep0 26. [MEASURED]
- k=7: 63. t0 e4 NEW 6. t1 rep0 25. [MEASURED]
- k=8: 63. t0 e5 NEW 7. t1 rep0 24. [MEASURED]
- k=9: 63. t0 e6 NEW 8. t1 rep0 23. [MEASURED]
- k=10: 63. t0 e7 NEW 9. t1 rep0 22. [MEASURED]
- k=11: 63. t0 e8 NEW 10. t1 rep0 21. [MEASURED]
- k=12: 63. t0 e9 NEW 11. t1 rep0 20. [MEASURED]
- Random P32 control k=1..5: same pattern (1..3 single, 4..5 double, prefix 3,4). [MEASURED]
- Verdict: positions 1..3 participate, 4+ do not. Divergence in 1..3 breaks start hash (miss). Divergence 4+ preserves (hit). [INFERRED chain: k=1..3 miss (first-3 not identical) + k=4..12 hit (first-3 identical, 4th+ differs) -> width 3]

## 2. Length-9 pairs carrier200+P9+P9', N=218, P9=0..8, XOR FF at p

- exact: enclen 40. tc2 litc10 dc1. t0 07 rep0 199. t1 e7 lit9 NEW 9. Full 9 hit. [MEASURED]
- p=1: 43. tc2 litc19 dc0. t1 c0 lit18 rep0 2 (trunc). Prefix 0 miss, suffix 8 miss (rem 8<9). [MEASURED]
- p=2: 43. same. Prefix 1 miss, suffix 7 miss (rem 7<9). [MEASURED]
- p=3: 43. same. Prefix 2 miss, suffix 6 miss (rem 6<9). [MEASURED]
- p=4: 48. tc3 litc16 dc1. t1 e1 NEW 3. t2 c0 lit6 2. Prefix 3 hit (loses +5 vs 43, still taken). Suffix 5 miss (rem 5<9). [MEASURED]
- p=5: 47. t1 e2 NEW 4. t2 lit5. Prefix 4 hit (loses +4). [MEASURED]
- p=6: 46. t1 e3 NEW 5. Prefix 5 hit (loses +3). [MEASURED]
- p=7: 45. t1 e4 NEW 6. Prefix 6 hit (loses +2). [MEASURED]
- p=8: 43. t1 e5 NEW 7. t2 80 lit2. Prefix 7 hit (ties 43). [MEASURED]
- p=9: 42. t1 e6 NEW 8. t2 40 lit1. Prefix 8 hit (wins -1). [MEASURED]
- Verdict: all 9 positions matter for 9B exact. Any single divergence breaks full-9. Prefix taken iff first-3 identical (p>=4) + rem 9 at start. Suffix never (rem<9 at suffix start). [INFERRED chain: p=1..3 miss (first-3 differ) + p=4..9 hit (first-3 same) + suffix rem<9 miss -> hash 3 + look-ahead 9]

## 3. Short-hash fresh vs rep (remaining = N-pos)

Fresh middle carrier200+P32+TEST+GAP32, rem>=33:

- L=1: 90. tc2 litc66 dc0. t1 c0 lit65 2. Miss. [MEASURED]
- L=2: 91. tc2 litc67. t1 lit66. Miss (first-3 [0,1,100] vs [0,1,2] differ). [MEASURED]
- L=2 with GAP[0]=2 (first-3 [0,1,2] same): 96. t1 e1 NEW 3 (TEST2+GAP1). Hit. [MEASURED]
- L=3: 97. tc3 litc65 dc1. t1 e1 NEW 3. Hit (4th differs [100 vs 3], 4B/8B would miss). [MEASURED]
- L=4: 97. t1 e2 NEW 4. Hit (loses). [MEASURED]
- L=8: 97. t1 e6 NEW 8. Hit (loses). [MEASURED]
- L=9: 97. t1 e7 NEW 9. Hit (wins). [MEASURED]
- Verdict fresh min 3 (hash width exactly 3). [INFERRED chain: L=2 miss (needs 3rd) + L=3 hit (4th differs) -> width 3]

Fresh remaining sweep L=4 fixed, TAIL t, rem=4+t:

- rem=8: 65. tc2 dc0. Miss. [MEASURED]
- rem=9: 70. tc3 t1 e2 NEW 4. Hit (loses +4, still taken). [MEASURED]
- rem=10: 71. Hit. rem=14: 75. Hit. [MEASURED]
- Verdict: look-ahead exactly 9 (rem 8 miss, 9 hit, same L). [INFERRED chain: fixed L=4, only rem varies -> threshold 9]

Fresh at end carrier200+P32+prefix (rem=L):

- L=4: 61. No match. L=8: 70 HUFF lit, no match. L=9: 63. Match. [MEASURED]
- Verdict: end threshold 9 is look-ahead (rem=L<9 miss), not hash (hash would hit, first-3 same). [INFERRED chain: middle L=4,8 hit + end L=4,8 miss -> rem, not L]

Rep end carrier200+P32+P32+GAP8+TEST (rem=L, D=32 rep0):

- L=2..8: 75..81. t2 c0 lit=8+L 2 (trunc). Miss (e.g. L=8 would win -8 (73 vs 81) yet rejected). [MEASURED]
- L=9: 74. t2 c7 lit8 rep0 9. Hit. L=12: 74. t2 rep0 12. Hit. [MEASURED]

Rep middle +TAIL32 (rem>=33):

- L=1: 106. tc3 litc74. Miss (format min 2). [MEASURED]
- L=2: 107. t2 c0 lit8 rep0 2 (TEST2 hit). Hit. [MEASURED]
- L=3: 107. t2 c1 rep0 3. Hit. L=4: 107. t2 c2 rep0 4. Hit. L=8: 107. t2 c6 rep0 8. Hit. L=9: 108. t2 c7 rep0 9. Hit. [MEASURED]
- Verdict rep min 2 (format min), not 9. [INFERRED chain: middle L=1 miss + L=2 hit -> min 2]

Rep remaining sweep L=4 fixed, rem=4+t:

- rem=8: 81. tc3. Miss. [MEASURED]
- rem=9: 80. tc4 t2 c2 rep0 4. Hit. rem=10: 81. Hit. [MEASURED]
- Verdict: rep look-ahead exactly 9 (same as fresh, parse-loop, not hash — rep uses memcmp, no hash). [INFERRED chain: fixed L=4, rem threshold 9 + rep needs no hash -> look-ahead is parser, not hasher]

Contrast:

- Fresh: hash 3 + look-ahead 9. Greedy: takes losing 3..8 in middle (e.g. L=3 loses +5 (97 vs 92), still taken). [MEASURED+INFERRED]
- Rep: no hash (memcmp recent) + look-ahead 9 + min 2. Takes winning 2..8 in middle, rejects winning 2..8 at end (rem<9). [MEASURED+INFERRED]
- No evidence for 8B hash. 3B explains all hits. Any 8-match contains 3-match, 3B finds superset. [INFERRED]

## Verdicts on S3.9.c

- "Hashes 8-byte words": REFUTED as sole width. Width exactly 3. Evidence: middle L=3 hit with 4th differing (8B/4B would miss) + middle L=2 miss with 3rd differing (2B would hit). [MEASURED+INFERRED]
- "Needs 9 bytes look-ahead": CONFIRMED, both paths. Evidence: fixed-L rem sweeps 8 miss / 9 hit for fresh L=4 (65 vs 70) + rep L=4 (81 vs 80). [MEASURED+INFERRED]
- "Hence encoder min-match 9 / never selects fresh <9": REFUTED as absolute. Fresh 3..8 taken in middle (e.g. k=4 prefix 3, P9 p=4 prefix 3, middle L=4,8). Rep 2..8 taken in middle. Min-match 9 is emergent for isolated at-end (rem=L, so L<9 -> rem<9 -> miss), not parser min. [MEASURED+INFERRED]
- Lazy parser exists per Apple docs. [APPLE-DOC]

## Unresolved

- Three hashes (S5.7): only 3B proven. Other two widths/counts unknown. 8B as additional hash not ruled out (redundant: any 8-hit is also 3-hit, behavior identical here). Needs collision/eviction tests (hash function unknown).
- Greedy losing takes (fresh 3 loses +5 yet taken): cost model unknown. Lazy thresholds (+1/+2, penalties) not probed here.
- k=24..29 N=64 RAW vs k=30 COMP non-monotonic: size model predicts k=28,29 should win (67,66<70) but RAW. Possible hash-table sizing (N=64 bits 11 vs N=264 bits 13) or lazy. Needs N-sweep with fixed k.
- HUFF literals at litc=41 (L=8 end): Huffman pay threshold not mapped. Tokens still RAW, decisions readable, but size comparisons across HUFF/RAW need care.
- Level dependence: all here 0xE05 (level 5). Levels 0,1,9 hash/look-ahead may differ (L1 fast path: rep0 2B + single hash, no lazy per 02). Not tested.
- Distance>32, window>>: only D=32 (+D=1 carrier). Larger D suffix/bitstream same logic, but hash eviction at scale untested.
