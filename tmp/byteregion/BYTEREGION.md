# BYTEREGION — byte-region cursor probing

Scope: S3.2.a / S2.3 hypotheses. Live host codec only. Own C harnesses.
Scratch: `/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/byteregion/`
Tags: MEASURED / SYMBOL / INFERRED+chain / APPLE-DOC.

## 0. Framing walk — own verification first [MEASURED]

- Walk: tag 0x00 → +5+u32le(ds); 0x01 → +u16le(fo)+10; 0xFF → end; else reject.
- 22 baselines: empty, A x1/8/16/32/64/100/1000/10000, AB x16/64/256/1024, abcd, a-p, period3/4/8 x300, randA2/4/16, text, mix, sprinkle2k, incomp5k.
- All: sum(ds)==input len. Terminator lands final byte. Zero trailing. Decode matches input.
- dec_scratch=65536. enc_scratch=1388428. [MEASURED]
- e.g. A x32 e=23: COMP ds=32 bo=12 fo=12 br=3 bit=0. AB x64 e=25 ds=64 bo=14 fo=14 br=5 bit=0. sprinkle2k e=63 ds=2000 bo=47 fo=52 br=38 bit=5.

## 1. Consumption order: literals→tokens→lengths→distances [MEASURED]

### 1.1 Sizing sums (br == payload sum) — 12 blocks

- A x32: m=[1,1,1,0] c t1 l1 lit1 d0. br=3. 1+1+1+0=3. MATCH.
- A x64: same. br=3. 1+1+1+0=3. MATCH. bytereg 41 07 36.
- A x1000: m=[1,1,0,0] c t1 l5 lit1 d0. br=7. 1+1+5+0=7. MATCH. bytereg 41 07 ff de 03 00 00.
- AB x64: m=[0,1,1,1] c t1 l1 lit2 d1. br=5. 2+1+1+1=5. MATCH. bytereg 41 42 7f 1d 01.
- AB x1024: m=[0,1,0,1] c t1 l5 lit2 d1. br=9. 2+1+5+1=9. MATCH. bytereg 41 42 7f ff dd 03 00 00 01.
- period3 x300: m=[0,1,0,1] c t1 l5 lit3 d1. br=10. 3+1+5+1=10. MATCH.
- period4 x300: m=[0,1,0,1] c t1 l6 lit4 d1. br=12. 4+1+6+1=12. MATCH.
- sprinkle2k: m=[0,0,0,1] c t3 l12 lit22 d1. br=38. 22+3+12+1=38. MATCH.
- randA4_100 (seed999): m=[2,0,0,0] c t20 l5 lit39 d17. br=42. 0+20+5+17=42. MATCH. lit HUFFMAN 0 bytes.
- randA2_100 (seed777): m=[2,0,0,0] c t17 l2 lit15 d11. br=30. 0+17+2+11=30. MATCH.
- rep1k (seed555 bin1000): m=[2,2,1,2] c t138 l1 lit37 d119. br=1. 0+0+1+0=1. MATCH. Only len REPEAT.
- repCnt2 (seed36 bin1000): m=[2,2,1,2] c t131 l2 lit28 d114. br=1. 0+0+1+0=1. MATCH. REPEAT cnt2 still 1 byte.

Verdict: RAW=count. REPEAT=1 (cnt 0/1/2 all 1 — see §3). HUFFMAN=0. [MEASURED]

### 1.2 Single-byte mutations — order signatures

A64 (bytereg 41 07 36, pred lit|tok|len):
- pos0 lit 0x41 xorFF → ret64 CONTENT f0 nd64 all be. plus1 0x42 → all 42. Lit value. [MEASURED]
- pos1 tok 0x07 xorFF → REJECT. plus1 0x08 → REJECT. 0x0F → IDENT (rep0→rep1, recent=[1,1,1,1] same distance). Tok structure. [MEASURED]
- pos2 len 0x36: 0x00/0x01/0x10/0x35 → REJECT (short match, total<ds). 0x36 IDENT. 0x37 IDENT (1 longer, clamped, same run). 0xFF → REJECT (needs 4 more bytes, only 1 avail, C16). Len length. [MEASURED]

AB64 (41 42 7f 1d 01, pred lit lit|tok|len|dist):
- pos0 0x41 xorFF → CONTENT f0 nd32 evens be. pos1 0x42 xorFF → CONTENT f1 nd32 odds bd. Lits. [MEASURED]
- pos2 tok 0x7f xorFF/plus1 → REJECT. [MEASURED]
- pos3 len 0x1d: smaller → REJECT. 0x1e → IDENT (clamped). 0xFF → REJECT (C16). [MEASURED]
- pos4 dist 0x01 (d=2): 0x00 (d=1) → CONTENT f2 nd31 (distance 1 replicates B). 0x02 (d=3) → REJECT (C13 d>written 2). 0x08/09/10/fe → REJECT. Dist. [MEASURED]

AB1024 len RAW 5 (ff dd 03 00 00):
- lenbyte0 0xff→0xfe/0x00 → REJECT (1-byte value 254/0 vs escape, too short). [MEASURED]
- lenbyte1 0xdd xor01 → REJECT (u32 0x3dd→0x3dc, total 1023<1024). =00 → REJECT. [MEASURED]
- lenbyte2 0x03 xor01 → REJECT. [MEASURED]
- lenbyte3/4 0x00 xor01 → IDENT (huge length, clamped to ds, same periodic content). [MEASURED]
- Confirms 5-byte escape ff+u32le layout inside len range. [INFERRED: escape structure from S3.10 hypothesis + mutation pattern; chain: lenbyte0 ff vs non-ff changes length by ~989 vs ~254, matches ff+u32le rule]

sprinkle2k (22+3+12+1=38, pred lit0-21|tok22-24|len25-36|dist37):
- pos0 0x58 → CONTENT f0 nd200 (first X run). pos1-20 0x61-0x74 → each CONTENT f200+k nd6 (6 sprinkle occurrences). pos21 0x58 → CONTENT f220 nd1680. All 22 lit-like (CONTENT same len). [MEASURED]
- pos22-24 tok 07 c7 3f xorFF/plus1 → all REJECT. [MEASURED]
- pos25-36 len: mixed REJECT (short) / CONTENT (shifted lengths, e.g. pos25 plus1 CONTENT f200 nd126; pos28 CONTENT f500) / IDENT (final clamp, e.g. pos33 plus1 IDENT, pos34-36 IDENT). Distinct from lit (always CONTENT) and tok (always REJECT here). [MEASURED]
- pos37 dist 0x2b xorFF → REJECT. plus1 0x2c → CONTENT f500 nd115. Dist. [MEASURED]

randA4_100 (lit HUFFMAN skip, pred tok0-19|len20-24|dist25-41):
- xorFF all 42 → REJECT. [MEASURED]
- plus1 pos0-18 tok → all REJECT. pos19 (last tok 0xc0→0xc1) → IDENT (equiv value). [MEASURED]
- plus1 pos20-24 len: CONTENT f5 nd39 / f13 nd33 / f29 nd30 / f47 nd20 / IDENT. Large ndiffs (length shifts). [MEASURED]
- plus1 pos25-41 dist: CONTENT small ndiffs (9,4,7,5,4,5,4,3,4,3,2,3,6,3) with first-diff monotonic 13,18,30,39,47,51,53,56,60,64,72,78,81,84,87,90. One REJECT (pos28). Dist order = match order. [MEASURED]
- pos0 behaves tok (REJECT), not lit (CONTENT). Lit HUFFMAN consumes 0, byte_region starts with tok. [MEASURED]

randA2_100 (pred tok0-16|len17-18|dist19-29):
- xorFF all 30 → REJECT. plus1 pos0-15 → REJECT. pos16 → IDENT. pos17 → CONTENT f9 nd49. pos18 → IDENT. pos19-29 → all CONTENT, first-diff 5,23,38,46,48,54,67,74,81,83,89 increasing. [MEASURED]
- Same boundaries. Lit HUFFMAN 0. [MEASURED]

rep1k / repCnt2 (only len REPEAT 1 byte, pred len only):
- Single byte 0x01 xorFF → REJECT. plus1 0x02 → CONTENT f7 nd427 (cnt2: both lengths change). Only len present, earlier+later HUFFMAN skipped. Middle-skip proven. [MEASURED]

### 1.3 Swap-inference

- AB64 swap lit0<->lit1 (41 42→42 41) → CONTENT f0 nd64 (BABA...). Within-lit swap swaps roles. [MEASURED]
- AB64 swap lit0<->tok, tok<->len, len<->dist → all REJECT. Cross-substream swaps break. [MEASURED]
- sprinkle swap lit1<->lit2 (61 62→62 61) → CONTENT f200 nd12 (6×2 swapped). [MEASURED]
- sprinkle swap tok0<->tok1, lit0<->tok0, len0<->dist0 → all REJECT. [MEASURED]
- Boundaries exact. Order fixed. [INFERRED: order lit→tok→len→dist from §1.1 sums + §1.2 signatures + §1.3 swaps; chain: predicted ranges from counts match mutation classes on 6 independent baselines, swaps confirm internal order + cross-boundary breaks]

## 2. Cursor limit: bitstream_offset

### 2.1 Forged SMALLER (cursor would pass) → REJECT, all cases [MEASURED]

- A64 (bo12 fo12 br3): 11,10,9 → REJECT. 12 → IDENT. [MEASURED]
- AB64 (bo14 fo14 br5): 13,12,11,10,9 → REJECT. 14 → IDENT. [MEASURED]
- sprinkle (bo47 fo52 br38 bit5): 46,45,44,43,42,41 → REJECT. 47 → IDENT. [MEASURED]
  - e.g. 46: br37 bit6. Bitstream region 6 (last 0x08, index_size 4, 6>4 valid). Still REJECT → cursor check, not bitstream validity.
- randA4 (bo51 fo80 br42 bit29): 50,49,48,47,46,45 → REJECT. 51 → IDENT. [MEASURED]
  - e.g. 50: br41 bit30 valid. REJECT → cursor.
- randA2 (bo39 fo60 br30 bit21): 38,37,36,35,34,33 → REJECT. 39 → IDENT. [MEASURED]
- rep1k (bo10 fo262 br1 bit252): 9 (br0 bit253 valid) → REJECT. 10 → IDENT. REPEAT needs 1, 0 avail → reject. [MEASURED]
- repCnt2 (bo10 fo254 br1): 9 → REJECT. Same, cnt2 still needs 1. [MEASURED]
- bo=8 (violates C4 bo>=9) → REJECT all. [MEASURED]
- bo=9 (empty bytereg) → REJECT all non-empty payload blocks. [MEASURED]

Exact lower boundary: bo_min = 9 + sum(payloads). One less rejects. [MEASURED]

### 2.2 Forged LARGER, naive (no byte moves) → REJECT except one case [MEASURED]

- A64: 13,14 (>fo, C5 bo<=fo violated) → REJECT. [MEASURED]
- AB64: 15,16 → REJECT. [MEASURED]
- sprinkle: 48 (br39 bit4),49,50,51 → REJECT. 52 (=fo, bit0) → CONTENT f500 nd100 (ACCEPT). 53,54 (>fo) → REJECT. [MEASURED]
  - 48-51: bit regions 4,3,2,1. index_size min 4. region<=index → invalid per S3.3.b hypothesis. REJECT = bitstream validity, not gap.
  - 52: bit empty (valid), gap 5 (former bitstream 26 01 00 00 08 now in bytereg). ACCEPT with CONTENT → gap tolerated, suffix bits (5 bits for dist 0x2b) read as 0? Different distance, same length.
- randA4: 52..80 (all, br43-71 bit28-0) → REJECT. 81,82 (>fo) → REJECT. [MEASURED]
  - Includes 52 (br43 bit28 valid size). REJECT = Huffman data corrupted (first byte removed shifts headers/lanes), not gap check. Proven by §2.3.
- randA2: 40..60 → all REJECT. Same cause. [MEASURED]

### 2.3 Forged LARGER, gap-insert (bitstream preserved, bo+fo bumped) → IDENT, all cases [MEASURED]

Method: insert N bytes at bo, bump bo+fo by N. Cursor ends 9+payload. Gap N. Bitstream bytes identical.
- rep1k: gap1 0x00 → IDENT. gap1 0xFF → IDENT. gap5 0x00 → IDENT. [MEASURED]
- rawlen2k: gap1 → IDENT. gap8 → IDENT. [MEASURED]
- A64 (empty bit): gap1 0x00/0xFF → IDENT. gap4 → IDENT. [MEASURED]
- AB64: gap1 → IDENT. gap2 0xAA → IDENT. [MEASURED]
- sprinkle: gap1 → IDENT. gap3 → IDENT. [MEASURED]
- randA4 (Huffman data): gap1 0x00/0xFF → IDENT. [MEASURED]
- A64 large: gap10 → ACCEPT ret64. gap50 → ACCEPT ret64. gap250 → REJECT (fo 262 >= ds 64, C6 footer_offset<decoded_size violated). [MEASURED]

Verdicts:
- Lower bound exact + enforced: cursor MUST NOT pass bo. [MEASURED]
- Upper bound NOT enforced: cursor MAY end early, gap bytes ignored, any fill value. [MEASURED]
- Naive-larger rejects = bitstream corruption / C5 / C6, not gap check. [INFERRED: chain §2.2 vs §2.3 same bo' values differ only in bitstream preservation; preserved→IDENT, corrupted→REJECT]
- Max gap bounded only by C5 (bo<=fo), C6 (fo<ds), C7 (fo+10<remaining), u16le. [MEASURED: gap250 C6 reject]

## 3. REPEAT/RAW payload sizing

### 3.1 REPEAT consumes exactly 1 byte [MEASURED]

- cnt1: A64 (lit/tok/len cnt1 each 1 byte), AB64 (tok/len/dist cnt1), rep1k (len cnt1 br1). bo-1 (0 avail) → REJECT. Base (1 avail) → IDENT. [MEASURED]
- cnt2: repCnt2 seed36 len REPEAT cnt2, br1 (not 2). bo-1 → REJECT. Base → IDENT. Mutate single byte 0x01→0x02 → CONTENT f7 nd427 (both lengths change). [MEASURED]
- cnt0: A64 dist RAW0→REPEAT0 forge. gap0 (br3, need 4) → REJECT. gap1 (br4, 0xAA payload) → IDENT. gap2 → IDENT. REPEAT0 still needs 1 byte; value unused (any fill IDENT). [MEASURED]
- Equivalence: A64 lit REPEAT1→RAW1 (cnt1, same 1 byte 0x41) → IDENT. Both consume 1, single value same output. [MEASURED]
- REPEAT1→HUFF1 (empty bit) → REJECT. HUFFMAN needs bitstream (S3.2.c holds for cnt1). [MEASURED]

### 3.2 RAW consumes exactly count [MEASURED]

- Sums §1.1: 12 blocks, br == sum(RAW counts + REPEAT 1s). Includes multi-RAW: sprinkle 22+3+12+1=38. randA4 20+5+17=42. [MEASURED]
- bo-1 (one short) → REJECT all RAW blocks (AB64, sprinkle, randA4, randA2). [MEASURED]
- Count forge needing +1 (cursor passes): AB64 lit 2→3 (need 6>5) → REJECT. sprinkle lit 22→23 (39>38) → REJECT. tok 3→4 → REJECT. len 12→13 → REJECT. [MEASURED]
- Count forge needing −1 (gap, but boundaries shift): AB64 lit 2→1 → REJECT (C15 literal shortage + replay). sprinkle lit 22→21 → REJECT (tok/len/dist shift 1, wrong bytes). tok 3→2, len 12→11 → REJECT. Rejects = replay/boundary shift, not cursor (gap alone tolerated per §2.3). [MEASURED + INFERRED chain]
- RAW0 consumes 0: A64 dist RAW cnt0 contributes 0 to sum (1+1+1+0=3). AB1024? No, has dist. A64/A32 runs all dist0. [MEASURED]
- RAW cnt1 vs REPEAT cnt1 same 1 byte (IDENT swap §3.1). [MEASURED]

### 3.3 HUFFMAN consumes 0 bytes from byte_region [MEASURED]

- randA4 lit HUFFMAN cnt39 → 0 bytes (br 42 = 20+5+17). randA2 lit15 → 0. rep1k lit37+tok138+dist119 HUFFMAN → 0 (br1 only len). [MEASURED]
- First bytereg byte behaves as first non-HUFFMAN substream (tok), not lit. §1.2. [MEASURED]
- Middle skip: rep1k only len in bytereg, lit+tok before and dist after skipped. Mutations confirm len-only. [MEASURED]
- HUFFMAN + empty bitstream → REJECT (A64 lit REPEAT1→HUFF1; dist RAW0→HUFF0). S3.2.c holds. [MEASURED]

## 4. Verdicts on Part A hypotheses

- S2.3 (compressed block layout: tag/u32 ds/u16 bo/u16 fo/bytereg/bitstream/footer, total fo+10): SUPPORTED. Walk exact on 22 baselines. bo/fo as offsets verified by forging (bo moves boundary, fo moves footer). [MEASURED; INFERRED for full field semantics: chain walk + forge]
- S3.2.a (RAW/REPEAT payloads from bytereg 9..bo by single cursor in substream order 0,1,2,3; cursor MUST NOT pass bo): SUPPORTED with correction. Order 0→1→2→3 CONFIRMED (§1). MUST NOT pass CONFIRMED (§2.1 exact lower bound). Implied exactness (cursor MUST equal bo) REFUTED: gap tolerated (§2.3 IDENT, §2.2 sprinkle bo=fo CONTENT). Correct clause: cursor <= bo, gap ignored. [MEASURED]
- S3.2.b (empty substream RAW consumes 0): SUPPORTED for RAW0 (sums). REPEAT0 consumes 1, not 0 (§3.1). Encoder never emits REPEAT0 (observed empty always RAW), but decoder requires 1 byte if mode is REPEAT even with cnt0. [MEASURED]
- S3.2.c (HUFFMAN needs non-empty bitstream): SUPPORTED for tested cases (HUFF1/HUFF0 + empty → REJECT). [MEASURED; HUFF0 + non-empty NOT TESTED — no natural baseline found, see unresolved]
- S2.4 C4 (bo>=9), C5 (bo<=fo): SUPPORTED (bo8 REJECT, bo>fo REJECT). C6 (fo<ds): SUPPORTED (gap250 fo262>=64 REJECT). [MEASURED]

## 5. Evidence lines (all values)

- walk: empty e1 ff. A1 e7 00 01..41 ff. AB e8. A8/A16 RAW. A32 e23 COMP ds32 bo12 fo12. A64 e23. A100 e23. A1000 e27 ds1000 bo16 fo16. A10000 e27. AB16 RAW. AB64 e25 ds64 bo14 fo14. AB256 e25. AB1024 e29 ds1024 bo18 fo18. abcd/a-p RAW. p3 x300 e30 ds300 bo19 fo19. p4 e32 bo21. p8 e36 bo25. [MEASURED]
- sweep: randA2_100 m[2,0,1,0] c t15 l1 lit13 d12 br28. randA2_1k m[2,2,1,2] c t130 l2 lit30 d112 br1. randA4_100 m[2,0,0,0] c t23 l4 lit31 d15 br42. text500 m[2,1,0,1] c t1 l6 lit41 d1 br8. sprinkle m[0,0,0,1] c t3 l12 lit22 d1 br38 bit5. mix all-Huffman br0. incomp RAW. [MEASURED]
- order mutations: A64 pos0 CONTENT nd64, pos1 REJECT/IDENT-equiv, pos2 REJECT-short/IDENT-clamp/REJECT-ff. AB64 pos0/1 CONTENT nd32, pos2 REJECT, pos3 same len pattern, pos4 CONTENT-d1/REJECT-d3. AB1024 lenbytes 0-2 REJECT-short, 3-4 IDENT-clamp. sprinkle 22 CONTENT lit, 3 REJECT tok, 12 mixed len, 1 dist. randA4/2 tok REJECT, len CONTENT-large, dist CONTENT-small monotonic first-diff. [MEASURED]
- swaps: AB64 lit<->lit CONTENT nd64; cross REJECT ×3. sprinkle lit<->lit CONTENT nd12; cross REJECT ×3. [MEASURED]
- cursor smaller: 7 blocks × 1-6 steps, all REJECT. Exact: base IDENT. [MEASURED]
- cursor larger naive: A64/AB64 C5 REJECT. sprinkle 48-51 REJECT (bit 4-1 invalid), 52 CONTENT (bit0 gap5), 53-54 C5 REJECT. randA4 52-80 REJECT (Huffman corrupt), 81-82 C5 REJECT. randA2 same. [MEASURED]
- gap-insert: rep1k 1/1/5 IDENT. rawlen2k 1/8 IDENT. A64 1/1/4 IDENT. AB64 1/2 IDENT. sprinkle 1/3 IDENT. randA4 1/1 IDENT. A64 large 10/50 ACCEPT, 250 C6 REJECT. [MEASURED]
- sizing: repCnt2 cnt2 br1, 0-avail REJECT, mutate CONTENT. REPEAT0 gap0 REJECT, gap1/2 IDENT. REPEAT1→RAW1 IDENT. Counts +1 REJECT (cursor). Counts −1 REJECT (replay/shift). [MEASURED]

## 6. Unresolved

- HUFFMAN with count 0 + non-empty bitstream: accept or reject? No natural baseline (empty substreams only observed with empty bitstream: runs dist0). Forging counts to 0 breaks replay (first-byte / C14), cannot isolate. Needs multi-block later-block with lit0? Not probed. [OPEN]
- REPEAT with count >=3 sizing: only cnt0/1/2 measured (cnt2 one seed). cnt>=5 not found in 500 seeds. Expected still 1 byte (no counter-evidence), but unmeasured. [OPEN]
- lit RAW/REPEAT + tok HUFFMAN order (middle skip with lit first): no natural baseline in 500 seeds (encoder never emits?). Order predicts [lit][len][dist] with tok skipped. Unmeasured, but symmetric to proven lit-skip + middle-only cases. [OPEN]
- Distance suffix bits with empty bitstream (sprinkle bo=fo CONTENT): suffix read as 0? From footer? From zeroed lanes? Value source unprobed. Only one case (5 suffix bits, dist 0x2b). Needs suffix-bit source tracing (lane task). [OPEN]
- Reserved mode values 3-7, flags[15:12]: not probed (footer task). [OPEN]
- Multi-block recent-distance / cross-block window: not probed (other tasks). [OPEN]
- Exact C6/C7 boundary values beyond gap250 spot-check: not swept. [OPEN]

## 7. Harness inventory (own source, this dir)

- walk.c → walk. sweep.c → sweep. order.c → order. target.c → target. cursor.c → cursor. gap.c → gap. swap.c → swap. sizing.c → sizing. hunt.c → hunt. largegap.c → largegap.
- All built: xcrun clang -g -O0 -o <name> <name>.c -lcompression. Run on macOS 27 host, live libcompression.
- No LZMESH repo reads beyond allow-list. No writes outside this dir.
