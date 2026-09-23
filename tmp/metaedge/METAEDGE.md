# METAEDGE — Huffman meta-alphabet edge probing (clean-room, black-box)

- Host: macOS 27.0 26A428 arm64. `compression_decode_scratch_buffer_size(0xE05)`=65536,
  `compression_encode_scratch_buffer_size(0xE05)`=1388428 [MEASURED, own `enc_probe`].
- Corpus: 29 inputs (own `gen_inputs.py`, deterministic seeds): uniform 2/8/16/256,
  rand alphabets 2/4/8/16/32/64/128/256, text, periods 3/4/8/16/64, runs, skewed, small sizes.
- Encoded 29/29 via live host `compression_encode_buffer(0xE05)`. Own framing parser,
  own S3.7/S3.8 decoder, own replay (`parse.py`, `walk.py`, `replay.py` — this dir).
- Method: black-box only. No binary reads, no SYMBOL work, no web. S3.8 treated as
  UNPROVEN hypotheses; all verdicts below from own measurements.
- Tags: [MEASURED] Apple-oracle bytes/behaviour; [INFERRED+chain] fits all observations.

## 0. Own framing + lane-index + header walk (prerequisite, re-derived)

- Block walk exact 29/29: `tag 0x00->5+u32le`, `0x01->u16le(+7)+10`, `0xFF` end,
  trailing 0, err None [MEASURED].
- 37 COMP blocks, 5 RAW blocks. C1,C2,C4,C5,C6,C7 pass 37/37 [MEASURED].
- Footer modes from own parse: 21 blocks carry >=1 HUFFMAN substream; 68 HUFFMAN
  headers total (literals 21, tokens 19, lengths 13, distances 15) [MEASURED].
- Lane index (S3.3 formula) parses on all 31 non-empty bitstreams: index_bits 1..12
  observed (tiny blocks ib=1; large ib=7..12); `index_size=max(4,(7*ib+12)/8)`,
  7 fields + implicit lane7, all lane starts <= payload, concat == payload 31/31.
  6 blocks region 0 (empty bitstream, no HUFFMAN) [MEASURED].
- Byte-region accounting exact 37/37 (`bcursor_end == len`, slack 0) [MEASURED].
- Meta lengths (11x3b lane0) + group_bitmap (32b lane0) re-derived for all 68 headers;
  all meta Kraft == 1 exact (Fraction), k10 == 1024, 68/68 [MEASURED].

## 1. Degenerate meta (S3.8.d: single-value -> two-symbol 1-bit codes, in-use+0 / +1)

12 single-packed-value headers observed. All: meta nz=2, both length 1, pair
(in-use, 0) with in-use != 0. S3.8.d pair rule CONFIRMED 12/12 for in-use!=0.

| stream | blk | sub | pair | value | n | main (max,nz) |
|---|---|---|---|---|---|---|
| rand128 | 0 | lit | [0,7] | 7 | 128 | 7,128 |
| rand128 | 1 | lit | [0,7] | 7 | 128 | 7,128 |
| rand16 | 0,1,2 | lit | [0,4] | 4 | 16 | 4,16 |
| rand32 | 0,1,2 | lit | [0,5] | 5 | 32 | 5,32 |
| rand64 | 0,1 | lit | [0,6] | 6 | 64 | 6,64 |
| rand8 | 0,1 | lit | [0,3] | 3 | 8 | 3,8 |

Values cover in-use {3,4,5,6,7} (uniform 8/16/32/64/128-symbol alphabets -> flat
main lengths log2(N)). All verdict OK, replay-exact (rotation-invariant) [MEASURED].

5 minimal two-valued headers (meta still 2-symbol 1-bit, packed uses both values;
genuine 0 + X, not dummy-paired): rand2 blk0/1 lit ([0,1], pk {0,1}, main 2x len1
+ 6x len0); rand4 blk0/1 lit ([0,2], pk {0,2}, main 4x len2 + 4x len0);
rand64 blk0 tok ([0,1], pk {0,1}, mainNz 2). All OK [MEASURED].

No meta with nz=1 observed (68/68 nz>=2) — encoder never emits single-symbol meta
[MEASURED]. In-use=0 sub-case ("+1 if in-use is 0"): UNOBSERVED via encoder.
Dead-branch proof [INFERRED+chain]: HUFFMAN count>0 needs >=1 nonzero main length
(S3.7.c, else undecodable) -> >=1 nonzero packed value -> all-packed-0 never
emitted; count==0 substreams observed RAW, never HUFFMAN. Forged packed-all-0
rejects on Apple decoder under pairs {0,7} (M8) and {0,1} (M9): dec=0 both [MEASURED].
"Decoder needs no special case" HOLDS: path rejects via S3.7.c empty-table check
(own decoder: main kraft fail; Apple: 0). Pair choice (+1 vs other) unknowable —
OPEN (needs synthesis; encoder-dead).

## 2. Meta limits

- 748 meta values over 68 headers: {0:411, 1:68, 2:70, 3:81, 4:86, 5:32}.
  max=5, min-nonzero=1, gt5=0, gt7=0 [MEASURED]. "Encoder limits to 5" HOLDS (68 hdrs).
  Field cap 7 (3-bit): values 6,7 never observed; DECODER acceptance of 6/7 OPEN
  (single-bit mutation breaks Kraft -> confounded; needs full synthesis).
- group_bitmap: popcount 1..32 observed, zero 0/68 in encoder output [MEASURED].
  Forged gb=0 -> Apple dec=0 on 3/3 streams (rand16, rand2, skew90) [MEASURED].
  S3.8.a (gb non-zero) CONFIRMED as decoder behaviour.
  gb +1 group (set bit31): 0 on 2/2. gb -1 group (clear bit0): 0 on 2/2 [MEASURED].
- used=8*popcount EXACT [INFERRED+chain, replay-proven]: own replay 29/29 byte-exact
  with used=8pc; used+8 -> 21/29 (8 HUFFMAN streams fail: downstream meta-Kraft
  fails + symbol overruns); used-8 -> 21/29 (SCATTER-SHORT on first header of all
  8 HUFFMAN streams); used=pc -> 0/21 weak-OK (all SCATTER-SHORT).
  Main-table Kraft==1 on 68/68 only under exact used [MEASURED].

## 3. Packed-lengths round-robin start lane + meta-table decode correctness

Claimed: packed round-robin from lane 0 (S5.6.a), symbol j from lane j%8 (S3.5.a),
meta-table canonical decode (S3.7). Own decoder, per-header results (68 headers):

- Weak decode (Kraft + range + no-overrun): 68/68 OK under start 0 (table below).
- Rotation sensitivity: packed(start0) vs packed(start1) identical on 12/68 (exactly
  the 12 single-value degenerate — rotation-invariant), DIFFER on 56/68 [MEASURED].
  Weak checks alone cannot fix start (lane rotation permutes packed multiset,
  preserving Kraft) — value proof comes from replay.
- Replay (own full decode + grammar + suffix + replay vs input bytes):
  packed=0: 29/29 byte-exact. packed=1..7: 21/29 each, SAME 8 fails
  (rand128 silent same-length content mismatch; rand16/rand2/rand32/rand4/rand64/
  rand8/skew90 hard C13/C15/C17/escape fails) [MEASURED]. sym=1: 21/29 (downstream
  meta-Kraft fails). suffix=1: 16/29 (suffix overruns incl. tiny blocks).
- Verdict: packed start lane 0 CONFIRMED [INFERRED+chain: only start 0 yields
  byte-exact replay on all 8/8 HUFFMAN-bearing streams; every other start fails
  all 8]. 12 degenerate headers start-agnostic (consistent, non-discriminating).

Per-header table (own decoder, start 0; kr=meta Kraft Fraction; rot=SAME/DIFF vs start 1):

| # | stream | blk | sub | cnt | metaMax | metaNz | gb | pc | used | pkR | mainMax | mainNz | rot | verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | rand128 | 0 | lit | 16379 | 1 | 2 | 0000ffff | 16 | 128 | 7,7 | 7 | 128 | SAME | OK |
| 2 | rand128 | 1 | lit | 32768 | 1 | 2 | 0000ffff | 16 | 128 | 7,7 | 7 | 128 | SAME | OK |
| 3 | rand128 | 2 | lit | 851 | 4 | 5 | 0000ffff | 16 | 128 | 6,10 | 10 | 128 | DIFF | OK |
| 4 | rand16 | 0 | lit | 3315 | 1 | 2 | 00000003 | 2 | 16 | 4,4 | 4 | 16 | SAME | OK |
| 5 | rand16 | 0 | tok | 2140 | 4 | 6 | 11111110 | 7 | 56 | 0,6 | 6 | 15 | DIFF | OK |
| 6 | rand16 | 0 | len | 395 | 5 | 7 | 000000bf | 7 | 56 | 0,7 | 7 | 26 | DIFF | OK |
| 7 | rand16 | 0 | dis | 2108 | 3 | 6 | 000007ff | 11 | 88 | 0,9 | 9 | 78 | DIFF | OK |
| 8 | rand16 | 1 | lit | 4400 | 1 | 2 | 00000003 | 2 | 16 | 4,4 | 4 | 16 | SAME | OK |
| 9 | rand16 | 1 | tok | 4670 | 5 | 7 | 11111110 | 7 | 56 | 0,7 | 7 | 21 | DIFF | OK |
| 10 | rand16 | 1 | len | 539 | 4 | 6 | 00000003 | 2 | 16 | 0,6 | 6 | 9 | DIFF | OK |
| 11 | rand16 | 1 | dis | 4632 | 3 | 5 | 00000fff | 12 | 96 | 5,9 | 9 | 96 | DIFF | OK |
| 12 | rand16 | 2 | lit | 4926 | 1 | 2 | 00000003 | 2 | 16 | 4,4 | 4 | 16 | SAME | OK |
| 13 | rand16 | 2 | tok | 5068 | 4 | 6 | 11111110 | 7 | 56 | 0,6 | 6 | 22 | DIFF | OK |
| 14 | rand16 | 2 | len | 611 | 4 | 5 | 00000003 | 2 | 16 | 0,5 | 5 | 10 | DIFF | OK |
| 15 | rand16 | 2 | dis | 5021 | 4 | 6 | 00001fff | 13 | 104 | 0,9 | 9 | 103 | DIFF | OK |
| 16 | rand2 | 0 | lit | 593 | 1 | 2 | 00000001 | 1 | 8 | 0,1 | 1 | 2 | DIFF | OK |
| 17 | rand2 | 0 | tok | 2964 | 5 | 8 | 00017377 | 12 | 96 | 0,8 | 8 | 56 | DIFF | OK |
| 18 | rand2 | 0 | len | 19 | 3 | 4 | 00000001 | 1 | 8 | 0,4 | 4 | 6 | DIFF | OK |
| 19 | rand2 | 0 | dis | 2562 | 3 | 5 | 000000ff | 8 | 64 | 0,8 | 8 | 57 | DIFF | OK |
| 20 | rand2 | 1 | lit | 674 | 1 | 2 | 00000001 | 1 | 8 | 0,1 | 1 | 2 | DIFF | OK |
| 21 | rand2 | 1 | tok | 3361 | 5 | 8 | 01013136 | 9 | 72 | 0,8 | 8 | 49 | DIFF | OK |
| 22 | rand2 | 1 | len | 18 | 3 | 5 | 00000001 | 1 | 8 | 0,4 | 4 | 5 | DIFF | OK |
| 23 | rand2 | 1 | dis | 2912 | 3 | 5 | 000000ff | 8 | 64 | 0,8 | 8 | 57 | DIFF | OK |
| 24 | rand32 | 0 | lit | 11154 | 1 | 2 | 0000000f | 4 | 32 | 5,5 | 5 | 32 | SAME | OK |
| 25 | rand32 | 0 | tok | 772 | 4 | 6 | 11101010 | 5 | 40 | 0,6 | 6 | 10 | DIFF | OK |
| 26 | rand32 | 0 | len | 635 | 4 | 6 | 8000bfff | 16 | 128 | 0,8 | 8 | 70 | DIFF | OK |
| 27 | rand32 | 0 | dis | 763 | 4 | 7 | 000003ff | 10 | 80 | 0,9 | 9 | 64 | DIFF | OK |
| 28 | rand32 | 1 | lit | 20613 | 1 | 2 | 0000000f | 4 | 32 | 5,5 | 5 | 32 | SAME | OK |
| 29 | rand32 | 1 | tok | 1805 | 4 | 5 | 11111110 | 7 | 56 | 0,6 | 6 | 13 | DIFF | OK |
| 30 | rand32 | 1 | len | 1410 | 4 | 7 | 000003ff | 10 | 80 | 0,9 | 9 | 64 | DIFF | OK |
| 31 | rand32 | 1 | dis | 1789 | 5 | 7 | 00000fff | 12 | 96 | 0,9 | 9 | 85 | DIFF | OK |
| 32 | rand32 | 2 | lit | 8048 | 1 | 2 | 0000000f | 4 | 32 | 5,5 | 5 | 32 | SAME | OK |
| 33 | rand32 | 2 | tok | 755 | 4 | 6 | 11101010 | 5 | 40 | 0,6 | 6 | 12 | DIFF | OK |
| 34 | rand32 | 2 | len | 577 | 3 | 6 | 000001ff | 9 | 72 | 0,8 | 8 | 51 | DIFF | OK |
| 35 | rand32 | 2 | dis | 745 | 4 | 7 | 00000fff | 12 | 96 | 0,9 | 9 | 77 | DIFF | OK |
| 36 | rand4 | 0 | lit | 385 | 1 | 2 | 00000001 | 1 | 8 | 0,2 | 2 | 4 | DIFF | OK |
| 37 | rand4 | 0 | tok | 2713 | 5 | 8 | 11113136 | 11 | 88 | 0,8 | 8 | 36 | DIFF | OK |
| 38 | rand4 | 0 | dis | 2657 | 4 | 6 | 00000fff | 12 | 96 | 0,9 | 9 | 85 | DIFF | OK |
| 39 | rand4 | 1 | lit | 640 | 1 | 2 | 00000001 | 1 | 8 | 0,2 | 2 | 4 | DIFF | OK |
| 40 | rand4 | 1 | tok | 4588 | 5 | 7 | 01013136 | 9 | 72 | 0,7 | 7 | 29 | DIFF | OK |
| 41 | rand4 | 1 | dis | 4548 | 3 | 6 | 00001fff | 13 | 104 | 0,9 | 9 | 98 | DIFF | OK |
| 42 | rand64 | 0 | lit | 16209 | 1 | 2 | 000000ff | 8 | 64 | 6,6 | 6 | 64 | SAME | OK |
| 43 | rand64 | 0 | tok | 21 | 1 | 2 | 11000000 | 2 | 16 | 0,1 | 1 | 2 | DIFF | OK |
| 44 | rand64 | 0 | len | 61 | 4 | 5 | 880bbfb5 | 17 | 136 | 0,6 | 6 | 26 | DIFF | OK |
| 45 | rand64 | 1 | lit | 30907 | 1 | 2 | 000000ff | 8 | 64 | 6,6 | 6 | 64 | SAME | OK |
| 46 | rand64 | 1 | tok | 259 | 3 | 4 | 11101010 | 5 | 40 | 0,4 | 4 | 6 | DIFF | OK |
| 47 | rand64 | 1 | len | 342 | 5 | 7 | bfffffff | 31 | 248 | 0,8 | 8 | 135 | DIFF | OK |
| 48 | rand64 | 1 | dis | 253 | 3 | 6 | 000005fe | 9 | 72 | 0,8 | 8 | 45 | DIFF | OK |
| 49 | rand64 | 2 | lit | 1998 | 2 | 3 | 000000ff | 8 | 64 | 5,7 | 7 | 64 | DIFF | OK |
| 50 | rand64 | 2 | tok | 17 | 2 | 3 | 11000010 | 3 | 24 | 0,2 | 2 | 3 | DIFF | OK |
| 51 | rand8 | 0 | lit | 425 | 1 | 2 | 00000001 | 1 | 8 | 3,3 | 3 | 8 | SAME | OK |
| 52 | rand8 | 0 | tok | 2693 | 4 | 6 | 11111114 | 8 | 64 | 0,7 | 7 | 24 | DIFF | OK |
| 53 | rand8 | 0 | len | 27 | 3 | 4 | 00000007 | 3 | 24 | 0,4 | 4 | 9 | DIFF | OK |
| 54 | rand8 | 0 | dis | 2648 | 3 | 6 | 000007ff | 11 | 88 | 0,9 | 9 | 83 | DIFF | OK |
| 55 | rand8 | 1 | lit | 208 | 1 | 2 | 00000001 | 1 | 8 | 3,3 | 3 | 8 | SAME | OK |
| 56 | rand8 | 1 | tok | 5485 | 5 | 7 | 01111114 | 7 | 56 | 0,7 | 7 | 21 | DIFF | OK |
| 57 | rand8 | 1 | dis | 5415 | 5 | 6 | 00000fff | 12 | 96 | 0,9 | 9 | 94 | DIFF | OK |
| 58 | rand8 | 2 | lit | 157 | 2 | 3 | 00000001 | 1 | 8 | 2,4 | 4 | 8 | DIFF | OK |
| 59 | rand8 | 2 | tok | 4072 | 5 | 7 | 01013116 | 8 | 64 | 0,7 | 7 | 23 | DIFF | OK |
| 60 | rand8 | 2 | dis | 4000 | 4 | 6 | 00001fff | 13 | 104 | 0,9 | 9 | 102 | DIFF | OK |
| 61 | skew90 | 0 | lit | 3081 | 4 | 5 | ffffffff | 32 | 256 | 3,10 | 10 | 256 | DIFF | OK |
| 62 | skew90 | 0 | tok | 4226 | 4 | 8 | 73f7f7f7 | 26 | 208 | 0,10 | 10 | 151 | DIFF | OK |
| 63 | skew90 | 0 | len | 991 | 4 | 8 | 0000005f | 6 | 48 | 0,8 | 8 | 35 | DIFF | OK |
| 64 | skew90 | 0 | dis | 1618 | 3 | 6 | 00000fff | 12 | 96 | 0,9 | 9 | 90 | DIFF | OK |
| 65 | skew90 | 1 | lit | 642 | 4 | 5 | ffffffff | 32 | 256 | 0,9 | 9 | 224 | DIFF | OK |
| 66 | skew90 | 1 | tok | 882 | 4 | 7 | 31f173f6 | 19 | 152 | 0,9 | 9 | 102 | DIFF | OK |
| 67 | skew90 | 1 | len | 209 | 4 | 7 | 0000001f | 5 | 40 | 0,7 | 7 | 23 | DIFF | OK |
| 68 | skew90 | 1 | dis | 387 | 3 | 6 | 00000fff | 12 | 96 | 0,9 | 9 | 78 | DIFF | OK |

All 68: meta Kraft Fraction == 1, k10 == 1024, packed in 0..10, main Kraft == 1,
symbols decoded == count, no overrun (zero-extended tail peek model, S3.4.a look-ahead).
Full meta arrays in `headers_start0.txt` (this dir). Main max reaches 10 (S3.7.a cap):
headers #3 (10), #61 (10), #62 (10) [MEASURED].

## 4. Apple-decoder mutation log (forged streams, own bit edits)

cap = input length; dec = `compression_decode_buffer` return [MEASURED]:

| tag | edit | cap | dec | read |
|---|---|---|---|---|
| M0 x3 | none (rand16, rand2, skew90) | 50000 | 50000 | healthy; rand16 byte-identical to input |
| M1 | truncate 50% (rand16) | 50000 | 0 | reject signal = 0 |
| M2 x3 | group_bitmap -> 0 (first HUFFMAN hdr; lane0 bits 33..64) | 50000 | 0,0,0 | gb=0 -> reject 3/3 |
| M3 x2 | gb set bit31 (add group) | 50000 | 0,0 | +1 group -> reject |
| M4 x2 | gb clear bit0 (drop group) | 50000 | 0,0 | -1 group -> reject |
| M5 x2 | flip lane0 bit0 (meta_length[0] LSB, breaks meta Kraft) | 50000 | 0,0 | meta-Kraft break -> reject |
| M6 | flip 1 byte in RAW-block payload (rand256) | 50000 | 50000 | nonzero; output differs at 1 byte (char 6) = silent corrupt; harness discriminates |
| M7 | flip last bit of lane0 (rand16 blk0) | 50000 | 50000 | output byte-IDENTICAL = unread zero pad (S5.6.b consistent) |
| M8 | packed -> all 0, meta pair {0,7} (rand8 blk0 lit) | 50000 | 0 | empty main table -> reject |
| M9 | packed -> all 0, meta pair {0,1} (rand2 blk0 lit) | 50000 | 0 | same under in-use-0-shaped pair |

Own decoder agrees on M8 (main kraft fail) [MEASURED].

## 5. Side findings (outside S3.8; recorded, tagged)

- F1 block-end clamp [INFERRED+chain, S4.4-adjacent]: byte-exact replay 29/29
  REQUIRES clamping literal/match copies to `block_start+decoded_size` (cursors still
  advance fully; C17-C20 then hold exactly). Without clamp: 21/29 (+2 over on 8
  streams). Audit: 11 blocks clamped, ALL last-token match 2->0 (terminator per
  S5.3.a), distances {1,13,130,1551,2082,2875,18785,22997} — never partial
  (no 2->1), never mid-block, never literals. Streams: rand128 x3, rand16, rand2,
  rand32, rand4, rand64 x2, rand8, single_plus1.
- F2 tiny bitstreams explained [INFERRED+chain]: 6 blocks with non-empty bitstream
  but zero HUFFMAN substreams (incr, period16/64, text, uniform16/256; region 5-6B,
  ib=1, psz=1-2) carry DISTANCE SUFFIX bits for RAW/REPEAT distances. Suffix pass
  unconditional (any mode, sb>0 -> read lanes). Proof: replay exact incl. these;
  suffix_start=1 fails 13/29 incl. incr/period16/period64 (suffix overrun lane1).
- F3 lane-tail pad unread [MEASURED]: M7 flip -> Apple output identical. Consistent
  with zero-padded flush (S5.6.b) + content-bounded reads.

## 6. Unresolved (OPEN with data)

- U1 meta lengths 6/7 decoder acceptance: observed 0/748 >5. Mutation confounded
  (any length change breaks Kraft or desyncs packed). Needs bitstream synthesis
  (lane writer + index writer) to forge Kraft-complete len-6/7 meta with consistent
  packed. Data: max observed 5; field admits 7.
- U2 S3.8.d "+1 if in-use is 0" pair choice: encoder-dead (proof in S1); forged
  instances reject via S3.7.c on both decoders (M8/M9). Pair itself unverifiable
  without encoder synthesis of an undecodable table. No spec impact (decoder needs
  no special case either way).
- U3 `index_bits` upper bound 23 (S3.3.a): observed max 12. Bounds 13..23 untested.
  Needs larger/odder streams (multi-MB inputs) to grow lanes. OF-04 adjacent.
- U4 packed/symbol/suffix starts for FIRST header when literals RAW but later
  HUFFMAN: covered implicitly (rand4 blk1 lengths REPEAT skipped; lane0 bitpos 0
  at first HUFFMAN header holds since RAW/REPEAT touch only byte region) — replay
  exact confirms. No separate test needed; noting for completeness.
- U5 single-build validation: all oracle work on macOS 27.0 26A428 host. Second
  Apple build (simulator/iOS) not attempted in this role.

## A. Files (this dir; all own work)

`enc_probe.c` (harness: scratch/enc/dec+dump/roundtrip), `gen_inputs.py`,
`parse.py` (framing + lane index + S3.7/S3.8 decoder), `walk.py`, `analyze.py`,
`alternatives.py`, `replay.py` (full decode + suffix + grammar + clamp + matrix),
`audit.py`, `packed_compare.py`, `mutate.py`, `debug2.py`, `inputs/` (29),
`enc/` (29), `enc_summary2.txt`, `headers_start0.txt` (68 rows + summary),
`mut/` (M0-M9 forgeries + Apple dumps). Repro:
`python3 gen_inputs.py && <encode loop ./enc_probe enc> && python3 walk.py 0 &&
python3 replay.py && python3 mutate.py`.


