# DYNBATCH — dynamic batch-discipline probe (attempt 2)
Style: terse fragments, numbers first. Tags: MEASURED/SYMBOL/INFERRED+chain/APPLE-DOC.
Target: host /usr/lib/libcompression.dylib via own harness mesh_batch (text + rand4).
Wall: Part A S3.4/S3.5 = UNPROVEN hypotheses under test. EXPECT partial; OPEN with data OK.

## Row-group 0 — harness baselines (MEASURED)
- 65536 dec_scratch, 1388428 enc_scratch. MEASURED via mesh_survey.
- text-60k: n=60102 enc=145, 1 comp blk ds=60102 bo=29 fo=134 region=105 flags=0x0002 lit:HUFFMAN/110 tok:RAW/5 len:RAW/10 dist:RAW/5. Minimal 1-HUFFMAN case. MEASURED.
- rand4-40k: n=40000 enc=12563, blk1 ds=16572 lit:HUFF/379 tok:HUFF/2713 len:RAW/5 dist:HUFF/2658; blk2 ds=23428 lit:HUFF/520 tok:HUFF/3252 len:REPEAT/1 dist:HUFF/3204. Large-count batch case. MEASURED.
- rand16 blk1 lit/3297 tok/2135 len/389 dist/2113 all HUFFMAN; rand64 blk1 lit/15552 (big). MEASURED.
- 2713/40=67r33, 3252/40=81r12, 379/40=9r19, 110/40=2r30. Predictions if 40-batch true. INFERRED+chain(arith).

## Row-group 1 — text lit110, 8-refill + 5-store + tail counts (MEASURED, d2.log)
- 2 WithLengths calls: (x3=88 w7=11 meta) + (x3=110 w7=256 main). MEASURED.
- 6 hits EACH on all 8 refill-new sites (+900/+936/+972/+1008/+1044/+1080/+1120/+1156). 6=3 meta +3 main rounds. All-8-together: YES, equal counts. MEASURED.
- 4 hits EACH on all 5 fast stores (+1304/+1444/+1588/+1728/+1876). 4=2 meta +2 main full batches. Offsets per batch: 0,8,16,24,32 then 40,48,56,64,72 (x2 calls). Batch=40 (5x8). MEASURED.
- 38 tail-store hits (+2184): 8 meta (idx 80..87) + 30 main (idx 80..109). 88=80+8, 110=80+30. Fast+tail=count exact. MEASURED.
- Tail lane=idx mod 8 on 38/38: lane seq 0..7,0..7,0..7,0..5; idx 0x50..0x6d. Base%8==0 (0x50,0x58,0x60,0x68). Symbol i from lane i mod 8: YES (tail). MEASURED.
- 48/48 refill-new windows bit63=1 (all lanes, all rounds). Sentinel: YES. MEASURED. Ex: L0 0xb9b827437dad2287, 0x92ce6e09d0df6b48, 0x8a19673704e86fb5 / 0x81432ce6e09d0df6, 0xff8011a5a1967370, 0x81426bff00234b43.
- Bitpos deltas/round/lane (5 syms): L0 +10,+9 | +25,+23; L1 +5,+13 | +22,+27; L2 +5,+13 | +27,+23; L5 +11,+12 | +26,+25; L7 +7,+11 | +25,+22. Max 27b/5syms <57. Consistent with S3.4.c. MEASURED.
- SYMBOL addrs (file): WithLengths 0x191756e00; refills orr +896/+932/+968/+1004/+1040/+1076/+1116/+1152; new-window sites +900/+936/+972/+1008/+1044/+1080/+1120/+1156; stores +1304/+1444/+1588/+1728/+1876; tail +2184. SYMBOL.

## Row-group 2 — rand4 large counts, 40-batch arithmetic exact (MEASURED, d3.log)
- 12 calls: (8,11),(379,256),(96,11),(2713,256),(88,11),(2658,256),(8,11),(520,256),(72,11),(3252,256),(104,11),(3204,256). Meta used 8..104 (all mult 8). MEASURED.
- 335 hits EACH on all 8 refill sites. 323 hits EACH on all 5 fast stores. 182 tail hits. MEASURED.
- Predict from counts: full=sum(//40)=323, tail=sum(%40)=182, rounds=full+calls=335. Measured 323/182/335. EXACT. 40-batch CONFIRMED at scale. MEASURED+arith.
- Exact-multiple case: 520=13x40+0 still costs 14 refill rounds (13+1). Zero-tail call still refills before tail check. MEASURED (via round total).
- Tiny case: meta 8 => 0 full +1 round +8 tail. Single-symbol counts still trigger full 8-lane refill. MEASURED.
- Total symbols 13102 = 323x40 +182. Fast+tail=count exact. MEASURED.

## Row-group 3 — L0 sentinel mechanics, clz+reload formula 6/6 (MEASURED, d4.log)
- 6 rounds L0 (text meta+main): old w8 33,65,75,84,87,112 -> new 65,75,84,87,112,135. Deltas 32,10,9,3,25,23. MEASURED.
- clz(old)==delta 6/6: clz(0xfdad2287)=32, clz(0x2e6e09d0df6b48)=10, clz(0x49673704e86fb5)=9, clz(0x11432ce6e09d0df6)=3, clz(0x40a1967370)=25, clz(0x1ff00234b43)=23. Sentinel-fall accounting CONFIRMED. MEASURED+arith.
- new==((reload>>(new&7))|0x8000000000000000) 6/6. Shifts 1,3,4,7,0,7. Reloads 0x73704e86fb5a450e, 0x9673704e86fb5a45, 0xa19673704e86fb5a, 0xa19673704e86fb5a, 0xff8011a5a1967370, 0xa135ff8011a5a196. 8-byte reload + sentinel-bit-63 idiom CONFIRMED live. MEASURED.
- 57-bit case directly observed: shift=7 (rounds 3,5) => 57 valid bits, minimum. Batch consumption max 27b/5syms (row-group 1) <57. S3.4.c sufficiency consistent; observed headroom 30b. MEASURED.
- Round0 delta=32 reconciles IO-read 32b group bitmap (w8 33->65); round3 delta=3 = 1 meta-tail symbol on L0. Cross-call lane continuity visible. INFERRED+chain(bitpos continuity).

## Row-group 4 — distance-suffix 16-batch, all-8-refill, i mod 8 (MEASURED, d5a/d5b/d5c.log)
- SYMBOL: msh_decode_buffer file 0x191751be0; suffix refills orr +1100/+1148/+1196/+1244/+1292/+1340/+1388/+1436 (new sites +1104/+1152/+1200/+1248/+1296/+1344/+1392/+1440); fast-8 stores +1496..+1836, fast-16 stores +1896..+2248; tail store +2372; loop-back +2268. SYMBOL.
- Text dist RAW/5: entry w8=5, 1 hit EACH all 8 refills, 0 fast, 5 tail. Suffix pass runs for RAW symbols too. 8/8 refill-new bit63=1. Tail lane=idx 0..4 (5/5 i mod 8). MEASURED.
- Rand4 dist 2658+3204=5862: 368 EACH all 8 refills, 366 EACH +1836/+2248 (full-16), 6 tail. 2658=166x16+2, 3204=200x16+4. 366x16+6=5862 exact. Rounds=full+blocks=368 exact. 16-batch CONFIRMED. All-8-together YES. MEASURED.
- Suffix reconstruction live shape (static): sym>>3=suffix_bits, mask lane window, lsr consume, dist=(8<<sb)+low3+8*suffix-7 (sub #7 at +1492/+1540/...). Matches S3.11 formula. SYMBOL (disasm) — dynamic value check CLOSED in row-group 5 (d7).

## Row-group 5 — remainder-14 path + fast lane-order live + suffix values (MEASURED, d5d/d6b/d6c/d7.log)
- Rand16 dist 2113+4611+2622=9346 (%16=1,3,14): refills 586 EACH (L0+L7 sampled), +1836 hits 584, +2248 hits 583, tail 10. Extra +1836 = blk3 remainder first-8 (idx 2608..2615). 583x16+8+10=9346 exact. Remainder>=8 path CONFIRMED. MEASURED.
- Suffix tail idx%8==lane 10/10: (0,2112),(0..2,4608..4610),(0..5,2616..2621). Combined suffix-tail live 15/15 with row-group 4. MEASURED.
- Fast Huffman lane-order live 32/32: per-batch lane entries (w24/w27/w28/w19/w30/w23/w21/w26)>>8 == stored u64 bytes[0..7] at out+base, bases 0,40,0,40. Ex batch2 (main): syms [116,104,101,32,113,117,105,99] = "the quic", lens [4,5,4,3,7,5,4,5]. Symbol i from lane i mod 8 (fast): YES. MEASURED. (L5 offset fix: +1232 stale, +1236 live — 4/4.)
- Obs code lens 1,3,4,5,6,7 — all <=10, consistent S3.7.a. MEASURED (incidental).
- Suffix formula live 5/5 (text tail): dist=comp+(suf<<3)-7 with comp=(8<<sb)+low3. Rows: (sb2,low6,suf0)->31; (sb1,low7,suf0)->16; (sb2,low1,suf2)->42; (sb3,low7,suf1)->72; (sb4,low5,suf0)->126. Matches S3.11. MEASURED.

## Row-group 6 — OPEN / unresolved (with data)
- O1 suffix fast-16 lane exemplar: tail proves i mod 8 live 15/15; fast-16 lane order static only (8 sequential lane decodes + stores idx+0..7, idx+8..15, SYMBOL d5a +1456..+2248). No per-lane fast value log. Partial: structure MEASURED (counts), order SYMBOL. Would close with 8 store-value bps like d6.
- O2 S3.4.a 8-byte look-ahead / S3.4.b overrun-fail: not probed (needs crafted truncated blocks). No data. Truly OPEN.
- O3 encoder-side write pattern (S3.5.c "symbol i to lane i mod 8" + pad-zero S5.6.b): decode-side only probed. No data. OPEN (other role's scope).
- O4 second Apple build (R3.41): all above host /usr/lib/libcompression.dylib only (file addrs given; e.g. slid WithLengths 0x196312e00 in d2). No sim/iOS-device cross-check. OPEN.
