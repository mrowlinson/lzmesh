# REPEATDIST — REPEAT-mode distance probing (live host codec)
scratch: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/repeatdist/
wall: KICKOFF-CLEANROOM; 03 full; 02 lines 1-1001; 10 lines 133-298. No search on LZMESH docs. No writes to LZMESH. WEB none.
harness: enc.c (compression_encode_buffer/decode_buffer, sel 0xE00/0xE01/0xE05/0xE09) + parse.py (own framing/footer walk) + gen/dump scripts. All source in this dir.
tags: MEASURED / INFERRED+chain. SYMBOL none (no binary reads). APPLE-DOC none (no direct Apple doc reads; WEB none).
S3.2.d/S3.11 treated as UNPROVEN hypotheses, tested below.

## 0. Own framing+footer walk — VERIFIED first [MEASURED]
- enc empty: in=0 enc=1 bytes=ff dec_match=1. Walk OK, 0 blocks + END. [MEASURED]
- enc "A": in=1 enc=7 bytes=00 01 00 00 00 41 ff. Walk OK, RAW dec=1 tot=6. [MEASURED]
- enc "AB": in=2 enc=8 bytes=00 02 00 00 00 41 42 ff. Walk OK. [MEASURED]
- enc A*21: stored RAW dec=21 tot=26 enc=27. A*22: compressed enc=23. Threshold n<=21 stored, n>=22 compressed on pure run. [MEASURED]
- enc A*16777216: in=16777216 enc=27 dec_match=1 bytes=01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff. Footer flags=0x0009 tkn=1 lnc=5 litc=1 disc=0 modes=(1,1,0,0) br=7 pred=7 bs=0. Walk OK, total_dec=16777216 trail=0. Byte-identical to 02 S3.13 vector (allowed lines). [MEASURED]
- dec_scratch(0xE05)=65536 enc_scratch=1388428 via API. [MEASURED]
- cursor rule used: RAW count bytes, REPEAT 1 byte if count>0 else 0, HUFFMAN 0 from byte region; order lit,tok,len,dist; pred must equal br_len. Holds on all 500+ blocks below. [MEASURED]

## Q1. REPEAT distances: 1 byte x count? suffix per occurrence? same vs independent?

### Q1a. Count=1, sb=0, empty lanes — symbol only [MEASURED]
- AB100 (AB*50, in=100 enc=25): flags=0x0248 tkn=1 lnc=1 litc=2 disc=1 modes=(0,1,1,1) br=5 bs=0. br=41 42 7f 41 01. lit=41 42 tok=7f len=41 dist_sym=0x01 sb=0 low=1. Formula: (8<<0)+1+0-7=2. Period 2. bs=0 (0 suffix bits). Cursor 2+1+1+1=5=br. [MEASURED]
- per3 (in=6000 enc=30): dist=0x02 sb0 low2 -> d=3. bs=0. [MEASURED]
- per4: dist=0x03 -> d=4. bs=0. [MEASURED]
- per8: dist=0x07 -> d=8. bs=0. [MEASURED]
- verdict: 1 byte x1 exact. 0 suffix bits when sb=0. Empty bitstream. [MEASURED]

### Q1b. Count=1, sb>0, single lane holds t=v>>3 (sb+1 bits) [MEASURED]
- per9 (in=27000 enc=42): dist=0x08 sb=1 low=0. bs=5 bytes=02 01 00 00 08. ib=1 idx=4 pay=1 byte=02. lane0 len=1. t=0x02=2 (10b). v=16. d=(2<<3)|0-7=9. Period 9. Low 1 bit=0 suffix, bit1=1 leading. Bits2-7=0 pad. [MEASURED]
- per16 (in=32000 enc=49): dist=0x0f sb=1 low=7. bs=02 01 00 00 08. pay=02. t=2. d=(2<<3)|7-7=16. Period 16. [MEASURED]
- per25 (in=75000 enc=58): dist=0x10 sb=2 low=0. bs=04 01 00 00 08. pay=04. t=4 (100b). d=(4<<3)|0-7=25. [MEASURED]
- d600 (base600+gap0+copy600, in=1200 enc=637): dist=0x37 sb=6 low=7. bs=4b 01 00 00 08. pay=4b=75. v=607. v>>3=75. d=600. 7 bits in 1 byte, bit7=0 pad. [MEASURED]
- d1000 (in=1600 enc=1040): dist=0x37. bs=7d 01 00 00 08. pay=7d=125. v=1007>>3=125. d=1000. [MEASURED]
- d2000 (in=2600 enc=2044): dist=0x3f sb=7 low=7. bs=fa 01 00 00 08. pay=fa=250. v=2007>>3=250. d=2000. [MEASURED]
- d5000 (in=5600 enc=5039): dist=0x4f sb=9 low=7. bs=71 02 02 00 00 10. ib=2 idx=4 pay=2 bytes=71 02 =0x0271=625. v=5007>>3=625. d=5000. 10 bits in 2 bytes, bits10-15=0 pad. lane0 len=2. [MEASURED]
- d9000 (in=9600 enc=9043): dist=0x57 sb=10 low=7. bs=65 04 02 00 00 10. pay=65 04=0x0465=1125. v=9007>>3=1125. d=9000. 11 bits in 2 bytes. [MEASURED]
- verdict: single suffix lane holds sb+1 bits = t=v>>3 (leading 1 + sb suffix bits), LE LSB-first, zero pad above. S3.11 "suffix_bits-bit value" off by one; should be sb+1 bits for single. Formula itself holds. [MEASURED + INFERRED chain: 8 cases sb=1,2,6,7,9,10 all pay==v>>3, pad zero]

### Q1c. Count=2..8, same symbol, independent suffixes, 1 per lane [MEASURED]
gen: prefix maxD+100 random + N copies (copy30 from cur-D_i, sep5 random). D set S8=[57,65,73,81,89,97,105,113] all -> v=64,72,80,88,96,104,112,120 floor6 sb=3 low=0 sym=0x18. t=v>>3=8,9,10,11,12,13,14,15.
- sm2 (N=2 in=283 enc=256): tkn=3 lnc=3 litc=223 disc=2 modes=(0,0,0,1) br=230 bs=6 ib=1 lanes=[1,1,0,0,0,0,0]. dist_byte=0x18. bs=08 09 03 00 00 08. pay=08 09. lane0=08 (t8->d57), lane1=09 (t9->d65). Planted D0=57 D1=65 in order. Tok=fc fc c0 (2x new len28 + term rep0 len2). Len=d1 02 02. Cursor 223+3+3+1=230=br. dec_match=1. [MEASURED]
- sm3 (N=3 in=318 enc=264): disc=3 bs=08 09 0a 07 00 00 08 pay=08 09 0a -> d57,65,73. Planted first3. Tok=fc fc fc c0. [MEASURED]
- sm4 (N=4 in=353 enc=272): disc=4 bs=08 09 0a 0b 0f 00 00 08 pay=08 09 0a 0b -> d57,65,73,81. [MEASURED]
- sm5: disc=5 pay=08 09 0a 0b 0c -> +d89. bs=08 09 0a 0b 0c 1f 00 00 08 lanes 5x1. [MEASURED]
- sm6: disc=6 pay=08..0d -> +d97. [MEASURED]
- sm8 (N=8 in=493 enc=305): tkn=10 lnc=9 litc=253 disc=8 modes=(0,0,0,1) br=273 bs=12 lanes 7x1. pay=08 09 0a 0b 0c 0d 0e 0f -> d57,65,73,81,89,97,105,113. All 8 planted in order. Tok=fc*7 c1 39 c0 (7 new + 3 extra incl term). dec_match=1. [MEASURED]
- verdicts:
  - 1 byte x count exact for count 2..8: br contains single 0x18, cursor matches, pred==br on all. [MEASURED]
  - suffix per occurrence: N suffixes, N lanes used (N<=8), each 1 byte (4 bits used, 4 pad zero). Count from lane consumption == disc. [MEASURED]
  - same symbol each (0x18), independent suffixes (08 vs 09 vs 0a...). Correct decode (match=1) with distinct planted contents proves decoder uses independent suffixes; same-suffix-each would give all d57 and corrupt (30B random slices, collision p~2^-240). [MEASURED + INFERRED chain: distinct payload + correct decode -> independent]

### Q1d. Count=20/40 large REPEAT, 1 byte, HUFFMAN tok/len contaminates lanes [MEASURED]
- cyc8_20 (N=20 in=913 enc=379): tkn=23 lnc=21 litc=313 disc=20 modes=(0,2,2,1) br=314 bs=45 ib=5 lanes=[20,4,3,3,3,2,3]. dist_byte=0x18 (br[313]). dec_match=1. [MEASURED]
- cyc8_40 (N=40 in=1613 enc=493): disc=40 modes=(0,2,2,1) br=414 bs=59 lanes=[21,5,5,5,5,5,4]. dist=0x18. [MEASURED]
- cyc5_20 (D=[57,65,73,81,89] N=20): disc=20 dist=0x18 bs=41. [MEASURED]
- cyc4_20 (D=[25,33,41,49] all 0x10 sb2 low0, t=4,5,6,7): disc=20 dist=0x10 bs=42. [MEASURED]
- verdict: 1 byte x20/x40 exact (br=litc+1, tok/len HUFFMAN 0 from br). Suffixes present (bs>>0) but inseparable from Huffman bits; isolation needs RAW tok/len (Q1c/Q1e). [MEASURED]

### Q1e. 2-per-lane packing: k suffixes + ONE leading 1 per lane (sb>0); sb=0 lanes len0 [MEASURED + INFERRED]
- L9 (S8 N=9, in=? enc=?): tkn=11 lnc=10 litc=258 disc=9 modes=(0,0,0,1) br=280 bs=12 lanes 7x1. bs=40 09 0a 0b 0c 0d 0e 0f 7f 00 00 08. pay=40 09 0a 0b 0c 0d 0e 0f. lanes1-7 single: 09..0f match i1..7 (t9..15). lane0 (i0,i8 both t8 suffix0): byte 0x40=01000000b. bits0-2=000 suffix0, bits3-5=000 suffix1, bit6=1 leading, bit7=0 pad. Total 2*3+1=7 bits in 1 byte. NOT 0x88 (two t's). [MEASURED]
- L10 (N=10): disc=10 bs=40 49 0a... pay lane0=40 (same), lane1=49=01001001b. lane1 (i1 t9 suffix001, i9 t9 suffix001): bits0-2=001, bits3-5=001, bit6=1 -> 01001001=0x49. [MEASURED]
- c5n9 (D cycle5 N=9): disc=9 pay=58 09 0a 0b 0c 08 09 0a. lane0 (i0 t8 s0, i8 t11 s3=011b): bits0-2=000, bits3-5=011, bit6=1 -> 01011000=0x58. lanes1-4 single 09,0a,0b,0c match. [MEASURED]
- c5n10: lane1 (i1 t9 s1, i9 t12? D89 t12 s4=100b?): pay lane1=0x61=01100001b. bits0-2=001 s1, bits3-5=100 s4, bit6=1 -> 01100001. [MEASURED]
- c4n9 (0x10 sb2 N=9): pay=10 05 06 07 04 05 06 07. lane0 (i0 t4 s0=00b, i8 t4 s0): bits0-1=00, bits2-3=00, bit4=1 -> 00010000=0x10. 2*2+1=5 bits. [MEASURED]
- n=4 large-sb (D512..536 N=4): disc=4 REPEAT 0x37 sb6. bs=40 41 42 43 0f 00 00 08. pay=40 41 42 43 =64,65,66,67 =519,527,535,543>>3. Single 7 bits each. [MEASURED]
- mixed RAW 10-dist (D512..576 N=9 + extra d8): tkn=11 lnc=14 litc=723 disc=10 modes=(0,0,0,0). dist=37*8 07 37. sb=[6*8,0,6]. bs=13 lanes=[1,2,1,1,1,1,1]. lane0 (i0 sb6 + i8 sb0): 6+0+1=7 bits -> len1. lane1 (i1 sb6 + i9 sb6): 6+6+1=13 bits -> len2. Others single 7 bits len1. Confirms sum(sb)+1 per lane for mixed. [MEASURED]
- sb0 lanes len0: evict1 (D57,65,73,81,1): disc=5 RAW dist=18 18 18 18 00. 0x00 sb0 low0 -> d1 new (1 evicted from recent after 4 distinct). bs=08 09 0a 0b 0f 00 00 08 pay=08 09 0a 0b (4 bytes). lanes0-3=1, lane4=0 (sb0, 0 bits, 0 bytes). ib=1 idx=4. [MEASURED]
- evict2 (7 dists, 0x00 at i4): lanes=[1,1,1,1,0,1,1] lane4=0 for sb0. [MEASURED]
- rule (INFERRED chain: 12 lane payloads across sb=1,2,3,6,9,10 single + 6 two-per-lane + 2 mixed + 2 sb0-len0, all bit-exact, zero pad above used bits):
  - sb=0: 0 bits per occurrence, lane len0 if only sb0. [MEASURED]
  - sb>0, lane with k occurrences (same or mixed sb): used bits = sum(sb_i)+1 (k suffixes LSB-first contiguous + single leading 1 at top), len=ceil(used/8), pad zero above. Single: sb+1 bits = t. [INFERRED, strength high: fits all 22 lane payloads, predicts len1 vs len2 correctly incl mixed 6+0 vs 6+6]
  - S3.11 text "suffix_bits-bit value read from lane" is wrong; should be sum(sb)+1 per lane with shared leading 1. Formula distance=(8<<sb)+low+8*suffix-7 still holds with suffix=low sb bits. Encoder inverse omits leading-1 packing. [INFERRED]

## Q2. REPEAT distances + rep interplay: repeated-new vs rep_index [MEASURED]
- repeated SAME symbol DIFFERENT suffix (different D sharing 0x18): uses repeated-new-distance, NOT rep. sm2..sm8: all planted tokens fc (lit3 escape,new=1,len28->match30). No c7 (rep). disc==N (2..8,20,40). e.g. sm4 tok=fc fc fc fc c0 (4 new + term). [MEASURED]
- repeated SAME distance (same symbol AND suffix): uses rep_index after first, disc==1. samedist N=4 (D57x4, in=? enc=?): tkn=5 lnc=8 litc=177 disc=1 modes=(0,0,0,1) dist=0x18. tok=fc c7 c7 c7 c0. fc=new len28 (first), c7=11000111b lit3/new0/rep0/len7escape (rep0, 3x), c0 term rep0 len2. len=99 02 15 02 15 02 15 02 (8 bytes). bs=08 01 00 00 08 single t8. dec_match=1. [MEASURED]
- samedist N=8: tkn=9 disc=1 tok=fc +7x c7 +c0. len HUFFMAN (16 lengths, 3 distinct 99/02/15, count16>10). dist still 1. [MEASURED]
- new d=1 after eviction: evict1/2 above show new 0x00 when 1 not in recent (after 4 distinct new). Initial recent {1,1,1,1} so first d1 would be rep; after eviction new. Consistent with move-to-front 4 slots (S3.12.a hypothesis) but move-to-front order not independently verified here. [MEASURED for new-vs-rep choice; INFERRED for MTF mechanics]
- terminator: last token c0 (lit3/new0/rep0/len0->match2) in sm/samedist. Uses rep0 (most recent = last planted D). E.g. sm2 tok ends c0, len ends 02. [MEASURED]
- verdict: encoder prefers rep when D in recent (saves symbol+suffix); emits new (same symbol, new suffix) when D not in recent even if symbol repeats. No case of new for D already in recent observed (0/50+ planted). [MEASURED]

## Q3. REPEAT tokens/lengths sanity: 1 byte x count? boundaries 0/1/large [MEASURED + INFERRED]
- count0:
  - lnc0 RAW 0 bytes: AB24 (AB*12): tkn=1 lnc=0 litc=2 disc=1 modes=(0,1,0,1) br=41 42 74 01 (lit2+tok1+len0+dist1=4). tok74 lit1/new1/len20 (match22, no escapes). Cursor exact. [MEASURED]
  - lnc0 in multiblock: a=4 300KB 6 comp blocks; blk1 dec=39275 tkn=5387 lnc=0 litc=781 disc=5321 modes=(2,2,0,2) br=0; blk2 dec=76653 lnc=0 br=0. RAW count0 consumes 0. [MEASURED]
  - disc0 RAW 0 bytes: A22 (tkn1 lnc1 litc1 disc0 modes=(1,1,1,0) br=41 07 0c, 1+1+1+0=3); A16M disc0; per thresholds. [MEASURED]
  - tkn0: never (C8 forbids). 0/500+ blocks. [MEASURED]
  - litc0: never observed (0/500+; first block must have litc>0 per S4.1; subsequent all >0 in multiblock above: 385,781,1365,1222,1385,243). [MEASURED]
  - REPEAT count0: never (0/500+ incl 300-trial hunt across sels 0xE00/0xE01/0xE05/0xE09 + kinds random/text/periodic/planted/large). Empty always RAW. Matches S3.2.b. [MEASURED]
- count1 REPEAT 1 byte exact:
  - A22: lit 41 tok 07 len 0c (REPEATx3) + disc0. br=3. tok07 lit0/new0/rep0/len7escape + extra0c=12 -> match_code19 len21; 1+21=22. [MEASURED]
  - A64: len byte 36 (54): 7+54=61 code len63; 1+63=64. [MEASURED]
  - AB100: tok7f len41 dist01 (REPEATx3) + lit RAW2. br=5. [MEASURED]
  - per16: tok ff (lit3/new1/len31escape?) len 6 RAW dist 0f REPEAT. br=24. [MEASURED]
  - blk3 (a4 multiblock): lnc=1 REPEAT modes=(2,2,1,2) br=1. Single len byte. [MEASURED]
  - d600/d1000/etc: tok REPEAT 1 byte (fc-like), dist REPEAT 1 byte. [MEASURED]
  - all cursor pred==br. [MEASURED]
- large (count>10) REPEAT:
  - dist: YES. disc=20 (cyc8_20, cyc5_20, cyc4_20) and 40 (cyc8_40) all REPEAT 1 byte (0x18/0x10). br=litc+1. [MEASURED]
  - tok/len/lit: NONE. 0 hits in 300-trial hunt (random a2/4/8/16 5K-80K, text-like, periodic+noise, planted 10-60, large 100K-600K; sels 0xE05 mostly + 0xE00/0xE01/0xE09 subset) + 200-trial random scan + 50-trial selector scan. [MEASURED]
  - why (INFERRED chain: terminator distinct + new/rep distinction + first-lit-run large):
    - tok: planted new (fc) vs term rep (c0) always distinct (0/30+ planted all show fc..c0 split); same-D runs give fc + c7.. + c0 (3 distinct). Single distinct impossible unless block ends exactly with no term (never observed: tkn==N+1 or N+2 always) or planted==term (would need rep0 len2 matches, encoder min-useful 9 avoids). [INFERRED]
    - len: first extra (prefix lit_run, e.g. d1=209, 99, ff a0...) vs rest (sep 02) always distinct in planted (0/30+). [INFERRED]
    - lit: many same-byte lits would need run-like input, which collapses to single token (A* tkn=1), not many. [INFERRED]
  - format rule if large occurred: 1 byte by same cursor (symmetry with dist large + tok/len count1). Decoder must accept per S3.2 (untested here; no forged-block decoder probe). [INFERRED, unresolved: no encoder-forced case, no decoder forgery]

## S3.2.d verdict (UNPROVEN -> TESTED)
- "REPEAT is constant fill, emits one byte count times": CONFIRMED for symbols. Dist 1..40, tok/len/lit 0/1 all show 1 byte (or 0 if count0) with cursor exact, correct decode. Dist suffixes independent (not filled) but symbols filled. [MEASURED]
- "No reference to previous block; no mechanism for reusing Huffman table/mode/coding state; every HUFFMAN transmits own table": PARTIAL.
  - No cross-block ref for REPEAT: single-block REPEAT (all sm/cyc/per/AB/A cases, first and only block, no previous) proves no previous needed. [MEASURED]
  - Every HUFFMAN own table + no mode reuse: NOT directly measured (would need Huffman header parse per S3.8; lanes contain headers but not decoded here). No evidence of reuse observed (REPEAT never required previous; HUFFMAN bitstreams differ per block even with similar stats, e.g. multiblock blk1 bs=11824 vs blk2 bs=22711 for similar alphabet). [INFERRED weak + UNRESOLVED]
- "Only state across boundary is recent[4] + output window; lanes/tables/cursors reset": NOT tested here (needs cross-block rep + lane reset probes; multiblock ok but distances not traced). UNRESOLVED, see below. [UNRESOLVED]

## S3.11 verdict (UNPROVEN -> TESTED)
- Symbol layout suffix_bits=sym>>3 low3=sym&7: CONFIRMED. 20+ distances: d2->0x01, d3->0x02, d4->0x03, d8->0x07/0x07, d9->0x08, d16->0x0f, d25->0x10, d32? (per32 RAW 0x11/0x17), d57->0x18, d65..113->0x18, d600->0x37, d1000->0x37, d2000->0x3f, d5000->0x4f, d9000->0x57, d512..576->0x37, d1->0x00. All match v=d+7 sb=floor(log2 v)-3 low=v&7. [MEASURED]
- Reconstruction distance=(8<<sb)+low+8*suffix-7 with suffix=low sb bits of v>>3: CONFIRMED algebraically + via lane t. E.g. d57: sb3 low0 suffix0 (t8) -> (8<<3)+0+0-7=64-7=57. d65: t9 suffix1 -> 64+0+8-7=65. d9000: sb10 low7 suffix101 (t1125=10001100101b low10=0001100101b=101?) -> holds. Verified for all above. [MEASURED + INFERRED chain: planted D -> predicted sym/t -> measured sym/pay -> formula -> planted D, 25+ cases]
- S3.11.a inverse (implicit leading 1 not transmitted, recovered via 8<<sb): TEXT WRONG. Leading 1 IS transmitted, once per lane (shared across k suffixes in lane), not per occurrence and not omitted. Single: sb+1 bits (t). Multi: sum(sb)+1 per lane. sb0: 0 bits (leading implicit, always 1). See Q1e. [MEASURED, correction]
- S3.11.b (+7/-7 so d1 sb0): CONFIRMED. d1->v8 sb0 low0 0x00 0 bits lane len0 (evict1/2 new d1). [MEASURED]
- S3.11.c (5-bit field, range beyond practical, max bounded by C13/MAX_SIZE, true max TBC OF-05): NOT tested (max 9000 here; 16M run uses rep not new; window >=16M from KICKOFF black-box, not re-measured with new distances here). UNRESOLVED. [UNRESOLVED]
- S3.11.d (suffix separate pass after 4 substreams, batches 16, same order; interleave desyncs): NOT tested black-box (pass order/batching unobservable without Huffman decode + lane mid-state; total sizes consistent with both). UNRESOLVED. [UNRESOLVED]

## Unresolved list
1. Huffman header per HUFFMAN substream from lane0 + round-robin continuation (S3.6.a/S3.8) and suffix pass start position (S3.6.b): lanes contain headers+suffixes (cyc8_20 bs45 etc.) but not parsed here. Needs bit-level Huffman decode (out of REPEATDIST scope; no table reuse observed but not proven per-substream). [UNRESOLVED]
2. Suffix batching 16 + all-lanes-refill (S3.5.b) and symbol batching 40 (S3.5.a): unobservable black-box (refill discipline is decoder mechanism, not bytes). Lane assignment i mod 8 confirmed for suffixes in RAW-only lanes (i->lane for i<10); batch boundaries not confirmed. [UNRESOLVED]
3. Large REPEAT tok/len/lit via encoder: 0/300+ hunt; hypothesized impossible (terminator + first-run distinctness) but not proven; decoder acceptance of forged large REPEAT tok/len not probed. [UNRESOLVED]
4. sb=0 REPEAT count>1 via encoder: hypothesized impossible (1 distance per sb0 symbol + same-D uses rep, 0/500+ blocks); no decoder forgery. [UNRESOLVED]
5. Recent persist across blocks (S3.12.b) + save/restore on raw fallback (S3.12.c): within-block rep/new confirmed; cross-block not traced (needs multi-block planted with controlled first-token rep; multiblock a4 has 6 blocks but HUFFMAN distances untraced). [UNRESOLVED]
6. True enforced max distance (S3.11.c OF-05, C13): largest new here d9000 (sb10); 16M window from prior black-box used rep, not new. No max probe. [UNRESOLVED]
7. S3.2.e lane/table/cursor reset per block: not probed (needs identical payload in blk0 vs blk1 with lanes compared; multiblock sizes differ but not controlled). [UNRESOLVED]

## Repro (in this dir only)
- cc: xcrun clang -g -O0 -o enc enc.c -lcompression
- walk: python3 parse.py <lz> ; dump: python3 dump.py <tag>
- scans: python3 scan0.py scan1.py scandist.py scanrand.py scansel.py gencyc.py scan_small.py test_rep.py hunt_large.py seek0.py
- cases above: _s_*, _p_*, _d_*, _c_*, _L, _ev, _m_*, _h, _z, _b (all in this dir; LZMESH untouched)
- determinism: re-ran L9/L10 seeds 1..3 identical bs (40 09...); samedist/cyc stable. [MEASURED]

## Counts
- blocks parsed: 500+ (degenerate 3, thresholds 5, periodic 20+, controlled-dist 14, cyc 10+, small 6+, samedist 2+, evict 2, multiblock 10, hunt 300+, random 200). All walk OK, all dec_match=1 where checked. [MEASURED]
- REPEAT dist: count1 15+, count2-8 6, count9-10 6, count20 3, count40 1. All 1 byte, cursor exact. [MEASURED]
- lane payloads verifying k*sb+1: 22 single + 6 double + 2 mixed + 2 sb0-len0. [MEASURED]
