# COMPRAW5 — U1+U4 CLOSED: 3-mer 45 c3 66 @2664/3442 dist778 T3 +9B, island_end%6==1

Style: terse fragments. 352 unique cells (U1 51 + U4 297 + cross 4), 0 match fail, 0 walk fail, 0 encode-zero, all single-block.
Harness: compraw5_enc.c (dlopen /usr/lib/libcompression.dylib + dlsym 4 fns, NULL scratch, no link-time compression).
Dylib: /usr/lib/libcompression.dylib via dyld cache. Scratch e05: dec 65536, enc 1388428 every cell. e01 enc 1388428? (not logged; dec 65536).
Input: TOTAL 8192B. Sea rand seed 0xC0FFEE (random.Random.getrandbits(8) per byte, head f5 95 9e 2c 04 1f a9 6d 30 4c c4). Alt sea 0x1. Island A-run at P size S.
Verdict: single-block R=RAW (8198=n+6), C=COMP (8175..8193). Repro 8/8 shas match COMPRAW3 (S38..S48 P2000).
Correction: COMPRAW3 §c P1994 S47 left1 wrong; actual left5 (l0 1998, (1+1998)-1994=5, 5+42=47). Copy-paste from P1998 row.

## (a) U1 poison 2657..2673 — exact 3B repeat, not hash-state

Root: 3-mer `45 c3 66` @src2664 + @dst3442, count 2 in 8192, matchlen 3 (4th c7 vs b8 diff). 4-mer count1, 8-mer count1 (why COMPRAW3 missed: searched 8/4-mers only).
Dist: sym 0x31 (sb6 low1) + suffix 34 (0x62&0x3F) = (8<<6)+1+8*34-7 = 778. Src 3442-778=2664. Verified bytes eq True.
Bytes: src-8..+12 `d1 f8 31 49 83 5d 2b d0 45 c3 66 c7 e0 25 56 41 60 49 b1 40`; dst-8..+12 `bc 99 5a 8d 86 18 eb f7 45 c3 66 b8 4e 8c 8f 1e 0c 05 7c dc`.
Alt src8 `5b bf d6 2d 39 4c b5 24`, alt dst8 `0b bf 49 f6 58 0e 96 16` (both diff; window-alt breaks src only, dest stays orig).
S41 P2000 + S47 P1994 share island_end 2041, suffix identical, same candidate.

W8 sliding 8B alt [s,s+8) S41 P2000 e05 (25 starts 2653..2677): C iff window covers 2664/2665/2666 (s 2657..2666, 10 cells). All C: 8191 T2 L8158 l0 2006 m0 34, e05==e01 sha. All R: e05 R8198, e01 C8191 T2.

| s | v | e05sha8 | e01sha8 |
|---|---|---|---|
| 2653 | R | fc98f2bc0d7e1d68 | 3be94b98f6f16136 |
| 2654 | R | c72b40fa2dc8d925 | 8688cfd47d1c2a10 |
| 2655 | R | 0855392a278e8e63 | 913928cf810f372d |
| 2656 | R | 8237ead763c4d7e1 | 952bee09293f14f1 |
| 2657 | C | b22c7d471a460353 | =e05 |
| 2658 | C | 05033abdc2f197be | = |
| 2659 | C | c42e4743a781152f | = |
| 2660 | C | abf3cbbbef43e14c | = |
| 2661 | C | c8e86a08619308c4 | = |
| 2662 | C | 879dd21b47ff1c53 | = |
| 2663 | C | 20fc41901a8b122c | = |
| 2664 | C | 7f7b8903890d7ac6 | = |
| 2665 | C | bce9acde344d4e29 | = |
| 2666 | C | af786d7176576b2a | = |
| 2667 | R | ed95513d011bfa4c | e37ae4af77e518be |
| 2668 | R | 16c5937f3d307530 | da4a4bb6a9746594 |
| 2669 | R | e422dc4067fa1442 | fa51913e1146e58a |
| 2670 | R | 21459e8055a67782 | 6772b986016708dd |
| 2671 | R | c2edff9090b0742d | 4ff20f184a48eb2d |
| 2672 | R | d2e3398016afbfcc | 45a201f74d6b6b8d |
| 2673 | R | 7f6a004031e44932 | 4e4d728a318d800b |
| 2674 | R | 6e14c594b9fcf86c | 77b6412e13db6930 |
| 2675 | R | b14e1829c82dc9c4 | fb756f148978883d |
| 2676 | R | 810d3ce426f60ad5 | 2827cd9612316b29 |
| 2677 | R | a30e62475c8d3a78 | 278271e7da8b6a29 |

S1 single-byte alt @pos S41 P2000 e05 (25): C iff pos 2664/2665/2666 (3 cells). Same T2 dumps as W8 C.

| pos | v | e05sha8 | e01sha8 |
|---|---|---|---|
| 2653 | R | 5f5f0bd1c794a7ac | 7f7d2e0a81b3642c |
| 2654 | R | e958911899154369 | 4b2dc0debc345f92 |
| 2655 | R | b0df259b0aec2acc | 7357c98584b899fc |
| 2656 | R | 3f3792965712fdb9 | c2d3f42fc2d74b50 |
| 2657 | R | 7aa578f5e367daa8 | ff75f2c6eab59bf5 |
| 2658 | R | f05e1897f84fac7d | 7761020981d57f38 |
| 2659 | R | a6889a7f12f3da90 | 9933a23de73aa3c6 |
| 2660 | R | 35f5b1b1f701414e | 9bd93f626e04ab0c |
| 2661 | R | 01429231e941ca4f | e104950d57491325 |
| 2662 | R | a1e81dc02cc485b9 | 8963105a91da3d19 |
| 2663 | R | f942cbc29c2d5d26 | 81c50ec41c8a742b |
| 2664 | C | bdf4380ecb4ab7b9 | =e05 |
| 2665 | C | 8639c68f0f7dac28 | = |
| 2666 | C | bfb35d73fd3f70fb | = |
| 2667 | R | 722dcbde3fab08d1 | 9499c8fdd05b6588 |
| 2668 | R | 74277a05088d4b92 | 3110a575f8d71207 |
| 2669 | R | f795c511b984b7e1 | 22f70fdebcfafd46 |
| 2670 | R | a88d8511309f0751 | 99f9eae6a2ecfbd2 |
| 2671 | R | ff55f8dbedd7408e | cc5f793c6a73e8e6 |
| 2672 | R | a6bfff0699d45d1b | 73577638324bb02a |
| 2673 | R | 0705cfafc01ddb2e | b58bfd0ccf6e168c |
| 2674 | R | d3262b431acc7e82 | fbfdfeba2ef1260c |
| 2675 | R | 88d6ccf2bdea9e23 | 2688d3ec78413818 |
| 2676 | R | 6a2b33e56635f763 | 61e47199b40176db |
| 2677 | R | d8c4e42b5ef053bb | 7b3ff2cfd40fd5b7 |

Token dumps (all T2 identical toks/lens; lits differ by suffix bytes -> shas differ):
Base R e01: C8191 t2 L8158 l0 2006 m0 34 toks `c7 c0` lens `ff d3 07 00 00 19 ff 04 18 00 00` sha10bad5d369117c48.
W8-2657 C e05==e01: same toks/lens/L/l0/m0, sha b22c7d471a460353. S1-2664 C: same, sha bdf4380ecb4ab7b9.
R e01 (w8-2653, s1-2653): same toks/lens, shas 3be94b98f6f16136 / 7f7d2e0a81b3642c.
State bit flips: 3-mer present -> e05 lazy takes T3 (+9B: +1tok +5len +1dist +5bs -3lit), 8191+9=8200>8193 gate -> R. Broken -> T2 8191 keep. e01 never takes (single 8B hash, min9); e05 three hashes incl short.

## (b) U4 T3 trigger P1994 S47 neighborhood P1978..2010 x S43..51 (297 cells)

Counts: T3 kept 32, R 19 (discarded T3), T2 246. All single-block match1. e01 always T2 where checked (51/51 T3+R cells).
Boundary: diagonals P+S = island_end, trigger iff island_end % 6 == 1. 7 triggers in range: 2023,2029,2035,2041,2047,2053,2059.
Same 2nd match all: dst3442 src2664 len3 dist778 (sym31 bs `62 01 00 00 08`), tok2 lit4747 (8192-3445). tok1 lit = 3442-island_end.
Matrix (2=T2 C, 3=T3 C, R=RAW discarded T3):

| P/S | 43 | 44 | 45 | 46 | 47 | 48 | 49 | 50 | 51 |
|---|---|---|---|---|---|---|---|---|---|
| 1978 | 2 | 2 | R | 2 | 2 | 2 | 2 | 2 | 3 |
| 1979 | 2 | R | 2 | 2 | 2 | 2 | 2 | 3 | 2 |
| 1980 | R | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 |
| 1981 | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 |
| 1982 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 2 |
| 1983 | 2 | 2 | 2 | R | 2 | 2 | 2 | 2 | 2 |
| 1984 | 2 | 2 | R | 2 | 2 | 2 | 2 | 2 | 3 |
| 1985 | 2 | R | 2 | 2 | 2 | 2 | 2 | 3 | 2 |
| 1986 | R | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 |
| 1987 | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 |
| 1988 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 2 |
| 1989 | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 2 | 2 |
| 1990 | 2 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 3 |
| 1991 | 2 | R | 2 | 2 | 2 | 2 | 2 | 3 | 2 |
| 1992 | R | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 |
| 1993 | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 |
| 1994 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 2 |
| 1995 | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 2 | 2 |
| 1996 | 2 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 3 |
| 1997 | 2 | 3 | 2 | 2 | 2 | 2 | 2 | 3 | 2 |
| 1998 | 3 | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 |
| 1999 | 2 | 2 | 2 | 2 | 2 | R | 2 | 2 | 2 |
| 2000 | 2 | 2 | 2 | 2 | R | 2 | 2 | 2 | 2 |
| 2001 | 2 | 2 | 2 | R | 2 | 2 | 2 | 2 | 2 |
| 2002 | 2 | 2 | R | 2 | 2 | 2 | 2 | 2 | 3 |
| 2003 | 2 | R | 2 | 2 | 2 | 2 | 2 | 3 | 2 |
| 2004 | R | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 |
| 2005 | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 |
| 2006 | 2 | 2 | 2 | 2 | 3 | 2 | 2 | 2 | 2 |
| 2007 | 2 | 2 | 2 | R | 2 | 2 | 2 | 2 | 2 |
| 2008 | 2 | 2 | R | 2 | 2 | 2 | 2 | 2 | 3 |
| 2009 | 2 | R | 2 | 2 | 2 | 2 | 2 | 3 | 2 |
| 2010 | R | 2 | 2 | 2 | 2 | 2 | 3 | 2 | 2 |

Per-diagonal (sum=island_end, lit1=3442-sum, m1=3 all, dist778 all):
2023: R3 (1978,45 56251d5065ae6ea0; 1979,44 b514599ab6dad19a; 1980,43 7948dade59f28731), e01 all C8185 T2. T3 0 kept (small S, all over gate).
2029: T3 5 (1978,51 8188 7cc0e001fc17d5ff; 1979,50 8188 1382f11dfadf8362; 1980,49 8188 51aa52e1f65d5b13; 1981,48 8188 5873a87dcaee0bdb; 1982,47 8188 4070c74b0c22308d lit1413), R4 (1983,46 d381b10574293b39; 1984,45 00e9dd6d4bee9201; 1985,44 cada9e84a8277d56; 1986,43 61d81074825ec100).
2035: T3 7 (1984,51 8190 0b61c684161953cb through 1990,45 8190 67123449ab7e801f lit1407), R2 (1991,44 34e68ffc359796a4; 1992,43 32da4202c726e802).
2041: T3 9 (1990,51 8184 a90b3e62f2330402 l0 1990; 1991,50 8192 1f88ad1db8ce0c8b; 1992,49 8192 e8fe1e175c49a05d; 1993,48 8192 8a662d3e75737b0c; 1994,47 8192 5b85358452262f90; 1995,46 8192 2a55e206ba48f177; 1996,45 8192 815c264f0e7b8992; 1997,44 8192 aea9bbc007f59cc2; 1998,43 8192 bac19a0f7a4b055f; lit1401), R0.
2047: T3 3 (1996,51 8186 c22045c902fcf640; 1997,50 8186 4f0cf15e78892882; 1998,49 8186 bcd79c5619482529 lit1395), R6 (1999,48 0e92862e5dce0f1d; 2000,47 ff263a6ec94ec8e6; 2001,46 438ae4a15eb0fde3; 2002,45 b79199ff6702a5e7; 2003,44 06b28b3c1b93f765; 2004,43 38b463b60ec888d0).
2053: T3 5 (2002,51 8188 40feb5920530538f through 2006,47 8188 828a0a75314edebf lit1389), R4 (2007,46 29e02a4ad56263a1; 2008,45 f775ec7ef7ddd34d; 2009,44 8ebc88073ec9e9ae; 2010,43 4c391ca28abac448).
2059: T3 3 (2008,51 8190 8d1d40e4de1c996f; 2009,50 8190 eacba40949848bb8; 2010,49 8190 292d285b2b405b6a lit1383), R0 in range.
T3 dumps all: flags 0x200 modes [0,0,0,1] toks `c7 e1 c0` dist `31` bs `62 01 00 00 08` l16. Samples: P1982S47 fo8177 bo8172 L8143 replay lit1982/m46, lit1413/m3, lit4747/m2. P1990S45 fo8179 L8145 lit1990/m44, lit1407/m3. P1994S47 fo8181 bo8176 L8147 lit1998/m42, lit1401/m3 (left5). P1996S51 fo8175 L8141 lit1998/m48, lit1395/m3. P2006S47 fo8177 L8143 lit2006/m46, lit1389/m3. P2010S49 fo8179 L8145 lit2014/m44, lit1383/m3.
T2 baseline same island_end (e01): t2 l11, toks `c7 c0`, no dist/bs. Ex P1994S47 e01 C8183 L8150 lens `ff cb 07 00 00 21 ff 04 18 00 00` sha e347d44907341eec.
Shape: trigger = island_end%6==1 (period 6). Keep vs discard = margin: T2enc+9<=8193 keep T3 else R. Larger S keeps, smaller discards. L0 bands: 1982 (P1978..82), 1990 (P1983..90), 1998 (P1991..98), 2006 (P1999..06), 2014 (P2007..10); left=(1+l0)-P 1..8.

## (c) cross U1xU4 (P1994 S47 + poison windows)

| cell | algo | v | enc | t | L | l0 | m0 | m1 | lit1 | sha8 | toks/lens/dist/bs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 orig | e05 | C | 8192 | 3 | 8147 | 1998 | 42 | 3 | 1401 | 5b85358452262f90 | c7 e1 c0 / ff cb..21 ff 76.. ff 88.. (16B) / 31 / 62 01 00 00 08 |
| C1 orig | e01 | C | 8183 | 2 | 8150 | 1998 | 42 | 2 | 6151 | e347d44907341eec | c7 c0 / ff cb..21 ff 04.. (11B) / - / - |
| C2 w2657-8 | e05 | C | 8183 | 2 | 8150 | 1998 | 42 | 2 | 6151 | 2f1bfeff98383d37 | =T2 (e05==e01) |
| C2 w2657-8 | e01 | C | 8183 | 2 | 8150 | 1998 | 42 | 2 | 6151 | 2f1bfeff98383d37 | = |
| C3 w2665-8 | e05 | C | 8183 | 2 | 8150 | 1998 | 42 | 2 | 6151 | 17be4097a9d21c5a | =T2 |
| C3 w2665-8 | e01 | C | 8183 | 2 | 8150 | 1998 | 42 | 2 | 6151 | 17be4097a9d21c5a | = |
| C4 w2657-16 | e05 | C | 8183 | 2 | 8150 | 1998 | 42 | 2 | 6151 | 4513c19b2b797562 | =T2 |
| C4 w2657-16 | e01 | C | 8183 | 2 | 8150 | 1998 | 42 | 2 | 6151 | 4513c19b2b797562 | = |

Interact YES. Poison kills T3: e05 falls T3 8192 -> T2 8183 (-9B), byte-identical e01. Diffs T3|T2: toks c7 e1 c0|c7 c0; lens 16B|11B (first 6B `ff cb 07 00 00 21` same tok0; tail `ff 76 05.. ff 88 12..` vs `ff 04 18..`); L 8147|8150 (+3 lits replace m3); d1|d0; bs5|0. Cost +9 = +1tok+5len+1dist+5bs-3lit.
Same for U1 S41: T2 8191+9=8200>8193 -> R. S47 margin absorbs (+9 still <=8193 for large S).

## (d) verdicts

U1 mechanism: NOT hash-state. Exact 3-mer `45 c3 66` src2664 dst3442 (only pair in 8192) enables e05-lazy 2nd match mlen3 dist778. Present -> T3 attempt +9B over T2; S41 T2 8191 -> 8200 over gate 8193 -> RAW. Alt byte @2664/5/6 breaks -> T2 keep. W8 C iff covers 2664..66 (s2657..66). Proves short-hash path in e05 (three hashes), e01 single-hash blind. Breaks spec S3.9c min9-fresh claim (len3 fresh taken).
U4 mechanism: same 3-mer, same match (3442/2664/778). Trigger boundary island_end%6==1 (P+S ≡1 mod6), 7 diagonals in range. At trigger, e05 takes T3, e01 stays T2. Keep iff T2+9<=8193 (margin rule). Lit1=3442-island_end (1413..1383 step -6). Why %6 unresolved (hash-bucket phasing? lazy cost tie? needs table instrumentation).
Port-harness: MUST reproduce short-hash len3 + lazy take (e05) vs skip (e01) + gate enc<=8193 + recent/dist/bs costing byte-exact for byte-identity (S5.1/S5.2: heuristics+tie-breaks contract). Either verdict CORRECTNESS-ok (all decode match1). Harness MUST gate on byte-compare vs Apple, never round-trip alone (S5.2.b). Decoder no change (T2/T3/RAW all valid, replay per spec). Must include 3-mer vectors (2664/3442, island_end%6==1 diagonals, S41R/S47C pair) in conformance.

## Artifacts

compraw5_enc.c, compraw5_enc, c5lib.py, repro.py/log (8/8 OK), check_u4.py/log, check_link.py/log, check_3mer.py/log, run_u1.py/log (51x2=102 enc), run_u4.py/log (297+51=348 enc), run_cross.py/log (8 enc), dump_r.py/log, dump_u4diag.py/log, audit_spot.py/log, COMPRAW5.md, work/ (~500 .bin/.lz).
Counts: U1 51 unique (1 base +25 w8 +25 s1) x2 algos; U4 297 unique e05 +51 e01 (T3/R only); cross 4x2; repro/diag/audit ~30. Total unique ~352. Audit: walkfail 0, multi 0, matchfail 0, enczero 0 (logged + spot).

## Unresolved

1. Mod6 trigger phasing: why island_end%6==1 enables short-hash take? Hash-bucket occupancy vs position? Lazy cost formula tie? Needs hash-table dump (identifiers unknown) or finer P sweep (step1 P, fixed island_end? impossible: P+S const moves both; try fixed P vary S to isolate? already diagonals; need fixed island_end vary P/S along diagonal done: all same trigger, so island_end only, not P/S separately. Next: vary TOTAL (hash_bits step) or sea prefix to shift phasing).
2. Short-hash widths: which of three hashes finds len3? 3B? 4B with first-3 match? 8B with collision? NeedsPrime? 3-mer unique, 4-mer unique, so not collision. Likely dedicated short hash. Width unresolved.
3. Gate exact form still open (enc<=8193 observed; 8200 inferred unobserved; no 8194..8197 kept). Attempt size 8200 inferred (+9), not measured (encoder discards).
4. Min9-fresh spec claim falsified by len3 fresh (e1). Scope: does min9 hold for initial match (tok0) but not lazy p+1/p+2? Tok0 m0 all >=32 here. Needs crafted initial-len3..8 test.
5. Left bands l0%8==6 (1982/1990/1998/2006/2014): which bucket/state decides? e01==e05 so match-finder, not lazy. Unresolved (same as COMPRAW3 U5).
