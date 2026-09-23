# T1TRIG — T1-entry trigger probe results
- utc: 2026-09-17T01:2xZ (pred deck 01:12Z, probes 01:14-01:2xZ; pred BEFORE probes ✓)
- q: what input/size condition fires T1 split (1blk->2blk)?
- a: TWO conditions, both required. (1) BUDGET CUT: parse spends 0x4000=16384 est-enc budget at raw pos C (content+level dependent, token/match burn). (2) TAIL: remaining n-C >= T (T=9..24, content+level dependent; else tail absorbed, still 1blk).
- cells: 172 total (160 mok=1, 12 reject enc=0 as predicted, 0 mok=0, 0 walk-fail). transcripts: run-*.log in this dir. harness: t1trig.c (dlopen /usr/lib/libcompression.dylib) + foot.c (header/footer dump).

## exact first-split n (step-1 verified, cut C fixed post-split)
| content | lvl | T1-last (1blk) | first-split (2blk) | cut C | tail@split | T rule |
| R64/A64 | L5 | 15993 | 15994 | 15984 | 10 | absorb<=9 split>=10 |
| R64 | L9 | 15993 | 15994 | 15984 | 10 | same as L5, byte-identical |
| R64 | L1 | 16385 | 16386 | 16377 | 9 | absorb<=8 split>=9 |
| R64 | L0 | 16393 | 16394 | 16385 | 9 | absorb<=8 split>=9 |
| A16 | L5 | 9865 | 9866 | 9857 | 9 | absorb<=8 split>=9 |
| A4 | L5 | 16637 | 16638 | 16629 | 9 | absorb<=8 split>=9 |
| A2 | L5 | 24513 | 24514 | 24505 | 9 | absorb<=8 split>=9 |
| A128 | L5 | 16400 | 16401 | 16377 | 24 | absorb<=23 split>=24 |
| A200 | L5 | 16402 | 16403 | 16385 | 18 | absorb<=17 split>=18 |
| U256 | L5 | NEVER (raw collapse 1blk to >=16400; split N/A) | — | — | — | compressed loses, global single-raw fallback |
| RUN/PER8 | L5 | no split to 16400 (enc 27/36; T1 beyond range) | — | — | — | spend ~7/block, budget never spent |
- task anchor "n=16393 known 1blk": TRUE for A2/A4/A128/A200/RUN/PER8/U256@L5 + R64@L0; FALSE for R64@L1/L5/L9 + A16@L5 + POS-mid. anchor content was not mid-entropy random (else 2blk). R64@L5@16393 = 2blk [15984,409] enc12515 (A09).

## group A pred=meas (R64 L5, 16385..16400): pred split@16394, meas ALL 2blk (H1 falsified)
- A01..A16 meas: all nblocks=2 tags=[0x01,0x01] raws=[15984,n-15984] walk=1 mok=1. first block byte-identical across all 16 (first8=01703e000096006d, prefix-causal post-cut ✓).
- enc: 12509,12511,12511,12511,12511,12512,12513,12514,12515,12516,12517,12517,12517,12518,12518,12518 (smooth +0/+1 per byte, NO step at 16384; H6 holds: budget is parse trigger, not output step).
- dec=n all, mok=1 all. transcript run-A.log.
- follow-up bisect found true split 15994 (run-ABI2.log): ABI2-15993 1blk enc12157; ABI2-15994 2blk [15984,10] enc12167 (second block RAW tag 0x00, tail 10 -> raw fallback per count<=10).

## group A2 bracket (R64 L5): monotone 2blk above split, second budget huge
- A2-16000 2blk [15984,16] second RAW enc12173; A2-16384/16500/17000/20000/33000 all 2blk [15984,rest] both 0x01. n=33000 still 2blk (second raw 17016, budget2 32768 not spent). run-A2.log.

## group B alphabet sweep (L5, 16393/16400): NON-MONOTONE in alphabet (H2 ordering falsified)
| cell | n | gen | pred | meas | enc | dec | mok | raws |
| B01 | 16393 | A2 | 1 | 1 ✓ | 2909 | =n | 1 | [16393] 0x01 |
| B02 | 16400 | A2 | 1 | 1 ✓ | 2913 | =n | 1 | [16400] |
| B03 | 16393 | A4 | 1 | 1 ✓ | 5284 | =n | 1 | [16393] |
| B04 | 16400 | A4 | 1 | 1 ✓ | 5286 | =n | 1 | [16400] |
| B05 | 16393 | A16 | 1 | 2 ✗ | 9578 | =n | 1 | [9857,6536] 0x01,0x01 |
| B06 | 16400 | A16 | 1 | 2 ✗ | 9582 | =n | 1 | [9857,6543] |
| B07 | 16393 | A64 | 1 | 2 ✗ | 12515 | =n | 1 | [15984,409] |
| B08 | 16400 | A64 | 2 | 2 ✓ | 12518 | =n | 1 | [15984,416] |
| B09 | 16393 | A128 | 1 | 1 ✓ | 14413 | =n | 1 | [16393] |
| B10 | 16400 | A128 | 1 | 1 ✓ | 14417 | =n | 1 | [16400] |
| B11 | 16393 | A200 | 1 | 1 ✓ | 15827 | =n | 1 | [16393] |
| B12 | 16400 | A200 | 1or2 | 1 ✓ | 15834 | =n | 1 | [16400] |
| B13 | 16393 | U256 | 1raw | 1raw ✓ | 16399=n+6 | =n | 1 | [16393] 0x00 |
| B14 | 16400 | U256 | 1raw | 1raw ✓ | 16406=n+6 | =n | 1 | [16400] 0x00 |
| B15 | 16393 | RUN | 1 | 1 ✓ | 27 | =n | 1 | [16393] |
| B16 | 16400 | RUN | 1 | 1 ✓ | 27 | =n | 1 | [16400] |
- splits only at MID alphabets (16,64) in this window. A16 cut 9857 earliest despite better ratio (0.58) than A64 (0.76): short-match token burn, not enc-size burn. transcript run-B.log.

## budget confirmation (foot.c footers; spend = lit+len+tok+5*dist per S5.4.b/d)
- A16 BLK0 (raw9857): tok2111 len425 lit3373 dist2096 -> spend 16389 ≈ 16384 (+5). ✓
- R64L5 BLK0 (raw15984): tok94 len141 lit15706 dist90 -> spend 16391 ≈ 16384 (+7). ✓
- A2 (raw16393 1blk): tok2002 len14 lit371 dist1718 -> spend 10977 < 16384 (margin 5407, split far @24514 ✓).
- A4 (raw16393 1blk): tok2682 len6 lit404 dist2618 -> spend 16182 < 16384 (margin 202, split @16638 ✓).
- mechanism: each new-distance match costs +5; short spurious matches burn budget faster than literals. mid alphabets maximize short-match count -> earliest cut. run-FOOT.log.

## group C pos sweep (R64+64B repeat, L5): pre-cut moves T1, post-cut identical (H4 half-falsified)
| cell | n | p | pred | meas cut | enc | note |
| C01 | 16393 | 100 | 1/[15984] | 2blk [16342,51] 2nd RAW ✗ | 12380 | cut +358 (match found @1000, early save compounds) |
| C02 | 16393 | 8000 | 1 | 2blk [16029,364] ✗ | 12472 | cut +45 |
| C03 | 16393 | 16000 | 1 | 2blk [15984,409] cut SAME ✓-shape | 12467 | p after cut: BLK0 byte-identical (first8 match), 2nd blk smaller |
| C04 | 16393 | 16300 | 1 | 2blk [15984,409] SAME ✓ | 12468 | same |
| C05..C08 | 16400 | 100/8000/16000/16350 | 2 | 2 ✓ | 12387/12475/12475/12486 | cuts 16342/16029/15984/15984 mirror |
- (pred nblocks wrong because baseline H1 wrong; cut-shift signal is the finding.) run-C.log.
- E01/E02 PER8 16393/16400: 1blk enc36 ✓ (pred 1 / 1or2).

## group D levels (R64, 16393/16400): L9=L5 identical; L1 beats L5; L0 latest cut; others reject
| cell | lvl | n | pred | meas | enc | raws |
| D01/D02 | L1 | 16393/16400 | 1/2 | 2/2 (cut 16377!) | 12369/12376 | [16377,16/23] 2nd RAW |
| D03..D08,D11..D16 | L2,3,4,6,7,8 | both | reject | reject ✓ enc=0 mok=N/A | 0 | — |
| D09/D10 | L5 | both | 1/2 | 2/2 | 12515/12518 | [15984,409/416] |
| D17/D18 | L9 | both | 1/2 | 2/2 byte-identical to L5 ✓✓ | 12515/12518 | same fnv eb09../af61.. |
| D19 | L0 | 16393 | 1 | 1 ✓ | 12350 | [16393] |
| D20 | L0 | 16400 | 1or2 | 2 | 12369 | [16385,15] 2nd RAW |
- H3: reject-set ✓; L5/L9 parity ✓ (EXACT bytes, not just cut); L1-vs-L5 +-few ✗ (cut delta 393, enc delta -146: L1 SMALLER enc — dumber parse wins on random by skipping short-match waste; level-ratio monotonicity is corpus-dependent).
- cut order: L5/L9 15984 < L1 16377 < L0 16385 (smarter parse = more short matches = earlier cut on random).
- enc order on R64 random: L0 12350 < L1 12369 < L5=L9 12515 (inverted vs text presumption). run-D.log.
- footers: L1 BLK0 tok3 len15 lit16373 dist0 (3 tokens, no new-dist! vs L5 94tok/90dist) — L1 single-probe finds almost nothing on random; L0 BLK0 tok1 len5 lit16385 dist0 (pure terminator).

## tail-threshold T (split iff n-C >= T): content+level dependent, 9..24
- T=9: R64@L0/L1, A2/A4/A16@L5 (6 configs, absorb<=8). second block at split always RAW (tail 9..11 -> raw fallback).
- T=10: R64@L5/L9 (absorb<=9). sole 9/10 vs 8/9 deviation, 1B (see unresolved U1).
- T=18: A200@L5 (absorb<=17). T=24: A128@L5 (absorb<=23). sparse-token blocks need longer tail.
- exact boundary pairs: (15993,15994) (16385,16386) (16393,16394) (9865,9866) (16637,16638) (24513,24514) (16400,16401) (16402,16403). run-THR/UP3/UP4.log.

## determinism + integrity
- re-runs DET-A09/B05/D17 fnv-identical to first runs (eb099494../cfcd7c2b../eb099494..). run-DET.log.
- every non-reject cell: walk=1 (sum=n, term, no trailing), dec=n, mok=1. 160/160. zero mok=0. sweep over all run-*.log.
- 12 reject cells (L2,3,4,6,7,8): enc=0, no decode attempted. H3 ✓.
- prefix-causality refinement: same-n shared-prefix post-cut divergence -> BLK0 byte-identical ✓ (C03/C04 vs A09 first8 equal). BUT same-prefix different-n -> different leading block (ABI-15992 1blk raw15992 vs A2-16000 2blk first15984): emission is total-size dependent (tail-absorb), parse prefix-causal. S2.9.b holds for parse, not for emission framing.

## unresolved
- U1: T=10 (R64@L5) vs T=9 (all other dense-token configs). 1B discrepancy; needs token-level trace (which token boundary fires stop) or binary read. candidates: terminator-spend accounting, lookahead at cut.
- U2: T formula for sparse-token (A128 T=24, A200 T=18 vs L0-shape-identical R64@L0 T=9 — same footer shape tok1/len5/dist0, same cut 16385, different T!). level enters T, not just cut. needs parser-end trace.
- U3: exact per-token spend accounting ±30 (A128 1blk spend-approx 16407 > budget yet no cut; first-byte/terminator/lenbytes-emitted-vs-count ambiguity in S5.4.b).
- U4: RUN/PER8 T1 location (spend ~7/block; T1 at scratch/u16/MAX limits, huge n; unprobed).
- U5: U256 never-split upper bound (only to 16400; global-collapse holds while compressed loses — true to MAX presumably; unprobed large n).
- U6: second-split T2 (budget2 32768; n=33000 still 2blk on R64; T2 cut unprobed).
- U7: S256-skew gen + real corpora (text) cuts unprobed (synthetic PRNG only).
- U8: hash_bits step effect on cut (S5.7.d; our splits sit inside one bucket 16384..32767; cross-step cut shift unprobed).

## files (this dir only)
- PREDICTIONS.md (pre-probe deck) | CKPT1/CKPT2/CKPT3.md | t1trig.c/t1trig foot.c/foot
- run-A/A2/ABI/ABI2/B/C/D/THR/UP/UP2/UP3/UP4/DET/FOOT.log | T1TRIG.md (this file)
- build: xcrun clang -O2 -o t1trig t1trig.c -ldl (same for foot). no commits.
