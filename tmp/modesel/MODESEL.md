# MODESEL — substream mode-selection probing (clean-room, black-box)

143 COMP blocks, 572 substream rows. Own C harness + scripts, source in this dir.
Tags: MEASURED / INFERRED+chain / APPLE-DOC. No SYMBOL (no static work).
Part A S3.2/S5.5 treated as UNPROVEN, tested below.

## 0. Own walk verification (MUST pass first)

Tool: encdump.c (own framing+footer parse, no spec code reuse).
Checks per block: tag walk, u32le decoded_size, u16le bitstream/footer offsets,
10B footer (flags+tok/len/lit/dis counts), modes from flags 2:0/5:3/8:6/11:9,
byte-region cursor in order lit,tok,len,dis, bitstream index_bits/top5.

MEASURED:
- 0B→1B `ff`. "A"→7B RAW+ff. "AB"→8B RAW+ff. Exact walks.
- 143/143 COMP blocks: pos==enc_size, sum decoded_size==input, terminator final, decode match.
- C1/C4/C5/C6/C7 all 1. C8-C12 all 1. Cursor cur==bend all 143 (exact, encoder minimal).
- S3.13 cross-check: 'A'x1000 → flags 0x0009 tok1 len5 lit1 dis0, empty bitstream. Same shape as 16M example (counts identical, len bytes differ by length). [MEASURED]

## 1. S5.5 decision mapping (observed)

Order tested: 1 count==0→RAW, 2 single-distinct→REPEAT, 3 count≤10→RAW, 4 HuffmanSize≥8n→RAW, 5 else HUFFMAN.

### Test1: count==0 → RAW (emits nothing)
MEASURED: 81/81 count0 are RAW. dis0 RAW n=78. len0 RAW n=3 (skew90_30/60/80 e05, flags 0x0000).
No lit0 (first-block lit0 forbidden, S4.1.b — all 143 first blocks lit≥1). No tok0 (C8).
Forging: runA_22 dis0 RAW→REPEAT0 without extra byte → ret0 (overrun). With +1 extra byte → ret22 match1, consumes 1 emits 0. RAW0→HUFFMAN0 empty → ret0 (S3.2.c, even count0).
Verdict: Test1 HOLDS. Encoder minimal (RAW0, 0B). Decoder allows REPEAT0 if byte avail (wasteful), rejects HUFFMAN0+empty.

### Test2: exactly one distinct → REPEAT (one byte)
MEASURED:
- REPEAT counts: lit 1,22,100,500,1000,5000 (n=18). tok all 1 (n=101). len 1,2 (n=29; len2 REPEAT: bin2_500/600, byte 00). dis all 1 (n=29).
- Single-value large: e00 runs lit5000 REPEAT (5000×'A'→27B). Count22 REPEAT (runA_22 e00 lit22).
- No violations: 0/572 RAW with distinct1 count>0. All RAW count>0 distinct≥2 (2..256). No HUFFMAN≤10 (see Test3), HUFFMAN distinct unknown but multi by exclusion (single would be REPEAT, 0 violations).
- Order: REPEAT fires before Test3: count1 single→REPEAT (not RAW) in all 101 tok1 + 29 dis1 + len1 cases. Count2 single→REPEAT (len2), not RAW.
Verdict: Test2 HOLDS at 1,2,22+. Gap 3..21 single-value unobserved (rare naturally), no counterexamples. INFERRED: holds all n (chain: 0 single-value RAW/HUFFMAN in 572 rows + REPEAT at 1,2,22+).

### Test3: count≤10 multi → RAW (n≤10 boundary)
MEASURED:
- 0/103 HUFFMAN with count≤10. Smallest HUFFMAN per sub: lit11, tok24, len30, dis49.
- RAW ≤10 multi (all): lit10 distinct2 (bin2_110, skew90_100), tok9 distinct3 (per1000), tok6 distinct6 (skew90_50), len8 distinct? (skew), dis10 distinct7 (bin2_80/90), dis8 distinct6 (mix1000), len2 distinct2 (bin2_100), tok2 distinct2 (lorem), etc. n≈100+ rows.
- Boundary pair: lit10 RAW (bin2_110 distinct2; per10 distinct10; skew90_100 distinct2) vs lit11 HUFFMAN (skew90_50 e05: tok6 len1 lit11 dis3, flags 0x0042, bitstream 21B). 10→RAW, 11→HUFFMAN when pays.
- Formula 8n≤n+73 → n≤10: 10: 80≤83 True→RAW. 11: 88≤84 False→Test4. Matches observed 10/11 flip for low-entropy binary (header ~73b: 10+73=83>80 no pay; 11+73=84<88 pays). [MEASURED boundary + INFERRED header cost chain]
Verdict: Test3 HOLDS. Boundary exactly 10/11. No HUFFMAN≤10 in 143 blocks.

### Test4: HuffmanSize≥8n → RAW (size comparison, rollback?)
MEASURED same-count different-mode (count held, entropy decides):
- n=12: bin2_100 lit12 HUFFMAN (binary low-entropy, pays: ~12+73=85<96) vs dis12 RAW distinct9 (high-entropy, no pay: ~36+100+>96). Same file, same n, opposite modes.
- n=11: skew90_50 lit11 HUFFMAN (skewed, pays) vs per11 lit11 RAW distinct11 (uniform, no pay).
- n=31: mix2000 tok31 HUFFMAN (low-entropy) vs bin2_200 tok31 RAW distinct15 (high-entropy).
- n=24: mix1500 tok24 HUFFMAN vs len24 RAW distinct11.
Large-count RAW (uniform, never pays): lit32/50/100/200/256 RAW distinct==count (per32/50/100/200/500, all uniform 0..p-1). lit256 distinct256 → RAW (8n=2048, Huffman data 2048+header>2048).
Flip ranges (high-entropy): tok RAW≤31 → HUFFMAN≥44 (bin2_200 tok31 RAW; bin2_300 tok44 HUFFMAN). Dis RAW≤37 → HUFFMAN≥49 (bin2_300 dis37 RAW; bin2_400 dis49 HUFFMAN). Low-entropy binary: lit RAW≤10 → HUFFMAN≥11.
Verdict: Test4 HOLDS (size comparison exists, beyond count). Header amortization visible (larger n pays even high-entropy).

### Test5: otherwise HUFFMAN
MEASURED: 103 HUFFMAN rows, all n≥11, all multi (by Test2 exclusion). Smallest: lit11, tok24, len30, dis49. All decode correctly.
Verdict: HOLDS.

### S5.5.b rollback (speculatively write, measure, roll back bit counts only)?
MEASURED: 9+ suffix-only lanes (no HUFFMAN, bitstream 5B: payload1+index4). Payload bytes exactly v>>3 (distance suffix + leading 1, see §3 below), padding zero above. Examples: per9 payload 0x02 (suffix0+lead), per17 0x03 (suffix1+lead), per32 0x04 (2b suffix00+lead), per50 0x07, per100 0x0D, per200 0x19. Per500 3 distances: lane bytes 0x20/0x1F/0x3F = v>>3 for d=256/244/500, padding zero.
No stale residue. No non-zero padding. All 143 blocks cursor exact, minimal sizes.
INFERRED (chain: payload=v>>3 exact in 9+ varied alphabets/distances + padding zero + same payload across different speculative headers (per9 uniform vs skew skewed both 0x02) → stale would vary with header, leading-1 varies with distance only; observed varies with distance only): S5.5.b NOT behaviorally visible. Outputs consistent with both speculative+correct-rollback and decide-before-write. No evidence for stale-bytes claim; padding-zero holds (S5.6.b HOLDS for suffix lanes when leading accounted).
Verdict: S5.5.b UNPROVEN (implementation detail, black-box indistinguishable). No rollback residue observed.

## 2. S3.2 per-substream mode (observed)

S3.2.a cursor order lit,tok,len,dis, MUST NOT pass bitstream_offset.
MEASURED: 143/143 encoder cur==bend (exact). Forging: +1 extra byte (cur<bend) accepted (G per8+1→5000 match1; I runA_22+1→22 match1). Overrun (REPEAT0 without extra) rejected (D→0). Verdict: HOLDS (allow extra, reject overrun; encoder minimal exact).

S3.2.b count==0 still has mode, observed RAW consumes zero.
MEASURED: 81/81 count0 RAW (dis78 len3). Byte-region 0B for count0 RAW. Verdict: HOLDS.

S3.2.c HUFFMAN requires non-empty bitstream. Empty+HUFFMAN→reject.
MEASURED forging (per8 empty base, runA_22 empty):
- B lit→HUFF8 empty→0. B2 tok→HUFF1→0. B3 len→HUFF6→0. B4 dis→HUFF1 (last substream, no shift, 1B extra allowed by G)→0. D2 dis0→HUFF0 empty→0. E lit→HUFF11 nonempty (suffix-only 5B)→0 (malformed header, not S3.2.c).
- Controls: A tok REPEAT1→RAW1 same cursor/symbols→5000 match1. F dis REPEAT1→RAW1→5000 match1. G +1 extra no HUFFMAN→5000 match1 (extra allowed, so B4 reject is S3.2.c not cursor).
Verdict: HOLDS, including count0 (HUFFMAN0+empty→reject). Converse FALSE (non-empty does not imply HUFFMAN; suffix-only 5B blocks with all RAW/REPEAT: per9-32, skew, per500).

S3.2.d REPEAT constant fill, no table reuse, every HUFFMAN transmits own table.
MEASURED: REPEAT payloads single byte repeated (lit5000×'A', tok1×FF/c0, len2×00, dis1×07/0A). No cross-block HUFFMAN state tested (single-block corpus). Partial: constant-fill HOLDS; table-reuse untested (needs multi-block; note unresolved).

S3.2.e only recent[4]+output cross blocks; lanes/tables/cursors reset.
Not tested (single-block corpus; multi-block needed). Unresolved.

## 3. Incidental: distance suffix leading-1 (S3.11 vs observed)

MEASURED (suffix-only blocks, no HUFFMAN, lanes hold suffix only):
- 1-distance: per9 (d9 sym08) pay 0x02; per17 (d17 sym08) 0x03; per32 (d32 sym17) 0x04; per50 (d50 sym11) 0x07; per100 (d100 sym1B) 0x0D; per200 (d200 sym27) 0x19. Each payload = v>>3 fully (v=d+7), bits0..suffix_bits data, higher zero.
- 3-distance (per500, no HUFFMAN): syms 2F/23/2B, lane bytes 20/1F/3F = v>>3 for d256/244/500. Each lane bit suffix_bits=1 (leading), higher zero.
INFERRED chain: bit suffix_bits=1 in 12+ lanes across varied lit alphabets (uniform 9..256, skewed 2..4) and suffix_bits 1..5; position tracks distance suffix_bits not header content; higher bits always zero; same suffix_bits+value gives same payload across different headers (per9 vs skew both 0x02). Stale-residue would track header (vary) not distance; leading-1 tracks distance. Payload=v>>3 exact.
Finding: encoder transmits v>>3 fully (suffix_bits+1 bits), not suffix_bits bits with implicit leading. Part A S3.11 "implicit leading not transmitted" CONTRADICTED by measurement. S5.6.b padding-zero HOLDS (padding above leading, not above suffix). Decoder must read suffix_bits+1 bits (t=v>>3), distance=(t<<3)+low3-7 (equivalent to S3.11 formula with t=(1<<sb)+suffix).
Strength: strong (12+ lanes, exact values, cross-alphabet). Recommend Part A S3.11 amendment + S3.11.d lane-bit-count clause.

## 4. Boundaries summary (numbers)

- 10/11: no HUFFMAN≤10 (0/103); HUFFMAN at 11 (skew90_50 lit11). RAW at 10 multi (lit10/tok10/dis10). Header ~73b (10+73>80; 11+73<88).
- Single→REPEAT: 1,2,22+ (gap 3..21 unobserved, 0 violations in 572 rows).
- Count0→RAW: 81/81 (dis78 len3).
- Same-n flips: n11 (HUFF vs RAW), n12 (lit HUFF vs dis RAW), n24 (tok HUFF vs len RAW), n31 (tok HUFF vs tok RAW).
- Large RAW (uniform): lit256, lit200, lit100, lit50, lit32 all RAW. Never pays uniform.
- Large HUFFMAN: lit9000, tok954, len252, dis925.
- Suffix: 0 bits when suffix_bits0 (empty bitstream, per2-8); suffix_bits+1 bits otherwise (5B suffix-only blocks).

## 5. Unresolved

1. REPEAT counts 3..21 single-value: 0 observations (natural rarity). Test2 holds at 1,2,22+ with 0 violations; explicit 3..21 desirable but not falsifying.
2. Len HUFFMAN 11..29: 0 observations (len RAW≤24, HUFFMAN≥30). Len counts bimodal (≤8 mostly, 16/24 RAW, 30+ HUFFMAN). Boundary 10/11 holds via other subs; len-specific 11..29 HUFFMAN unconfirmed.
3. Tok HUFFMAN 32..43, dis HUFFMAN 38..48 gaps (RAW≤31/37, HUFFMAN≥44/49). Flip ranges bounded but not pinpointed to single n (entropy-dependent anyway; single-n flip only for fixed distribution).
4. S3.2.d table-reuse / S3.2.e cross-block reset: need multi-block corpus (all 143 here single-block). Not tested.
5. S5.5.b implementation (speculative vs decide-before-write): black-box indistinguishable (no residue). Would need timing or binary analysis (out of scope for this probe).
6. Exact Huffman header bit cost per alphabet (for Test4 size formula): approximated as ~73+data; exact per S3.8 header (meta+bitmap+packed) not measured bit-exact (would need full Huffman decode; suffix+symbols mixed in lanes).

## 6. Provenance / tools

Tools (this dir): encdump.c (walk+footer), dumpenc.c (hex), forgereject.c/checkcontent.c (decode+match), collect.py (CSV), forge.py/forge2.py (mode flips, extra-byte controls).
Inputs: runs, periods 1..1000, skewed 90/10, binary random 80..5000, lorem/text 100..9000, mixes, alpha 2/4/16/256. Selectors e00/e05 (e01/e09 spot-checked; modes follow same rules, parse differs).
Walk: 143/143 exact, decode match. [MEASURED]
Apple docs (via KICKOFF): LZ77 + length-limited Huffman + lazy parser; raw/compressed/end blocks; footer params; reserved bits; 64KB scratch; buffer API. [APPLE-DOC]
No binary/symbol reads. No web. No LZMESH writes (scratch only here).
