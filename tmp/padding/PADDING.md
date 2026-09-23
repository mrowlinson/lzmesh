# PADDING — S5.6 bit-writer + padding probing (clean-room, black-box only)

Scope: Part A S5.6 UNPROVEN hypotheses. 68 bitstreams, 516 lanes, varied inputs.
Tags: MEASURED / INFERRED+chain. No SYMBOL (no binary read). No APPLE-DOC (no new doc claims).
Scratch only: this dir. Live host codec via own C harness + scripts (source here).

## 0. Own framing + lane-index walk — re-derived, never assumed

68/68 non-empty bitstreams parsed. 42/42 files walk exact. [MEASURED]

- Files 42. Blocks 85 = 78 COMP (68 non-empty bs + 10 empty) + 7 RAW. END 42/42 final byte, 0 trailing.
- Walk: tag 00 -> 5+u32le; 01 -> u16le@7+10; FF ends. Sum decoded_size == raw_len 42/42.
- COMP constraints C1-C7 hold 78/78. Footer C8-C12 hold 78/78. No violations.
- Selectors E00/E01/E05/E09 all encode (6/6 subset). All decode under E05 (6/6 cross). [MEASURED]
- Scratch: dec E05/E00/E01/E09 = 65536. Enc E05 = 1388428. [MEASURED]
- Empty bs 10 blocks (runs/per2-8/zero/alt, H=0, no HUFFMAN, no suffix? Actually dc=1 but suffix? No — empty bs means dc suffix? Wait empty bs blocks have dc=0 or1? 8/10 have dc=1 (per2-8/alt) but rs=0 (no lanes). How suffix with no lanes? suffix_bits=0 (small distances 2-8, sb=0, 0 bits, no lanes needed). Consistent: sb=0 -> 0 bits -> empty bs allowed. dc=1 but 0 bits. Good. [INFERRED: sb=0 needs 0 lanes; chain: per2 dist=2 -> v=9 -> sb=0 -> 0 bits -> rs=0]

Lane index re-derivation (hypotheses tested, not assumed): [MEASURED]

- Top5 (fb>>3) + idx=max(4,(7*ib+12)//8) + LSB-first 7 fields + L7=remainder: plausible 68/68 (sum<=pay, L7>=0, ib 1..23).
- Low5 (fb&0x1F): plausible 4/68. Full byte: 0/68. Top5 wins.
- MSB-first index fields (same ib/order): plausible 66/68 (sums only) BUT ib-formula match 18/66, lanes unbalanced (e.g. vec14 blk0 LSB [567,540,538,526,530,544,531,534] balanced vs MSB [221,810,552,387,74,35,520,1711] wild, L7=1711). LSB wins via ib-formula 68/68 + balance + low3 data + spare zeros. [INFERRED: LSB-first; chain: top5-plaus 68/68 + ib-match 68/68 + spare-zero 68/68 + low3-data 6/6 + MSB-ib-fail 48/66 + MSB-unbalanced]
- ib observed: 1:3, 2:1, 7:4, 8:1, 9:2, 10:17, 11:23, 12:15, 13:2. Range 1..13. Missing 0,3-6,14-23. Upper bound 23 (S3.3.a OF-04) UNRESOLVED (no sample >13; likely unreachable via block budget; needs synthetic + Apple decoder).
- Spare bits [7*ib, idx*8-5): zero 68/68. [MEASURED]
- Low3 of final index byte: ib=1,2,8-12 (spare) zero 62/62. ib=7 (1 data +2 spare) =1 4/4, matches L6>=64 (L6=94,78,67,67, top bit 1). ib=13 (spare 0, 3 data) =5,4 2/2, matches L6 top3: 5126->101=5, 4285->100=4. [MEASURED] Proves LSB-first + OR preserves low3 (overwrite would zero data).
- Tiny index bytes: ib1 -> 01 00 00 08 (3 blocks). ib2 -> 02 00 00 10 (1 block). Match expected LSB packing + spare zero + top5 ib. [MEASURED]

## 1. S5.6.b pad zeros — REFUTED in general, REFINED by writer

516 lanes flip-tested (final byte, 8 single-bit flips each, Apple decoder oracle). 514/516 LSB-contiguous (low FAIL data, high PASS pad). 2 noncontig = 1 false PASS each, resolved to single-1 (below). [MEASURED]

- extrabyte (k=0, all 8 PASS) = 0/516. No lane has full-byte pad. [MEASURED]
- FULL (k=8, all FAIL, no pad) = 74 (23 dc0 + 51 dc>0). [MEASURED]
- Pad lanes (k=1..7): 440 = 78 ZERO + 362 NZ. NZ 82%. S5.6.b "pad zeros" FALSE as stated. [MEASURED]
- NZ splits: single-1 (orig>>k==1, bit k=1, bits k+1..7=0) 348 + multi (padval>1) 14. [MEASURED]
- By suffix (dc): dc=0 (no suffix, symbols only): 112 lanes = 76 ZERO + 23 FULL + 13 NZ (2 single1 + 11 multi). Zero 85% of pad lanes. dc>0: 404 lanes = 349 single-1 (suffix) + 51 FULL + 2 ZERO (symbols lanes, no suffix to lane) + 2 multi (symbols lanes, stale?). Single-1 100% of suffix pad lanes. [MEASURED + INFERRED: lane holds suffix iff suffix assigned (i%8); chain below]

Suffix writer: single-1 + zeros (terminator 1 at bit_count, then zeros). 349/349 suffix pad lanes. [MEASURED + INFERRED]

- Tiny suffix-only (H=0, 1 distance, known bit_counts, no Huffman): 4/4 single-1, k matches suffix_bits. [MEASURED]
  - per16: dist sym 0F (sb1,low7). Suffix 1 bit. Lane0 len1, orig02, k=1 (bit0=0 data, pad 0000001). Distance=(8<<1)+7+8*0-7=16. Bytes: lane 02; index 01 00 00 08.
  - per64: sym 1F (sb3). Lane0 len1, orig08, k=3 (data 000, pad 00001). Distance=64.
  - match5k: sym 4F (sb9). Lane0 len2, bytes 71 02. First byte 71 (8 data), final 02 k=1 (bit0=0). Total 9 bits. Suffix=0x71|(0<<8)=113. Distance=4096+8*113=5000.
  - incr: sym 2F (sb5). Lane0 len1, orig20, k=5 (data 00000, pad 001). Distance=256.
  - All low3=7 (distances 16,64,5000,256 all %8==0, v=d+7 low3=7). Validates S3.11 formula as consistency (not a padding verdict).
- Large suffix (HUFFMAN+suffix, dc>0, final = suffix tail): 345/345 single-1 (plus 2 noncontig resolved +1 multi resolved with 2 false PASS, total 349). E.g. vec14 blk0 lane0 03 k=1 (data 1, pad 0000001); lane1 58 k=6 (data 011000, pad 01); lane3 04 k=2; lane5 38 k=5. All padval==1. [MEASURED]
- Multi-flip (all pad together -> OK, all data together -> FAIL): 19/19 (8 single-1 suffix incl 4 tiny, 5 multi dc0, 2 zero dc0, 2 zero dc>0, 2 single1 dc0). Confirms k (pad truly unused, data truly used). [MEASURED]
- FULL suffix lanes (bit_count%8==0, 51 lanes dc>0 FULL): no pad, no terminator byte (extrabyte=0). Writer omits terminator when FULL (no room). Rule: suffix pad = (k==8 ? none : 1 + zeros). [INFERRED; chain: 349 single-1 pad + 51 FULL no extra + 0 extrabyte]
- 1 anomaly resolved: vec26 blk5810 lane3 orig8E k=5 singly (pad 100). Multi bits5-7 FAIL. Per-bit: bits0-4 FAIL, bits5,6,7 singly OK; [5,6] FAIL, [6,7] OK, [5,7] OK. True k=7 (bits5,6 false PASS singly, 2 false), pad bit7=1 single-1. Text repeats explain 1-bit false PASS (small distance change same bytes), 2-bit FAIL. [INFERRED; chain: combo pattern FAIL iff both 5+6 flipped]
- 2 noncontig resolved: vec26 blk39821 lane7 orig1A (bit2 false PASS, true k=4, pad>>4=1 single-1). vec34 blk15964 lane0 orig33 (bit3 false PASS, true k=5, pad>>5=1). [MEASURED single flips + INFERRED true k]

Symbol writer: zeros (mostly). 76/78 zero when no suffix to lane. [MEASURED + INFERRED]

- dc=0 (no suffix anywhere): 76 ZERO + 23 FULL + 13 NZ. Zero 85% of pad lanes. E.g. vec36 blk0 (H=1, litc=16385): 7 ZERO (orig 03,01,03,0A,08,06,0B,0B k=2/4) + 1 FULL? Actually 8 lanes: lane0 03 k=2 ZERO, lanes1-7 k=4 ZERO (01,03,0A,08,06,0B,0B). All zero. vec39 blk0: 8 ZERO. [MEASURED]
- Uniform Huffman exact (vec20 blk0, rndA128, 128 syms len7, litc=16385, used=128): lane0 1803 FULL (14424 bits =65 header+16 codelen+2049*7), others 1794 FULL (14352=16+2048*7). No pad, exact ceil. [MEASURED + INFERRED; chain: 65+16+7*N math matches lens]
- 13 NZ dc0 (non-zero symbol pad, truly unused via multi-flip 5/5 tested): UNRESOLVED (see §4). 7x C0/C1 k=1 pad 96 (top 2 ones, same value 7x, not random); 4x k=2 varied (pad 4,18,4,32); 2x k=7 single-1 (pad 1, 50/50 garbage plausible for 1-bit pad). Same-offset stale falsified (1 testable within-prev mismatch 60 vs 2E; 3 beyond-prev len). Speculative rollback explains vec37 blk0 (lc=16>10, 6 lanes) but not others (lc=5, no speculative). First-block malloc garbage plausible for 9 first-block lanes, but C0 repeated 7x suggests systematic, cause unknown.
- 2 ZERO dc>0 (vec35 blk13765 lane4 orig00 k=3, lane6 orig04 k=4, dc=2): symbols lanes (suffix only to lanes0,1 since 2 suffixes i=0,1), no suffix to lanes4,6, zero expected. Not anomalies. [INFERRED; chain: dc=2 -> suffix to lanes0,1 only (batches of 16, i%8) -> lanes2-7 symbols-only -> zero]
- 2 multi dc>0 symbols lanes (vec35 blk13765 lane2 orig1D k=3 pad 3, lane7 origC1 k=1 pad 96): symbols lanes, non-zero stale? UNRESOLVED (like dc0 NZ).

Verdict S5.6.b: ceil SUPPORTED (below). Pad zeros REFUTED as universal. Refined: symbols -> zeros (85%, 13 exceptions unresolved); suffix -> 1 + zeros (100%, 349/349) or none when FULL. Byte-identity MUST reproduce single-1 for suffix, zeros for symbols. [MEASURED + INFERRED]

## 2. Lane byte lengths = ceil(bit_count/8) — SUPPORTED

- extrabyte=0/516 (no all-unused final byte). [MEASURED]
- Tiny known bit_counts: 1->1, 3->1, 9->2, 5->1. 4/4 ceil. [MEASURED]
- Uniform exact: 14424->1803, 14352->1794. FULL, exact. [MEASURED]
- First bytes (non-final, must be FULL): 10/10 all-FAIL (FFFFFFFF). E.g. vec14 blk0 lanes0-7 first bytes 09,4D,5A,5C,2E,C8,0A,14 all FFFFFFFF. Contiguous packing, non-final fully used. [MEASURED]
- [INFERRED: len=ceil(bits/8); chain: 0 extrabyte + 4/4 tiny exact + 2/2 uniform exact + 10/10 first FULL + 514/516 final contiguous (low FAIL/high PASS, LSB-first)]

## 3. index_bits = floor(log2(max_lane_bytes))+1 — SUPPORTED (observed range)

68/68 match. [MEASURED]

- max 1->1 (3x, tiny pay1). max 2->2 (1x, match5k pay2). max 75-103->7 (4x). max 217->8 (1x). max 379->9 (2x). max 567-970->10 (17x). max 1118-2039->11 (23x). max 2151-3595->12 (15x). max 4287,5158->13 (2x).
- E.g. max5158 (vec32 blk32666 L0=5158): floor(log2 5158)=12, +1=13. Observed ib=13 (fb=6D>>3=13, low3=5 data). max1 (per16 L0=1): floor0+1=1. Observed 1 (fb=08>>3=1).
- Missing ib 0,3-6,14-23. Upper bound 23 UNRESOLVED (see §0).

## 4. index_bits OR-ed into top5 of final byte (others unaffected) — SUPPORTED

- Top5==ib 68/68. [MEASURED]
- Spare [7*ib, idx*8-5) zero 68/68. [MEASURED]
- Low3 preserved (OR, not overwrite): ib7 low3=1 4/4 (=L6 top bit, L6=94,78,67,67 all >=64). ib13 low3=4,5 2/2 (=L6 top3: 5126=1_01_0000000110 top101=5; 4285=1_00_1011101101 top100=4). ib1,2,8-12 low3=0 62/62 (=spare). [MEASURED]
- Data [0,7*ib) unaffected: lane lengths plausible 68/68, ib-formula 68/68, tiny index bytes exact (01 00 00 08 / 02 00 00 10). [MEASURED]
- [INFERRED: final_byte = orig_low3_data/spare | (ib<<3), orig_top5 were zero spare; chain: spare-zero 68/68 + low3-data 6/6 match L6 bits + top5==ib 68/68]

## 5. Symbol i -> lane i mod 8 — SUPPORTED (distribution + singles to lane0; order 1-7 unresolved)

- Single suffix (1 distance, i=0 -> lane0): 4/4 tiny (L0=1-2, L1-7=0). [MEASURED]
- 2 suffixes (dc=2, i=0,1 -> lanes0,1): vec35 blk13765 lanes0,1 single-1 (suffix), lanes2-7 symbols (2 ZERO, 2 FULL, 2 NZ stale). Consistent (suffix to 0,1 only). [MEASURED + INFERRED]
- N%8 distribution (H=1, uniform, litc=16385, N%8=1): lane0 +1 symbol (2049 vs 2048). Bits 14424 vs 14352, diff 72 =65 header +7 lit. Len 1803 vs 1794, diff 9. [MEASURED + INFERRED; chain: 65+7 math]
- N%8=0 (litc=32768): lane0 larger by header only (65 bits). E.g. vec20 blk14397 L0=3595 (28753 bits) vs 3586 (28688), diff 65 bits header. [MEASURED]
- Balance (large, round-robin ~N/8 each): lanes1-7 max-min <=20 (e.g. vec14 blk0 526-544 diff18; vec20 blk0 all 1794 diff0 uniform). Lane0 larger by header (see §6). MSB alternative unbalanced (L7 up to 1711 vs ~500). [MEASURED]
- Single-symbol HUFFMAN (count=1 -> lane0 only?): UNRESOLVED. Never occurs in Apple output (S5.5 count<=10 -> RAW, no HUFFMAN with N<=10 observed; min HUFFMAN N=847? Actually min litc HUFFMAN=847? vec20 blk43131 litc=847, vec36 blk30826 litc=847. Min 847. No N=1). Needs synthetic blocks + Apple decoder (future).
- Lanes1-7 relative order (permutation?): UNRESOLVED. Balanced (equal N/8 when N%8==0, or +1 for lanes<N%8), permutation undetectable via lengths alone when equal. Lane0 first proven (header + N%8=1 larger + singles to lane0). 1-7 order needs flip mapping of distinct-length symbols (crafted 2-symbol alphabet with very different code lengths, small N, track which lane grows) or synthetic lane-swap (swap payload bytes, keep index, expect FAIL if order matters — quick test, not run).

## 6. Header to lane0 only — SUPPORTED

Lane0 extra = L0 - avg(L1-7). [MEASURED]

- H=4 (4 headers, 4*65=260 bits=33B): n=22, avg34.2, min24.3, max49, median34.3. E.g. vec14 blk0 L0=567 vs avg534.7 extra32.3.
- H=3 (195 bits=25B): n=24, avg26.3, min15.3, max54, median26. E.g. vec15 blk0 L0=681 vs avg657.1 extra23.9.
- H=1 (65 bits=9B): n=15, avg7.1, min-8.4, max13.4, median8. E.g. vec20 blk0 L0=1803 vs 1794 extra9. Outlier vec39 blk8894 L0=2202 vs avg2210.4 extra-8.4 (see variance).
- H=2 (130 bits=17B): n=3, avg6.7, min-1, max17.7, median3.3. E.g. vec19 blk36294 L0=217 vs avg199.3 extra17.7 (matches 17). Outliers vec40 blk4810 extra-1, blk14027 extra3.3.
- H=0 tiny (no HUFFMAN, no header, suffix only to lane0): n=4, L0=1-2, others 0, extra1-2 (suffix, not header). [MEASURED]
- Outliers (-8.4, -1, 3.3) explained by code-length variance (large N non-uniform, lanes1-7 spread 13-20 bytes, header 9-17 bytes, sign flip possible). E.g. vec39 blk8894 others [2216,2213,2205,2203,2215,2210,2211] max-min13, header9, extra-8.4 within variance. H=3,4 headers 25-33B dominate variance (always positive). [INFERRED; chain: spread 13-20 vs header 9/17/25/33]
- [INFERRED: header 65 bits (33+32) to lane0 per HUFFMAN substream; chain: extra ~= H*65/8 (34/26/8 vs 33/25/9) + tiny H=0 no extra (suffix only) + N%8=1 math (65+7=72)]

Packed code lengths round-robin starting lane0: UNRESOLVED (start untestable). Used=8*popcount, always %8==0, equal per lane (used/8) regardless of start. E.g. used=128 -> 16/lane. Start needs flip mapping (early lane corruption -> which groups corrupt) with crafted 1-group input (8 lengths, 1/lane, flip lane0 early vs lane1 early, map to symbols 0x40 vs 0x41 via output). Future.

## 7. Unresolved list

1. Symbol pad 13 NZ dc0 (C0/C1 x7 pad96, k2 varied x4, k7 single-1 x2). Truly unused (multi-flip 5/5). Same-offset stale falsified (60 vs 2E; 3 beyond-prev). Speculative explains vec37 blk0 (lc=16) 6 lanes, not others (lc=5). First-block garbage plausible (9 lanes) but C0 repeated 7x systematic, cause unknown. Need: controlled buffer-reuse (encode same input twice in fresh vs reused process, compare pad; encode with explicit zeroed scratch vs NULL, if API allows).
2. Symbols lanes in suffix blocks 2 NZ (vec35 blk13765 lane2 1D pad3, lane7 C1 pad96). Like (1), stale? Need same as (1).
3. Suffix FULL (51 lanes, k=8, no pad): terminator omitted when FULL (no room, extrabyte=0). Consistent (pad = k==8 ? none : 1+zeros) but writer mechanism unproven (does writer skip terminator when FULL, or terminator is first pad bit only when pad exists?). Need: synthetic suffix with bit_count%8==0 (e.g. 8 suffix bits, 1 distance sb8? sb8 needs dist? v? sb8 -> v 2048..4095 -> d 2041..4088. Craft input with single distance 3000, sb? v=3007, log2 11.x, floor11-3=8. Yes sb8. Encode, check lane len1 FULL (8 bits, no pad) vs len2 with terminator (extrabyte)? Apple never produces single-suffix FULL? Our tiny are 1,3,9,5 bits (pad, not FULL). Need crafted sb8 (or sb16 with 2 distances? 16 bits to 2 lanes? 8 each FULL?). Future.
4. index_bits upper bound 23 (S3.3.a OF-04). Observed max 13 (max5158). Need ib14+ (max>8191, pay>~60KB?) likely exceeds block budget (62KB encoded). Upper bound may be unreachable via Apple encoder. Need synthetic large lanes + Apple decoder (accept/reject ib 14..23, 24+?).
5. ib 3-6 missing (no samples). Gaps (lanes jump 2->75? Actually max2 (pay2) then max75 (pay544). No max 4-64? Small blocks jump from tiny suffix-only (1-2B) to HUFFMAN (500B+). S5.5 count<=10->RAW causes gap (no small HUFFMAN). ib3 (max4-7), ib4 (8-15), ib5 (16-31), ib6 (32-63) need HUFFMAN lanes 4-63B (counts ~50-500? Possible with small inputs? Our smallest HUFFMAN litc=847 (lanes ~70-100B, ib7). Need litc ~100-500 (lanes 20-60B, ib5-6). Craft inputs 1-5KB with small alphabet? Future (more vectors).
6. Single-symbol HUFFMAN (N=1 -> lane0?): never in Apple output (S5.5). Needs synthetic + Apple decoder.
7. Lanes1-7 order (permutation?): balanced, undetectable via lengths. Needs flip mapping (distinct code lengths, small N) or lane-swap (swap payload, keep index, expect FAIL).
8. Code-lengths round-robin start (lane0?): used%8==0 always, equal per lane, start untestable via lengths. Needs flip mapping (1-group input, 8 lengths 1/lane, map early corruption to symbols).
9. 2 ZERO lien? No, resolved (symbols lanes). 2 noncontig resolved (1 false PASS each, true single-1). 1 multi dc>0 resolved (vec26 lane3, 2 false PASS, true single-1 k=7). False PASS rate ~4/4128 single flips (0.1%, 2x1 +1x2). All resolved via combos. No outstanding flip anomalies except (1)(2).

## 8. Methods (own)

- gen.c: 42 vectors (empty,1B,2B,runs,per2-64,rndA2-256 50K, sizes 5K-500K,text 100K/500K,match5K,zero,alt,incr,mix 60-200K, selectors E00/E01/E09 subset). Encode via compression_encode_buffer (NULL scratch). Cross-decode E05. [MEASURED: all match, all cross 6/6]
- trydec.c: decode + compare (OK/LEN/CONTENT). Selector E05 (cross-decodes all).
- parse.py/parse2.py: own walk + index (top5/low5/full, LSB/MSB, ib-formula, spare, low3, lane0-extra).
- fliptest.py: 516 lanes x8 single flips (4128 decodes). Pattern P=PASS (unused, OK), F=FAIL (used). k = low FAIL count (contiguous). Pad = orig>>k (0=ZERO, 1=single-1, >1=multi).
- multiflip.py/confirm_anom.py: all-pad together (unused if OK), all-data together (used if FAIL), combos for anomalies.
- tiny.py: byte-region parse (RAW/REPEAT cursor), dist sym -> suffix_bits, lane bit_count vs k, index bytes.
- padanalyze.py/padedge.py/stale.py: padval dist, dc split, same-offset stale.

## 9. Files (this dir only)

gen.c, trydec.c, gen.log (42 cases, scratch sizes), parse.py, parse.log, parse2.py, parse2.log (68 bs detail, ib-hist, low3, empty 10), fliptest.py, fliptest.log (516 lanes, SUMMARY), padanalyze.py, padanalyze.log, padedge.py, padedge.log, multiflip.py, multiflip.log (19 lanes), confirm_anom.py, confirm_anom.log, tiny.py, tiny.log (4 tiny), stale.py, stale.log, PADDING.md (this).

## 10. Verdicts summary (S5.6)

- S5.6.a symbol i->lane i%8: SUPPORTED (singles to lane0 4/4 + 2-suffix to 0,1 + N%8 math + balance). Lanes1-7 order UNRESOLVED. Single-symbol HUFFMAN UNRESOLVED (never in Apple output).
- S5.6.a header lane0 only: SUPPORTED (extra H*65/8: 34/26/8 vs 33/25/9, 61/68 within variance, 3 outliers explained by spread).
- S5.6.a codelen round-robin start0: UNRESOLVED (used%8==0, start untestable via lengths).
- S5.6.b ceil: SUPPORTED (0 extrabyte + 4/4 tiny + 2/2 uniform + 10/10 first FULL).
- S5.6.b pad zeros: REFUTED universal. REFINED: symbols zeros (76/89, 13 unresolved NZ) ; suffix 1+zeros (349/349) or none when FULL. Byte-identity MUST match (single-1 for suffix, zeros for symbols).
- S5.6.c concat 0..7: SUPPORTED lane0 first (header + singles + N%8=1). 1-7 order UNRESOLVED. Index appended SUPPORTED (68/68). OR top5 SUPPORTED (top5==ib 68/68, spare zero 68/68, low3 preserved 6/6 data).
- index_bits formula: SUPPORTED 68/68 (ib1,2,7-13). ib3-6,14-23 UNRESOLVED (no samples; 23 likely unreachable).
