# TABLESPACE — 2576B Huffman window interior (clean-room, live host codec)

Method: own harness tspace_enc/tspace_dec (re-derived) + own frame.py (framing/mode) +
own detectors.py (Kraft/LUT) + dual-poison 0xA5/0x5A pre/post bins + lldb in-process
cross-read. No sibling import. All bins this dir.
Tags: MEASURED / SYMBOL / INFERRED+chain / APPLE-DOC.

## 0. Anchors

- 65536 = compression_decode_scratch_buffer_size(0xE05) MEASURED (all runs).
  1388428 = encode scratch 0xE05 MEASURED. 323468 = encode scratch 0xE00 MEASURED.
  APPLE-DOC "64 KB" matches 65536.
- 0xe05 in x5 at compression_decode_buffer entry MEASURED (lldb, 3 runs).
- compression_decode_buffer @ __TEXT+24036 SYMBOL (lldb image lookup host).
  msh_decode_buffer @ __TEXT+42016 SYMBOL (host /usr/lib/libcompression.dylib,
  exported, resolves despite stripped locals).
- lldb pre/post byte-identical to harness dumps MEASURED: 3/3 cases cmp 0 diff
  (e00_a16_5k A5, e05_runA100 5A, e05_a256skew_5k 5A; 65536B each).
- 26/26 streams walk exact MEASURED (own frame.py): sum decoded_size == orig len,
  0xFF lands final byte, zero trailing. 22/22 dec_match True, a5 vs 5a dec identical.
- S = end of padded tokens MEASURED (layout r32 parts, S4.2.e order). Window [S,S+2576).
  Tail [S+2576,65536) dual-untouched 26/26 single-block cases MEASURED.

## 1. Map (window-relative offsets, S = padded-tokens end)

```
[S+0, S+2048):     LUT area 2048B, u16le (sym<<8)|len, bit-reversed strided
[S+2048, S+2064):  slack 16B, always dual-untouched (26/26)
[S+2064, S+2320):  lengths[256] u8, Kraft==1 exact, LAST HUFFMAN substream
[S+2320, S+2576):  symbols[256] u8, permutation 0..255, LAST HUFFMAN substream
Total 2576 = 2064 + 512; 2064 = 2048 + 16.
```

- LUT footprint = 2^maxlen * 2B prefix at S, maxlen = max over ALL HUFFMAN tables
  in block (fresh last prefix + stale remainder). Observed: 4/8/16/32/64/128/256/
  512/1024/2048B for maxlen 1/2/3/4/5/6/7/8/9/10 MEASURED (21 HUFFMAN cases).
- Fixed 512B always fully touched iff >=1 HUFFMAN: 512/512 in 21/21 HUFFMAN cases,
  0/512 in 5/5 zero-HUFFMAN cases MEASURED.
- Slack 16B untouched 26/26 (incl. maxlen-10 full-LUT cases) MEASURED.
- Single-poison blind 1-5B per HUFFMAN window MEASURED (legit 0xA5/0x5A values;
  dual resolves). Zero-HUFFMAN blind 0/0.

## 2. Q1: alphabet size -> window bytes (shared, last-writer, no fixed slots x4)

Verdict: SHARED single slot, last HUFFMAN-decoded substream wins (S3.6 order
lit->tok->len->dist skipping non-HUFF). No per-substream regions, no fixed slots x4.
INFERRED chain: single Kraft hit + LUT prefix + identical-window + overwrite cases.
Strength: conclusive (21/21, 4 last-types).

- Exactly ONE Kraft-exact 256B window at S+2064 in 21/21 HUFFMAN cases (1/2/3/4 HUFF
  counts) MEASURED (sliding scan every byte over [S,S+2576)). Zero other hits.
  Fixed slots x4 predicts 2-4 hits in multi-HUFF; observed 1. Falsified.
- Window touched = 512 + max_footprint, NOT sum MEASURED:
  1-HUFF max10 2560B > 4-HUFF max9 1536B (e00_a256skew vs e05_a16_5k).
  More substreams, smaller window. Additive slots falsified.
- Same-table identical windows across different S/counts/levels MEASURED:
  e00_a64_5k (S=5088, lit5000) vs e05_a64_5k (S=5152, lit4995) diff 0/2576.
  Same uniform-64 flat table (64sym max6) despite different blocks.
- Overwrite on distribution change MEASURED:
  e00_text_5k vs e05_text_5k (same text file, lit5000 vs lit78): lengths diff 4 syms
  (j 5vs6, r 5vs4, u 4vs5, y 6vs5), symbols diff 15, LUT diff 48B. Last-writer.
- Lit-alphabet series (e00 single-HUFF, tc1 lc5 litc5000 dc0, S=5088 fixed):
  a2 2sym max1 LUT4B win516; a4 4sym max2 LUT8B win520; a16 16sym max4 LUT32B
  win544; a64 64sym max6 LUT128B win640; text 28sym max6 LUT128B win640;
  a256skew 256sym max10 LUT2048B win2560; a256zipf 253sym max10 LUT2048B win2560.
  Changed bytes: [S,S+2^maxlen*2) + [S+2064,S+2576). Remainder dual-untouched.
  MEASURED 7/7.
- Tok-last cases (lit HUFF + tok HUFF, len/dist non-HUFF): br_runsvar 3sym max2
  LUT8B win520; br_repblk0 10sym max5 LUT64B win576. Kraft@2064, LUT 0 disagree.
  MEASURED 2/2. Proves tok table occupies SAME slot.
- Len-last cases (dist non-HUFF): br_runsfix 4sym max3 LUT16B win528;
  br_textnoise0 47sym max7 LUT256B win768; br_textnoise1 32sym max8 LUT512B
  win1024. MEASURED 3/3. Proves len table SAME slot.
- Dist-last cases: e05_a2 52sym max8; e05_a4 73sym max9; e05_a16 65sym max9;
  e05_a64skew 72sym max9; e05_a256skew 72sym max8 (+stale to 2048);
  e05_a256zipf 56sym max8 (+stale); br_p8noise1 9sym max5 (+stale to 512).
  MEASURED 7/7.
- Lit-last cases: e00 series (7) + e05_text 28sym max6 + e05_a64 64sym max6.
  MEASURED 9/9.
- All 4 substreams observed as last: lit 9, tok 2, len 3, dist 7. All at S+2064,
  all LUT at S, all 0 disagree. Shared proven.

## 3. Q2: lengths vs LUT placement (own detectors)

Verdict: lengths[256] u8 at S+2064 + symbols[256] u8 at S+2320 (fixed 512B) +
LUT 2^maxlen x u16 (sym<<8)|len bit-reversed at S. 03 6.4 run test MSB-only,
does NOT fire; strided verify 0 disagree fires. INFERRED+chain below.

- Kraft==1 EXACT (Fraction) + Kraft1024==1024 at S+2064 in 21/21 HUFFMAN cases
  MEASURED. Nsym/maxlen list in §5. Maxlen 1-10 all observed (1,2,3,4,5,6,7,8,9,10).
  Maxlen 10 PRODUCED (e00_a256skew 256sym, e00_a256zipf 253sym) — resolves sibling
  OPEN-2 (maxlen 10 NOT produced) as encoder-rare, not impossible.
- LUT verify 0 disagree in 21/21 MEASURED (own build_canonical + rev_bits per
  S3.7.d, u16 (sym<<8)|len). Totals: 2+4+16+64+1024+1024+64+64+64+256+512+512+
  512+256+256+4+8+128+256+32+32 = 5490 entries, 0 disagree.
- Packing (sym<<8)|len PROVEN, (sym<<4)|len FALSIFIED MEASURED (e00_a16_5k):
  (sym<<4) fails 16/16 (sym>>4 = 1040/1168/1104/1232, all >255);
  (sym<<8) fails 0/16 (entries 0x4104/0x4904/0x4504/0x4d04: sym 65/73/69/77 len 4).
- MSB run test (03 6.4): pow2_only True trivially but nruns==n, hist [(1,n)] in
  4/4 sampled (n=16/64/1024/256) MEASURED. NO long runs, all runs len 1.
  Long-run signature does NOT fire. Bit-reversed strided replicas, NOT contiguous.
  03 test is MSB-first-only. Own strided verify is correct test.
- symbols[256] permutation 0..255 in 11/11 sampled MEASURED (unique 256/256).
  First nsym = used set (match_set True 11/11), sorted by (len,sym) ascending
  (full_match True 4/4 tested: text, a256skew, runsvar tok, a2 dist).
  Rest = unused ascending (rest==sorted_unused True 5/5). Resolves sibling OPEN-4.
  Examples: a2 [65,66,0,1,2..]; text [32,101,105,111,117,97..] lens [3,4,4,4,4,5..];
  runsvar tok [71,7,64] lens [1,2,2].
- Stale prefix reuse MEASURED: LUT area shared, last table overwrites prefix,
  remainder persists iff earlier maxlen > last maxlen.
  e05_a256skew: last max8 512B + stale 1536B (lens {2,8,9,10}) = 2048B total.
  br_p8noise1: last max5 64B + stale 448B (lens 2-8) = 512B total.
  e05_a2/a4/textnoise1: no stale (last is max). Single-HUFF: no stale (remainder
  dual-untouched 7/7 e00 series).
- Capacity 2064 = 2048 + 16 MEASURED: maxlen-10 LUT 2048B fills [S,S+2048),
  slack [S+2048,S+2064) untouched even then (2/2 max10 cases). Slack purpose
  unknown (OPEN-3 carried).
- No bucket/CDF/range/stretch signatures in window (widths u16 LUT + u8
  lengths/symbols, Kraft==1, maxlen<=10). Huffman family corroborated dynamic
  (R3.28): forward reader + built tables in scratch.

## 4. Q3: RAW/REPEAT substreams build zero table

Verdict: YES, zero table built, window region untouched. PROVEN MEASURED.

- 5/5 zero-HUFFMAN cases window 0/2576, tail 0 MEASURED:
  runA100 (REPEAT/REPEAT/REPEAT/RAW) dual 3; runA5k (REPEAT/REPEAT/RAW/RAW) dual 7;
  ab5k (RAW/REPEAT/RAW/REPEAT) dual 13; p64_5k (RAW/REPEAT/RAW/REPEAT, 5B bitstream)
  dual 76; ab30 (RAW/REPEAT/RAW/REPEAT, lc0) dual 8.
- Raw block (e05_a256_5k, 5000B raw): dual 0/65536 MEASURED. Raw decode writes
  NOTHING to scratch.
- p64 5B bitstream (lane index/suffix, 0 HUFFMAN) writes NOTHING to window
  MEASURED (0/2576). Suffix-bit pass leaves no table.
- Single-HUFF remainder untouched MEASURED: e00 series LUT remainder [S+footprint,
  S+2064) 0 touched (7/7); fixed 512 touched (last table only). Non-HUFF
  substreams (tok REPEAT, len RAW, dist RAW) leave no trace.
- Multi-HUFF single Kraft hit MEASURED (21/21): non-HUFF substreams in mixed
  blocks (e.g., e05_a2 len RAW, br_runsvar len/dist RAW) produce no second hit.
- Layout +2576 unconditional (HUFFMAN or not) — out of scope for interior, but
  tail 0 in all 26 single-block corroborates reserve (see sibling SCRATCHMAP §4
  for byte-exact flips; not re-tested here).

## 5. Evidence lines (all values)

Format: case blocks end_ok sum orig S modes tc lc litc dc dual win blind Kraft LUT.
All end_ok True, all sum==orig, all dec_match True (22/22 + 6 brute-force).

- e00_a2_5k 1 True 5000 5000 S5088 [HUFF,REP,RAW,RAW] 1 5 5000 0 dual5522
  win516 blind1/1 kraft@2064 2sym max1 LUT0/2
- e00_a4_5k 1 True 5000 5000 S5088 [HUFF,REP,RAW,RAW] 1 5 5000 0 dual5526
  win520 blind1/1 kraft@2064 4sym max2 LUT0/4
- e00_a16_5k 1 True 5000 5000 S5088 [HUFF,REP,RAW,RAW] 1 5 5000 0 dual5550
  win544 blind1/1 kraft@2064 16sym max4 LUT0/16
- e00_a64_5k 1 True 5000 5000 S5088 [HUFF,REP,RAW,RAW] 1 5 5000 0 dual5646
  win640 blind1/2 kraft@2064 64sym max6 LUT0/64
- e00_a256skew_5k 1 True 5000 5000 S5088 [HUFF,REP,RAW,RAW] 1 5 5000 0 dual7566
  win2560 blind3/3 kraft@2064 256sym max10 LUT0/1024
- e00_a256zipf_5k 1 True 5000 5000 S5088 [HUFF,REP,RAW,RAW] 1 5 5000 0 dual7566
  win2560 blind2/5 kraft@2064 253sym max10 LUT0/1024
- e00_text_5k 1 True 5000 5000 S5088 [HUFF,REP,RAW,RAW] 1 5 5000 0 dual5646
  win640 blind1/1 kraft@2064 28sym max6 LUT0/64
- e05_text_5k 1 True 5000 5000 S224 [HUFF,RAW,RAW,RAW] 3 8 78 3 dual744
  win640 blind1/1 kraft@2064 28sym max6 LUT0/64
- e05_a64_5k 1 True 5000 5000 S5152 [HUFF,RAW,RAW,REP] 3 11 4995 1 dual5654
  win640 blind1/2 kraft@2064 64sym max6 LUT0/64
- e05_a2_5k 1 True 5000 5000 S3488 [HUFF,HUFF,RAW,HUFF] 616 2 124 535 dual4441
  win1024 blind1/1 kraft@2064 52sym max8 LUT0/256
- e05_a4_5k 1 True 5000 5000 S5888 [HUFF,HUFF,RAW,HUFF] 963 5 117 938 dual7311
  win1536 blind1/1 kraft@2064 73sym max9 LUT0/512
- e05_a16_5k 1 True 5000 5000 S7968 [HUFF,HUFF,HUFF,HUFF] 944 242 2100 926
  dual9452 win1536 blind1/1 kraft@2064 65sym max9 LUT0/512
- e05_a64skew_5k 1 True 5000 5000 S6816 [HUFF,HUFF,HUFF,HUFF] 820 294 2068 709
  dual8263 win1536 blind1/1 kraft@2064 72sym max9 LUT0/512
- e05_a256skew_5k 1 True 5000 5000 S6560 [HUFF,HUFF,HUFF,HUFF] 707 340 2653 554
  dual9030 win2560 blind4/2 kraft@2064 72sym max8 LUT0/256 stale1536 (max10 earlier)
- e05_a256zipf_5k 1 True 5000 5000 S5824 [HUFF,HUFF,HUFF,HUFF] 216 181 4346 208
  dual8343 win2560 blind2/4 kraft@2064 56sym max8 LUT0/256 stale1536
- e05_br_runsvar 1 True 5000 5000 S192 [HUFF,HUFF,RAW,RAW] 45 52 45 0 dual662
  win520 blind1/1 kraft@2064 3sym max2 LUT0/4 (tok-last)
- e05_br_runsfix 1 True 5000 5000 S288 [HUFF,HUFF,HUFF,RAW] 77 77 77 0 dual759
  win528 blind1/3 kraft@2064 4sym max3 LUT0/8 (len-last)
- e05_br_textnoise0 1 True 5000 5000 S416 [HUFF,HUFF,HUFF,RAW] 108 107 93 4
  dual1096 win768 blind1/1 kraft@2064 47sym max7 LUT0/128 (len-last)
- e05_br_textnoise1 1 True 5000 5000 S1088 [HUFF,HUFF,HUFF,RAW] 382 216 326 21
  dual2053 win1024 blind1/1 kraft@2064 32sym max8 LUT0/256 (len-last)
- e05_br_repblk0 1 True 5000 5000 S672 [HUFF,HUFF,RAW,RAW] 33 26 407 26 dual1172
  win576 blind1/1 kraft@2064 10sym max5 LUT0/32 (tok-last)
- e05_br_p8noise1 1 True 5000 5000 S1056 [HUFF,HUFF,HUFF,HUFF] 318 179 218 57
  dual2024 win1024 blind1/1 kraft@2064 9sym max5 LUT0/32 stale448 (max8 earlier)
- e05_runA100 1 True 100 100 S96 [REP,REP,REP,RAW] 1 1 1 0 dual3 win0 blind0/0 none
- e05_runA5k 1 True 5000 5000 S96 [REP,REP,RAW,RAW] 1 5 1 0 dual7 win0 blind0/0 none
- e05_ab5k 1 True 5000 5000 S160 [RAW,REP,RAW,REP] 1 5 2 1 dual13 win0 blind0/0 none
- e05_p64_5k 1 True 5000 5000 S192 [RAW,REP,RAW,REP] 1 6 64 1 dual76 win0
  blind0/0 none (5B bitstream, no table)
- e05_ab30 1 True 30 30 S128 [RAW,REP,RAW,REP] 1 0 2 1 dual8 win0 blind0/0 none
- e05_a256_5k RAW 1 True 5000 5000 dual0 (raw block, scratch untouched)
- e00_text_20k 2-block (multi, overlay): b0 S16480 lit16385, b1 S3680 lit3615;
  Kraft hits at 5744 (b1+2064) 28sym max6 + 18544 (b0+2064) 28sym max6.
  Dual runs union, last-writer per byte. Single-block map only; multi noted.

Differentials:
- e00_a64 vs e05_a64 window diff 0/2576 (same table, different S) MEASURED.
- e00_text vs e05_text window diff 48/2576 (lengths 4 syms, symbols 15, LUT 48B)
  MEASURED (lit5000 vs lit78 distributions).
- e00_a2 vs a4: LUT diff 7B, fixed diff 71B MEASURED.
- LUT offsets: [0]=len (1/2/4/6/3 for a2/a4/a16/a64/text); beyond footprint
  poison 0xA5 MEASURED.

## 6. Unresolved

- OPEN-1 (carried): 16B slack [S+2048,S+2064) purpose. Untouched 26/26 incl.
  max10 full-LUT. No theory beyond alignment/pad. INFERRED weak: pad to 32B?
  2064 = 64*32 + 16? No, 2064/32 = 64.5. Not 32B multiple. Strength: none.
- OPEN-2 (narrowed): encoder maxlen distribution. Max10 produced (skewed 256,
  2/2), but never in dist/tok/len tables (max observed dist 9, tok 5, len 8).
  Whether encoder caps non-lit tables <10, or just rare. Needs broader corpus.
- OPEN-3: exact table-build order within fixed 512B (lengths first? symbols
  sort algorithm?). Symbols sorted by (len,sym) observed, but build steps
  (counting sort? insertion?) not traced. No lldb single-step into msh decoder
  (host stripped locals, sim unavailable — sim devices deleted, host only).
- OPEN-4: multi-block table lifetime. Two Kraft hits persist (b0 + b1) at
  different S. Whether decoder reuses or rebuilds per block from scratch 0
  (last-writer per byte observed, but build order across blocks not traced).
  Single-block map complete; multi out of scope.
- OPEN-5: distance suffix-bit pass scratch footprint (if any). p64 5B bitstream
  writes nothing to window; suffix reads presumably use lanes only. Not traced
  to scratch. No window effect observed.

## 7. Evidence index (files, this dir)

- tspace_enc.c / tspace_dec.c (own harness), frame.py (own framing/mode),
  detectors.py (own Kraft/LUT/bucket), dual.py (own dual-poison), inputs.py
  (own crafted inputs). lldb via batch cmds (memory read --binary, finish,
  frame variable scratch; python driver draft deleted after batch worked).
- e05_*.enc / e00_*.enc (+ in_*.bin inputs), *.pre_a5/post_a5/pre_5a/post_5a.bin
  (dual 65536B), *.dec_a5/dec_5a.out (round-trip verified).
- lldb_pre_a16b/post_a16b.bin (cmp-identical to harness).
- Key numbers: 65536/1388428/323468 scratch; x5 0xe05; __TEXT+24036/+42016;
  Kraft==1 x21; LUT 0/5490 disagree; MSB runs all-1s; window diffs 0 + 48;
  stale 1536/448; slack 0/16 x26; tail 0 x26; raw dual 0.
