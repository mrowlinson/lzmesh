# BUDGET — block-splitting rule measurement (clean-room budget track)

Host: macOS 27.0 26A428 arm64. Codec: live `compression_encode_buffer` 0xE05. [MEASURED]
Scratch: dec 65536, enc 1388428 via own `scratch.c`. [MEASURED]
Harness: own `walk.c` + `foot.c` + `gen.py` (+ `sweep/prefix/nofixed/budget_fit/fit_search`). All source in this dir. No other reads. [MEASURED]
Seed-fixed: `random.Random(seed)`, bytes mode `0..A-1`, 256=`getrandbits(8)`. Default seed 12345 unless noted. [MEASURED]

## 0. Own block walk verified first — do not trust numbers without this

186/186 streams walk_ok=1, sum_decoded==in_len, terminator 0xFF on final byte, 0 trailing. [MEASURED]
Tags only 0x00/0x01/0xFF. Raw advance 5+u32le(ds@1), payload verbatim vs input at running offset. Comp advance u16le(fo@7)+10. [MEASURED]
Roundtrip decode==input 186/186 (len>0). Determinism: 2 encodes alpha4-500K sha256 `92c1a480…c1c9` identical; alpha128-500K identical. [MEASURED]
Footer C8-C12 (tok!=0, tok/lenc/litc<=ds, distc<=tok): 309/309 compressed blocks pass. Justifies footer parse for §2. [MEASURED]
Degenerate: 0B→`ff` len1; 1B `A`→`00 01…41 ff` len7; 1K random256→single raw 1005+ff=1006=size+6; 1K alpha4→single comp ds1000 el419+ff=420. [MEASURED]

## 1. Raw-size progression — random-alphabet, 0xE05, seed 12345

### 1a. alpha4 (bytes 0..3) — full 100K→5M sequences [MEASURED]

100K enc30327 n3: 16721/5368, 39167/11814, 44112/13144(partial).
200K enc59889 n4: 16721, 39167, 76735, 67377(partial).
500K enc149234 n8: 16721, 39167, 76735, 76919, 76788, 76922, 76968, 59780(partial).
1M enc297907 n15: 16721, 39167, 76735, 76919, 76788, 76922, 76968, 76722, 76626, 76807, 76880, 76791, 76735, 76902, 22317(partial).
2M enc595415 n28: leading 7 identical to above; steady 76626..76968; last 24088(partial).
5M enc1487601 n67: leading 7 identical; steady 76626..77192; last 26435(partial).
Format: ds/el. el=fo+10. bo mostly 9 (blk0 11).

Ratios ds1/ds0=39167/16721=2.342; ds2/ds1=76735/39167=1.959; ds3/ds2=76919/76735=1.002. [MEASURED]
Warm-up: 2 doublings then flat. Steady (blk3..n-2): 500K mean76899.2 min76788 max76968 stdev67.1 n4; 1M mean76823.6 stdev99.4 n11; 2M mean76803.7 stdev96.2 n24; 5M mean76840.3 min76626 max77192 stdev101.1 n63. [MEASURED]
Verdict: warm-up YES, 2 steps. Steady YES, ~76840 flat across totals (drift <100). [INFERRED chain: sequences above]

### 1b. alpha8 — Part-A-like numbers [MEASURED]

500K enc226610 n11: 9446/4518, 22041/10332, 48451/22279, 51202/23004, 52255/23440, 52772/23897, 53024/23861, 53359/24115, 53372/24078, 53602/24252, 50476/22833(partial).
5M enc2274184 n94: blk0-2 identical; blk3 51202 … blk92 54351; last 35827(partial).
Ratios: 22041/9446=2.333; 48451/22041=2.198; 51202/48451=1.057. [MEASURED]
Steady 5M blk3..92 n90 mean54269.3 min51202 max54649 stdev501.4. Late blk10..92 mean54393.4 stdev155.6. Early 500K blk3..9 mean~52800. Drift +1500 early→late, then flat. [MEASURED]
Seed sweep 500K blk0: 9506,9428,9497,9450,9486,9446 (s=1,2,999,42,777,12345). Range 9428..9506 span78. blk1 21936..22147 span211. blk2 48404..48666 span262. [MEASURED]
Part A S2.9c/S5.4e claims 9503,22028,48503,~53000. All lie inside our seed ranges (9503 in 9428..9506; 22028 in 21936..22147; 48503 in 48404..48666). 500K steady ~52800 close to ~53000; 5M late ~54393 higher (+1400). [MEASURED vs UNPROVEN hypothesis]
Verdict: warm-up YES. Steady YES but alphabet-specific + slow drift for a8 (window/match effect, unresolved). Absolute 53K NOT universal — see 1c. [INFERRED chain: 1a+1b+1c]

### 1c. Other alphabets 500K seed12345 [MEASURED]

a2 enc91473 n7: 23421/4344, 46798/8581, 89661/16329, 89158/16305, 88790/16279, 89193/16278, 72979/13356(partial). Ratios 1.998,1.916,0.994. Steady ~89000.
a16 enc296847 n15: 9876/5705, 19187/11148, 37125/21631, 37593/22022, 38030/22575, 38221/22735, 38409/22868, 38756/23093, 38694/23114, 38864/23206, 39114/23407, 39014/23330, 38989/23282, 39183/23346, 8945/5384(partial). Ratios 1.943,1.935,1.013. Steady ~38000..39100, slow rise.
a32 enc325579 n12: 13467/8795, 26235/17091, 50163/32597, 50054/32554, 49857/32454, 50169/32650, … steady ~49800..50100. Ratios 1.948,1.912.
a64 enc378026 n10: 15916/12118, 31653/23982, 60590/45840, 60593/45823, 62088/46723, 60564/45815, … steady ~60450..62088. Ratios 1.989,1.914.
a80+ stable incompressible (see 1d).
a256 100K/500K: single raw ds==in_len, enc==in_len+6. No progression (second-level fallback). [MEASURED]
a4 seeds blk0: 16536,16481,16623,16536,16721 (s=1,2,999,42,12345). Span 240. [MEASURED]

U-shape ds0 vs alpha (500K): a2 23421 → a4 16721 → a8 9446 (min) → a16 9876 → a32 13467 → a64 15916 → a80+ 16385. [MEASURED]
Encoded el0 vs alpha monotonic: 4344,5368,4518,5705,8795,12118,13104..14397..15808 (a2..a200). [MEASURED]
Verdict: no universal raw size. Budget in estimated-encoded bytes, raw per budget varies by compressibility/match rate. [INFERRED chain: U-shape + §2 S1 fit]

### 1d. Incompressible plateau alpha80..200 — budgets revealed [MEASURED]

500K seed12345:
a80: 16385/13104, 32760/26196, 62448/49909, 62448/49935, … (blk1 -8 vs 32768).
a96: 16385, 32768, 62448, 62444(-4), … a100: 16385,32768,62448,62444(-4). a110: 16385,32768,62448,62448. a120: 16377(-8),32768,62440(-8),62448. a128: 16385/14397, 32768/28734, 62448/54709 ×6, 62436(-12), … a150: same. a192: same. a200: same.
Seeds a128 500K blk0 always 16385 (s=1,2,999,12345). blk1 32768 except s=1 32760(-8). Steady 62448 except -4..-16 dips (62436,62440,62444,62432). El 14397,28734,54709 stable. [MEASURED]
a64-78 unstable: blk0 15916..16385, blk1 31653..32768, bo 9..339 (mode flips). Threshold ~80. [MEASURED]
High threshold 200K: a249 all-comp blk0 fo16383 ds16385 el16393 (el>raw16390 by 3 yet kept); a250 blk0 raw ds16385 (fallback, same boundary), rest comp; a252 mixed raw+comp; a254 single raw 200005+ff (second-level). a250 500K: blk0 raw 16385, blk1-8 comp 32768/62448, blk9 raw 13715. [MEASURED]
Zeros/period64 500K: single comp ds500000 el26/96. Budget never hit (S1≈7). [MEASURED]

Verdict: incompressible ds == budget (+1 first block). B0≈16384, B1≈32768, Bmax≈62448. Dips -4..-16 = accidental matches (footer shows tok3/distc1 vs tok1/distc0, S1 same — see §2). [INFERRED chain: ds + footer §2]

## 2. Budget-shape fit — S1 = tok+lenc+litc+5*distc vs B0/B1/Bmax

Footer via 02 S2.5 layout (flags/tok/lenc/litc/distc u16le @fo). C8-C12 309/309 pass (§0). [MEASURED + layout from allowed 02]

### 2a. Per-block S1 (excl last partial) [MEASURED]

a4-500K: S1 16385(+1),32771(+3),62449(+1),62449(+1),62448(0),62452(+4),62452(+4) vs B 16384,32768,62448. Mean resid +2.0 maxabs4.
a128-500K: S1 16391(+7),32774(+6),62454(+6)×7,62454(+6, tok3 variant ds62436) vs same B. Mean +6.11 max7.
a2: 16390(+6),32769(+1),62450(+2),62453(+5),62453(+5),62453(+5). Mean +4.0 max6.
a8: 16389(+5),32770(+2),62450(+2),62451(+3),62450(+2),62448(0),62449(+1),62451(+3),62451(+3),62452(+4). Mean +2.5 max5.
a16: +3,+2,-1,+4,0,+3,+1,+3,-4,-4,+4,+2,+2,+5. Mean +1.43 max5.
a32: -10,+2,+6,-9,+6,+1,+5,-2,-4,-4,-29. Mean -3.45 max29 (1 outlier blk10).
a64: -20,+6,+2,+2,+6,+2,-25,-4,+6. Mean -2.78 max25 (2 outliers).
a80/96/150/200: +7,+6,+6… same as a128. [MEASURED, B=16384/32768/62448 candidate]

Last partial always large negative (-3K..-48K), as expected (covers remainder, budget not spent). [MEASURED]

### 2b. Weight test — distance cost 5, not 1/4/6 [MEASURED]

MAE non-last blocks:
a4: w1 33589, w4 8396, w5 2.0, w6 8400.
a2: w1 31126, w4 7779, w5 4.0, w6 7787.
a8: w1 36137, w4 9032, w5 2.5, w6 9037.
a16: w1 32694, w4 8172, w5 2.7, w6 8175.
a32: w1 12169, w4 3045, w5 7.1, w6 3038.
a64: w1 1285, w4 323, w5 8.1, w6 318.
Incompressible (distc0): all w MAE ~6 (weight irrelevant). [MEASURED]
Verdict: 5× weight CONFIRMED. 4/6 off by ~8000 (one distance-count). 1× off by ~30000. [INFERRED chain: MAEs]

### 2c. Brute-force best-fit for S1 (7 files, n0=7 n1=7 n2=52) [MEASURED]

B0 values sorted [16364,16374,16385,16387,16389,16390,16391]. Best 16387 MAE6.71 max23. Cand 16384 MAE7.43 max20; 16385 MAE7.00 max21; 16391 MAE8.14 max27.
B1 values [32769,32770,32770,32770,32771,32774,32774]. Best 32770 MAE1.43 max4. Cand 32768 MAE3.14 max6; 32771 MAE1.57 max3.
Bmax values min62419 max62454 median62450.5. Best 62450 MAE3.67 max31. Cand 62448 MAE4.48 max29; 62449 MAE3.98 max30; 62454 MAE4.83 max35; 62464 MAE14.83 max45.
Verdict: best-fit S1 = 16387/32770/62450. Clean hex 16384/32768/62448 = -3/-2/-2 below best, within terminator overhead. [INFERRED chain: brute force]

True budgets INFERRED: 16384 (0x4000), 32768 (0x8000), 62448 (0xF3F0). S1 = budget + terminator 0..7 (match-heavy +0..+5, incompressible +6..+7 = 1 tok +5 lenc). Doubling: B1=2×B0 exact; uncapped B2=65536, capped to 62448 (×1.906). Rule: start 16384, double each block, cap 62448. [INFERRED chain: 2a+2c+terminator §1d]
Scratch margin: max S1 62454/16=3903.375 <3904 (0xF40). Margin to 62464 =10. Bmax 62448 margin 16. Consistent with encoder-side scratch mirror, not proven as rejection threshold (never triggered). [INFERRED chain: max S1]
Token/length caps 0x4000: max tok11373 (a2), max lenc~2725 (a32). Never hit. Untested as active constraint. [MEASURED]

Part A S5.4a (0x4000 double cap 0xF3F0) + S5.4b (+1 +5×dist) + S5.4d (/16>0xF40): our fits land +0..+7 above those constants with MAE 2..7; weight 5 confirmed by 8000+ gaps; /16 threshold consistent but untriggered. NOT forced — brute-force best differs by +2..+3 (terminator). [INFERRED chain: 2a-2c]

## 3. Prefix-causality — leading blocks byte-identical at identical offsets?

### 3a. Same seed, different total (prefix bytes identical by construction) [MEASURED]

a4 100K vs 200K/500K/1M: common prefix 17183 bytes (=5368+11814+1 tag). blk0,blk1 meta+bytes identical True; blk2 differs (44112 partial vs 76735 full).
a8 100K vs 200K/500K: common 37130. blk0,blk1,blk2 True; blk3 differs (20062 partial vs 51202 full).
a128 100K vs 200K/500K: common 43132. blk0,blk1 True; blk2 differs (50847 partial vs 62448 full).
Verdict: full leading blocks YES byte-identical at identical offsets. Last partial differs (remainder effect, not causality violation). [INFERRED chain: common bytes + byte_same]

### 3b. Same prefix, different suffix, same total 150K (100K pref + 50K zeros vs 50K random) [MEASURED]

Common 17183. blk0,blk1 True; blk2 94112/13152 (zeros suffix, highly compressible) vs 76751/22846 (random suffix). [MEASURED]
Verdict: YES, suffix does not affect leading full blocks. [INFERRED]

### 3c. Same-prefix-different-total hash-table-size check (0xE05) [MEASURED]

Totals 4K,8K,16K,32K,64K,128K,256K,512K same seed:
a4 blk0: 4K single 4096, 8K single 8192, 16K single 16384, 32K+ 16721 identical (32K,64K,128K,256K,512K all 16721/5368).
a8 blk0: 4K/8K single, 16K+ 9446 identical.
a16 blk0: 4K/8K single, 16K+ 9876 identical.
Full blk0 stable once total > budget. No total-size effect on full leading blocks across 32K→512K (+ 100K→5M in §1a). [MEASURED]
4K hash_bits 17 vs 8K+ 18 (if Part A S5.7d formula held) not isolatable: 4K input <B0, single block, no full-blk0 comparator. Level9 (clamp 21) not tested — out of scope. [INFERRED + UNRESOLVED]
Verdict S2.9b at 0xE05: HOLDS for full blocks. No hash-size violation observed. [INFERRED chain: 3a-3c]

## 4. No-fixed-block — enc_len vs in_len smooth across 64K/128K/256K/1M?

Step 1000 (2000 at 1M-a4), seed12345. d_enc per 1000 in. [MEASURED]

a8-64K (60536..70536): d 450,452,451,450,459,453,463,450,464,457. Median452.5 stdev5.2 max464. No outlier at 65536. Global slope 0.4549.
a8-128K: d 441,462,449,446,443,514,457,448,443,444. Median447 stdev20.7 max514 at 132072 (+67). Content boundary cum131140 (=9446+22041+48451+51202) =128K+68, not 128K. Outlier is table cost at content boundary, not power-of-two. [MEASURED]
a8-256K: d 454,443,450,439,448,448,444,451,441,455. Median448 stdev5.1. Smooth.
a8-1M: d 449,482,482,454,441,446,458,456,452,447. Median453 stdev13.5 max482 at 1045576/1046576 (3K/2K before 1M), not at 1048576.
a4-64K: d 301,303,296,293,301,288,295,298,300,292. Median297 stdev4.5. Smooth. Slope 0.2967.
a4-1M step2000: d 601,594,595,612,487,585,588,831,620,597. Median596 stdev81.2 min487 at 1048576(1M), max831 at 1054576(+6K). Content boundary ~1054483 (=977683+~76700), not 1M. Dip/spike = mid-block vs new-block table, not fixed step. [MEASURED]
a128-64K: d 872×6,880,874,878,872,881,872. Median872 stdev3.5. Slope 0.8745. Smooth. Boundaries 16385,49153,111601,… none at 65536 (65536 mid-blk2 49153..111601). [MEASURED]

Cumulative boundaries a4-1M: 16721,55888,132623,209542,286330,363252,440220,516942,593568,670375,747255,824046,900781,977683. None equals 65536/131072/262144/1048576. [MEASURED]
Verdict S2.9a: NO fixed size. Smooth linear + small content-boundary table bumps (≤~235 on 2000 in, ≤~67 on 1000 in), never at powers-of-two. [INFERRED chain: slopes + boundaries]

## 5. Verdicts on Part A S5.4/S2.9 (were UNPROVEN, now tested)

S2.9a no-fixed-block smooth: CONFIRMED at 0xE05. Slopes 0.297/0.455/0.875 (a4/a8/a128), stdev 3..21, outliers only at content boundaries. [INFERRED §4]
S2.9b prefix-causal byte-identical: CONFIRMED for full blocks at 0xE05. 17183/37130/43132 common bytes + byte_same True. Partial-last differs by remainder, not violation. Hash-size caveat: no effect 32K→5M at 0xE05; L9 untested. [INFERRED §3]
S2.9c ~53K steady after 9.5K/22K: REFINED. True for a8-like data (9446/22041/48451→54300, seed ranges include 9503/22028/48503). NOT universal: a4 ~76840 (16721/39167/76735), a2 ~89000, a16 ~38500, a32 ~50000, a128 16385/32768/62448. Warm-up YES (×2,×2,×1), steady YES but alphabet/window-dependent (+1500 drift a8 500K→5M). [INFERRED §1]
S5.4a budget 0x4000 double cap 0xF3F0: CONFIRMED as true budgets (S1 best 16387/32770/62450 = +3/+2/+2 terminator above). B1=2×B0 exact; Bmax capped (65536→62448). [INFERRED §2]
S5.4b spend lit+lenc+1 +5×newdist: CONFIRMED as S1=tok+lenc+litc+5×distc. w5 MAE 2..8 vs w4/w6 MAE 300..9000, w1 MAE 1200..36000. Residuals +0..+7 (terminator). Outliers -10..-29 (3 blocks). [INFERRED §2]
S5.4c stop at litpos+rembudget, caps 0x4000: caps UNTESTED (max tok11373, lenc2725, never hit). Stop rule consistent (S1≈budget) but exact recompute condition not isolated black-box. [UNRESOLVED]
S5.4d reject (…)/16>0xF40: CONSISTENT (max 3903.375<3904, margin 10) but rejection never triggered. Threshold value 0xF40 not proven as active gate. [UNRESOLVED]
S5.4e explains 9503/22028/48503→53K: CONFIRMED for a8 (see S2.9c refinement). Mechanism = doubling budgets in estimated-encoded bytes; raw per budget = k×B (k≈0.58/1.02/2.79 for a8/a4-b0? Actually ds0/B0: a8 0.577, a4 1.020, a2 1.429, a128 1.000+1). [INFERRED §1+§2]

## 6. Unresolved / needs follow-up

- Terminator cost model: why +0..+4 match-heavy vs +6..+7 incompressible? Need token-level parse (terminator lit_run length_bytes) per block.
- Outliers S1-B: a32-blk10 -29, a64-blk0 -20, a64-blk6 -25. Lookahead? Match at boundary? Need seed sweep around those blocks.
- Steady drift a8 +1500 (52800→54393), a16 similar, a4 flat. Window-size hypothesis needs duplicate-distance sweep (out of budget scope).
- Hash_bits at 0xE09 (clamp 21): predict 32K vs 1M leading-block diff. Not run (0xE05 only per brief).
- 0x4000 tok/lenc caps + 0xF40 reject: need crafted inputs hitting caps (many small tokens? huge lenc?) + forged-footer decode test (allowed? black-box).
- Exact per-block raw-fallback gate: a249 blk0 el16393>raw16390 kept comp (fo16383<ds16385 passes). Implies gate = fo<ds (C6), not el<raw. Need 246..253 fine sweep + foot for each.
- Second-level fallback gate: a252 mixed enc199888 vs a254 single raw 200006. Exact total-compressed vs total-raw comparison unpinned.
- First-block +1 (16385 vs 16384): first-byte rule (S4.1) interaction? Need 1-block vs multi-block first-byte accounting.
- a64-78 instability (bo 9..339, ds ±469): Huffman/RAW mode-selection interaction with budget? Needs flags+mode breakdown (foot flags 0x0412 vs 0x000a vs 0x0092).
- Text-mode alphabets + real corpora: only bytes 0..A-1 tested. Text mapping + enwiki/webtext would confirm k range.
- 100K→5M full sequences only for a4/a8; others 500K only (plus prefix 100K..1M for a8/a128). Leading-block stability suggests holds, but not run for a2/a16/a32/a64.

## 7. Repro

```
cd /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/budget
xcrun clang -O2 -o walk walk.c -lcompression
xcrun clang -O2 -o foot foot.c -lcompression
xcrun clang -O2 -o scratch scratch.c -lcompression; ./scratch
python3 gen.py --seed 12345 --alpha 8 --size 500000 --out x.bin; ./walk x.bin; ./foot x.bin
python3 sweep.py --seed 12345 --alphas 4 --sizes 100000,200000,500000,1000000,2000000,5000000 --out sweep_a4.csv
python3 budget_fit.py; python3 fit_search.py; python3 prefix.py; python3 nofixed.py
```

Files in this dir: walk.c/foot.c/scratch.c/gen.py/sweep.py/budget_fit.py/fit_search.py/prefix.py/nofixed.py + *.bin/*.csv/*.log/BUDGET.md. Scratch ONLY here. No LZMESH/tmp writes. No forbidden reads. No WEB. [MEASURED]
