# SCRATCHMAP — LZMESH decoder scratch layout (clean-room, live host codec)

Method: own harness (probe_enc/probe_dec, re-derived) + footer parsed by own
parse_footer.py + dual-poison (0xA5/0x5A) pre/post bins + lldb in-process
cross-read + forged-count binary search. All bins under this dir.
Tags: MEASURED / SYMBOL / INFERRED+chain / APPLE-DOC.

## 0. Anchors

- 65536 = compression_decode_scratch_buffer_size(0xE05) MEASURED (probe stderr,
  all runs). 1388428 = encode scratch MEASURED. APPLE-DOC "64 KB" matches.
- 0xe05 in x5 at compression_decode_buffer entry MEASURED (lldb).
- compression_decode_buffer @ libcompression.dylib __TEXT+24036 SYMBOL (lldb
  image lookup, positive control).
- msh_decode_buffer @ libcompression.dylib __TEXT+42016 SYMBOL (lldb image
  lookup on host /usr/lib/libcompression.dylib — exported, resolves despite
  stripped locals).
- lldb memory reads byte-identical to harness dumps: cmp PRE_MATCH + POST_MATCH
  MEASURED (t_ab_5000.enc, 65536B each).

## 1. Map (single compressed block, counts tc/lc/litc/dc from footer YOU parse)

```
off 0:    dist_u32[dc]        4*dc bytes, u32le decoded distances
          + pad to 32B multiple (0 bytes if dc==0)
next:     dist_sym[dc]        dc bytes, u8 symbol ((sb<<3)|low3)
          + pad to 32B (0 bytes if dc==0)
next:     lengths[lc]         lc bytes, u8 length extras
          + pad to 32B (0 bytes if lc==0)
next:     literals[litc]      litc bytes, u8
          + pad to 32B (litc==0 unobserved, see OPEN-1)
next:     tokens[tc]          tc bytes, u8 (tc!=0 enforced, C8)
          + pad to 32B
next (S): table window        2576 bytes FIXED (see 3), S = end of padded tokens
[S+2576, 65536):              untouched (dual-poison) in all 16 single-block cases
```

- Order distances(u32), distance_symbols, lengths, literals, tokens MEASURED
  (16/16 single-block dual-poison layouts; value-verified: u32 2/8/64 at [0,3],
  sym 0x01/0x07/0x1f at [32], 'AB' lits, token 0x07/0x7f/0xff).
- Element widths MEASURED direct as region sizes: u32 distances dc=1,2,3,45,
  560,913,920,1207 (4,8,12,180,2240,3652,3680,4828B; period8 dist=8,
  period64 dist=64); u8 sym dc bytes (same dc list); u8 len lc=0,1,5,6,36,102,
  218,313,507,669; u8 lit litc=1,2,3,8,64,81,129,136,614,747,1439,2148,5000;
  u8 tok tc=1,46,136,924,928,949,1444,2209.
- 32B rounding per substream MEASURED: pad gaps dual-untouched; bases downstream
  shift exactly: lit2->tok@128, lit3->tok@128, lit8->tok@128, lit64->tok@160
  (64 already aligned, tokens abut, no gap); len5/lit5000->tok@5056;
  lit3615->tok@3648 (roundup32(3615)=3616); len669->lit@928 (256+672).
- count==0 -> 0 bytes (no 32B slot) MEASURED: dc=0 (runA100, runA100k,
  tx5kL0: lengths at 0); lc=0 (ab_30: tok1 len0 lit2 dist1 -> lits at 64,
  tokens at 96).
- S4.2.e order + widths + rounding: PROVEN as stated (incl. HUFFMAN_SCRATCH
  2576, see 3).

## 2. Differentials (one count varied, rest fixed, counts from own footer parse)

- LEN: runA100 (1,1,1,0) vs runA100k (1,5,1,0): [0,0]->[0,4] (0x5a vs
  ff 96 86 01 00), lits stay @32 (0x41), tok stay @64 (0x07). MEASURED.
  Note 0x5a length byte == poison 0x5A: single-poison blind, dual resolves.
- LIT: ab_5000 lit2 vs period3 lit3 vs period8 lit8 vs period64 lit64
  (tok1, dist1, len5/5/6/6): lit runs [96,97]/[96,98]/[96,103]/[96,159],
  tok @128/128/128/160. MEASURED.
- DIST: runA100 dc0 (lengths@0) vs ab_100 dc1 ([0,3]=u32 2, [32]=0x01,
  lengths shift 0->64) MEASURED. Width 4x at dc=45 (180B), 913 (3652B),
  2656? (multi), 10416 (forge, layout only).
- TOK: no isolated encoder pair (tok covaries); width u8 MEASURED directly
  across tc=1,46,136,924,928,949,1444,2209 (region size == tc in all;
  last region before tables, directly bounded).
- LIT at scale: level-0 textlike_5000 (1,5,5000,0): lit [32,5031] 5000B,
  tok@5056, tables@5088. MEASURED.

## 3. Table window: 2576B at S (HUFFMAN_SCRATCH identity PROVEN)

- Footprint [S,S+2576) MEASURED 8/8 HUFFMAN cases (1,2,3,4 HUFF counts):
  tx5kL0 S=5088 end 7664; tx1k S=288 end 2864; tx3k S=512 end 3088;
  txt20k S=2496 end 5072; a4_5k S=5760 end 8336; skew S=10048 end 12624;
  skew2 S=5568 end 8144; a16 S=7936 end 10512; a4_20k-b0 (multi, overlaid).
  Span always exactly 2576. Tail [S+2576,65536) dual-untouched.
- 0 HUFFMAN cases (runA, ab, p3/p8/p64, tx100/300): window fully untouched,
  last-touched = padded tokens end. Suffix-bit bitstream (p64: 5B bitstream,
  dist REPEAT) writes NOTHING to window MEASURED.
- Internals [S,S+2064) LUT area + [S+2064,S+2576) fixed 512B MEASURED:
  - Fixed 512 = lengths[256] u8 + symbols[256] u8 of LAST HUFFMAN-decoded
    substream (S3.6 order lit->tok->len->dist, skipping non-HUFF):
    Kraft==1 EXACT (Fraction) 8/8: L0-lit 54sym max8; tx1k-tok 14sym max5;
    tx3k-len 38sym max7; txt20k-dist 25sym max5; a4-dist 74sym max9;
    skew-dist 89sym max9; skew2-dist 81sym max8; a16-dist 67sym max9. MEASURED.
  - LUT area prefix = last table's 2^maxlen x u16 (sym<<8)|len, bit-reversed
    (strided replicas, NO contiguous runs — 03 6.4 run test is MSB-first-only):
    0/32 entries disagree with lengths[] (txt20k, tx1k). MEASURED.
  - Remainder of LUT area = STALE prefix from earlier builds (slot reuse):
    txt20k LUT[32:256] stale (lens to 8, 71 syms); tx1k LUT[32:64] = stale LIT
    table (textlike syms, max6). MEASURED.
  - Observed LUT footprints: 128/256/512/1024B (maxlen 6/7/8/9).
    Capacity 2064 = 2048 + 16: fits maxlen-10 LUT (2048B) + 16B slack.
    maxlen 10 NOT produced (best effort: skew/skew2 -> 9/8). OPEN-2.
    16B slack purpose unknown (untouched in all cases). OPEN-3.
  - Second-half symbols[] order (code order?) not established. OPEN-4.

## 4. Layout enforcement: sum + 2576 <= 65536, byte-exact, unconditional

- Formula: r32(4*dc)+r32(dc)+r32(lc)+r32(litc)+r32(tc)+2576 <= 65536,
  r32(n)=0 if n==0 else roundup32(n). Reject blinds scratch (0 dual-touched).
- HUFFMAN block (a4_20k b0, tok=D dist=D): flip D=10416->10417 MEASURED
  dual-poison: 11829 touched (62944+2576=65520 pass-layout, late reject,
  dec_ret 0) vs 0 touched (62976+2576=65552 reject, dec_ret 0). Byte-exact.
- Non-HUFFMAN block (runA100k, tok=D dist=D): flip D=10472->10473 MEASURED
  dual: 10478 touched (62944+2576=65520) vs 0 (63008+2576=65584). Byte-exact.
  => +2576 applies WITH and WITHOUT Huffman (unconditional reserve). PROVEN.
- No payload pre-check before layout: D=100 forged dist-RAW (100B need vs
  7B region) still writes (106B: tok100+len5+lit1, dist 0) then dec_ret 0.
  Order INFERRED: layout -> per-substream copy w/ cursor checks -> replay.
  Chain: 0-touch iff formula violated; partial writes otherwise; tok-REPEAT
  full + dist-RAW zero at D=100. Strength: strong (2 blocks x flip).
- S5.4.d encoder mirror (unrounded/16 > 0xf40) consistency noted, not tested.
  OPEN-5.

## 5. Multi-block: per-block layouts OVERLAID from 0 (single-block only for map)

- tx20kL0 (2 blocks, lit16385 + lit3615): footprint = union; block0 lit
  [32,16416] persists; block1 tables at block1 offsets (lengths @5744 =
  3680+2064, Kraft 1, 54sym max8) vs block0 lengths @18544 (Kraft 1, 54sym
  max8); distributions differ 18/256B. Each block starts at scratch 0;
  last-writer-wins per byte. MEASURED. All map data above is single-block.

## 6. S4.2.e verdicts (was: UNPROVEN hypotheses)

- Order dist(u32 4x) / dist_sym / lengths / lits / toks: PROVEN (MEASURED 16/16).
- Each rounded to 32B: PROVEN (MEASURED pads + downstream bases).
- count 0 -> 0 bytes: PROVEN for dist + lengths (MEASURED); INFERRED all
  (uniform allocator; lit0 unreachable via first-byte rule S4.1.b, tok0
  forbidden C8).
- HUFFMAN_SCRATCH 2576 = table window after tokens: PROVEN (MEASURED 8/8,
  span exactly 2576, internals above).
- Total + 2576 <= 65536, violators rejected: PROVEN byte-exact both modes
  (MEASURED flips 10416/10417 + 10472/10473, dual-poison 0-touch).
- S4.2.e as a whole: PROVEN. No contrary evidence.

## 7. Unresolved (OPEN with data)

- OPEN-1: literal_count==0 region size (0B vs 32B). Encoder never emits
  (first-byte rule); analog dist0/len0 -> 0B. Forging valid lit0 block needs
  hand-built bitstream.
- OPEN-2: maxlen-10 table (LUT 2048B). Unproduced; observed max 9 (skew dist,
  89 syms). Encoder may cap at 9 in practice.
- OPEN-3: 16B slack in LUT area (2064-2048). Untouched always; purpose unknown.
- OPEN-4: symbols[256] second-half ordering + exact build algorithm.
  Data: used syms first (tx1k: 14 used then 0,1,2..), order not sorted.
- OPEN-5: S5.4.d encoder-side budget formula untested (encoder behavior).

## 8. Evidence index (files, this dir)

- probe_enc.c / probe_dec.c (own harness), parse_footer.py (own footer parse),
  diff_extents.py, forge.py, lldb_cmds.txt.
- t_*.enc (+ .enc.in inputs), *.scratch_pre/post.bin (a5 + 5a dual),
  f_* forged + bins, lldb_pre/post.bin (cmp-identical to harness).
- Key numbers: 65536/1388428 scratch sizes; x5=0xe05; __TEXT+24036/+42016;
  flips (10416/11829 vs 10417/0), (10472/10478 vs 10473/0); Kraft==1 x10
  (8 single + 2 overlay); LUT 0/32 disagree x2; overlay lens diff 18/256.
