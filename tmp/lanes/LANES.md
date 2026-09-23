# LANES — bitstream-lane black-box derivation

Scope: S3.2–S3.8 hypotheses, tested only. No binary, no docs beyond wall.
Method: own C harness (`enc_probe.c`, `compression_encode_buffer` 0xE05) + own
Python parser/decoder (`parse.py`, `huff_decode.py`, `raw_decode.py`, `controls.py`).
Host: macOS 27.0 arm64, dec_scratch=65536, enc_scratch=1388428 (own measurement).

Corpus: 83 files, 120 compressed blocks, 115 non-empty bitstreams, 331 HUFFMAN
substream headers, ~6 MB roundtripped. End-to-end exact (own decoder → byte-identical
input): 83/83 files.

Framing (own walk, prerequisite): CONFIRM [MEASURED]. 83/83: tags 00/01/FF only,
raw `5+u32`, comp `fo+10`, sum(decoded)==input, FF on final byte, 0 trailing,
Apple roundtrip match. Degenerates reproduced: `00 01 00 00 00 41 ff` (1B),
16M×'A' → 27B `01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff`.

---

## Q1 — lane index (S3.3)

- Top-5 of last byte = index_bits: CONFIRM [MEASURED]. 115/115 parse ok.
  Alternatives falsified on 4 blocks (small/med/large/tiny): low5 → lane7
  −18287/−223281 (neg); full byte → invalid; top5-first-index-byte → neg.
  Blind search (no formula assumed, balance+pred+lastbyte): unique hit on
  medium/large (alpha002: 1 cands idx10/ib10; json: 1 cands idx11/ib11;
  period16: 1 cands idx4/ib1). Small blocks (rs<150): 17-18 cands, all ib=5,
  formula idx most balanced (bal 10 vs 20-31) + header-readable (Q4).
- index_size = max(4,(7*ib+12)/8): CONFIRM [MEASURED]. 115/115 exact, 0 bad.
  max() branch hit: ib=1 → (7+12)/8=2 → 4, observed 4 (16 blocks).
- 7 fields LSB-first contiguous, field i at bit i*ib: CONFIRM [MEASURED].
  Exact end-to-end decode 83/83 depends on exact splits. MSB-first falsified:
  lorem sum 133 > ps 118 (impossible); elsewhere balance far worse.
  Byte-aligned 7×u16 impossible: idx 4-12 < 14 bytes needed.
  Bit proof (c_code200k ib=5, index `39 ca 18 5f 2c`): byte0 0x39=00111001,
  bits0-4 = 11001b = 25 = field0. Fields [25,17,18,17,17,15,17], lane7=18.
- Lane7 implicit (remainder): CONFIRM [MEASURED]. 8th-field reads disagree:
  5 vs 18 (code200k), 320 vs 632 (alpha002), 1536 vs 4065 (json b3).
  Capacity: 8*ib+5 > idx*8 for ib≥4 (e.g. ib10: 85>80) — no room for 8th field
  + ib storage. Tiny ib=1 ambiguous (8th=0=implicit) — large blocks decide.
- index_bits range observed: MEASURED {1:16, 4:3, 5:6, 6:18, 7:4, 8:1, 9:3,
  10:15, 11:22, 12:22, 13:5} over 115 bitstreams. 2,3,14-23: OPEN (unobserved).
- Encoder rule ib = bitlen(max_lane): CONFIRM [MEASURED]. 115/115 pred==ib,
  including ib=13 (lanes ~4950-5763, e.g. huge64 b2 [4988,4959,4956,4955,
  4956,4956,4952,4950]).
- S3.3.e spare ≥5, self-describing: CONFIRM [MEASURED]. spare = idx*8−7*ib:
  5-25 all blocks; ib=13 → exactly 5 (minimum). Last-byte low3 = field data
  when 7*ib mod 8 crosses into it (ib5: 0x2a/0x2b/0x2c low3 = 2/3/4, varies;
  ib13: 0x6b/0x6c/0x6d low3 = 3/4/5, varies), else zero spare (ib10/11/12:
  low3 always 0, 59 blocks).
- S3.3.f u32le load "4 bytes available": CORRECT [MEASURED+INFERRED].
  Lane6 load off+4 exceeds region end on all large blocks (e.g. alpha002 b0:
  off 5002+4 > rs 5005). Bytes exist in whole buffer (footer+blocks+FF follow
  per C7). "Available" = remaining source, not region. Same philosophy as S3.4.a.
- S3.3.a ib∈1..23: half-OPEN. Observed 1,4-13 all in range; 0/24+ rejection
  untested (needs crafted input to decoder — different lane).

## Q2 — lane assignment (S3.5)

- Symbol i → lane i mod 8 (Huffman symbols): CONFIRM [MEASURED]. End-to-end
  exact 83/83 with i%8 continuing positions. Misposition → Kraft fail (Q3
  controls). Min HUFFMAN counts observed: L17/T19/N23/D116 (all >10; consistent
  with count≤10→RAW, never contradicts).
- Suffix i → lane i mod 8: CONFIRM [MEASURED]. 12/12 suffix-only all-RAW blocks
  exact from bit 0. Smoking gun h_skew60: sb [0,0,1,2,1] → lanes [0,0,1,1,1,0,0,0]
  (0-bit suffixes → 0-byte lanes 0,1). dist_count 3→lanes 0-2 (h23_p500),
  4→lanes 0-3 (h_tiny60), 5→lanes 0-4 (h_tiny100).
- Single-symbol walk lanes 0..7: CONFIRM for suffixes (above) [MEASURED];
  OPEN for HUFFMAN symbols (encoder never emits: single-distinct→REPEAT,
  count≤10→RAW; smallest HUFFMAN count 17).
- Multi-symbol distribution: CONFIRM balanced [MEASURED]. Large-lane spread
  19-74B on 500-4100B lanes (<5%). Lane0 excess = n_huff×65/8:
  n0: 0.4 (pred 0.0, 16 blocks); n1: 8.7 (pred 8.1); n2: 17.2 (pred 16.2);
  n3: 27.4 (pred 24.4); n4: 33.5 (pred 32.5). Tight on small, mean-exact on
  large (per-lane code-length variance ±tens of bytes over 1000s of symbols).
- Batching 40 symbols / 16 suffixes: OPEN, unobservable from bytes [INFERRED].
  Chain: S3.5.c states per-symbol refills conformant → refill schedule has no
  bitstream signature by construction; encoder writes i%8 unconditionally with
  no batch padding hypothesized; no batch-boundary artifacts found. Needs
  dynamic lane (breakpoint refill sites). Lane assignment (the observable part)
  confirmed above 4 ways.

## Q3 — substream order + continuity (S3.6)

- Order literals→tokens→lengths→distances(symbols), then suffix pass: CONFIRM
  [MEASURED]. Exact 83/83. Falsification controls on 4-HUFFMAN block
  (c_alpha002 b0, counts 970/3758/490/2234): swapped T/L → 2nd header Kraft
  1488≠1024 FAIL; reversed D/N/T/L → Kraft 1128≠1024 FAIL.
- No re-alignment between substreams/passes: CONFIRM [MEASURED]. Forced
  byte-realignment → Kraft 1552≠1024 FAIL. Quantitative (h_skew250, lanes
  [9,1,1,1,1,1,1,1]): after literals pos=[69,3,3,3,3,3,3,3]; realign wastes 38
  bits, leaves 0 free for 22-bit suffix → impossible. Suffix starts mid-byte.
- Lane byte consumption vs counts: CONFIRM [MEASURED]. h_skew250 lane0 72/72
  exact fill (65 header + 1 lenval + 3 symbols + 3 suffix bits); all lanes
  within caps on all 115 bitstreams, suffix pass ends at/near caps.

## Q4 — Huffman header from lane 0 (S3.8 + S3.7)

- 11×3-bit meta + 32-bit group bitmap from lane 0: CONFIRM [MEASURED]. 331/331
  headers parse; 0 Kraft failures; 0 zero bitmaps. Bytes (h_skew250 lane0
  `09 00 00 00 00 02 00 00 0c`): byte0 0x09 → meta0=1,meta1=1; zeros →
  meta2-10=0; byte5 0x02 bit41 → bitmap bit8 = 0x00000100.
- Group-of-8 granularity: CONFIRM [MEASURED]. used=8×popcount, scattered
  ascending. h_skew250: symbols {A,B} → group 8 only (0x40-0x47, bitmap 0x100).
  alpha002: {0,1} → group 0 (bitmap 0x1). Coverage: 180/180 substreams, every
  decoded symbol inside bitmap groups, 0 failures. Popcount: 1-25 (327),
  31 (1), 32 = full alphabet (3).
- Meta Kraft validity: CONFIRM [MEASURED]. 331/331 Kraft==1 exact (Fraction)
  and sum10==1024. meta_max: {1:44, 2:16, 3:92, 4:101, 5:78} — never 0, never
  6-7 (encoder caps at 5 per S3.8.b ✓). Degenerate two-1-bit-meta (S3.8.d):
  44/331 (13%), e.g. h_skew250 meta [1,1,0×9].
- 256-symbol table Kraft sum10==1024: CONFIRM [MEASURED]. 331/331 exact.
  table_max observed 1-9 ({1:5,2:8,3:12,4:41,5:30,6:40,7:74,8:19,9:102});
  table_nz 2-195. maxlen 10 never emitted → S3.7.a limit-10 clause OPEN at
  boundary (decoder rejection of >10 untested, needs crafted input).
- Canonical construction + bit-reversed fill (S3.7.b/d): CONFIRM [MEASURED,
  joint]. Exact decode 83/83 requires both; wrong construction → garbage.
- Bitmap bit order LSB-first (first-read bit = group 0): CONFIRM [MEASURED,
  joint]. MSB-first would map alpha002 {0,1} to wrong groups → decode fails.

## Bonus (framing-adjacent, own verification)

- B1 footer/modes (S2.5/S3.2): CONFIRM [MEASURED]. 14 mode combos observed;
  (2,2,2,2)×54 most common; all-RAW (0,0,0,0)×13. Byte-region consumption
  exact on all 120 blocks. Modes observed ∈ {0,1,2} only — reserved 3-7 never
  emitted. S3.2.c holds one way: HUFFMAN→non-empty 115/115, no HUFFMAN+EMPTY.
- B2 RAW distances use lane suffixes: CONFIRM [MEASURED, major]. All-RAW blocks
  carry suffix-only bitstreams (ib=1, lanes 0/1B). h_tiny60 exact: dsyms
  `0c 0a 09 14` → sb [1,1,1,2], lane bytes `02 03 03 05` → suffixes [0,1,1,1]
  → distances [13,19,18,37] → 60/60 exact, counts 18/18,4/4,2/2.
  Empty ⟺ zero-HUFFMAN + zero suffix bits: 5/5 empty blocks (ab/p03/p04/p08:
  1 distance sb=0, d=2/3/4/8 = periods ✓; t16m: dc=0).
- B3 suffix-lane tail bits non-zero: MEASURED (h_tiny60 lanes `02 03 03 05` =
  suffix + '1' + zeros). S5.6.b zero-padding does not cover suffix pass as
  written. Stale-speculative-residue explanation: INFERRED (consistent values,
  e.g. lane0 0x02 = suffix bit0 + stale meta0=2 bit; but 48/48 lanes show
  next-bit-1 — too uniform for random stale; mechanism OPEN). Symbol-lane pad
  content (S5.6.b proper): OPEN (consumed bits exact; beyond-consumed unchecked).
- B4 S3.4.a look-ahead behaviorally confirmed: strict per-lane peek failed 6
  blocks; zero-fill peek + strict consume exact 83/83. Real decoder over-reads
  past lane end harmlessly (partition property). INFERRED chain + MEASURED fits.

## Unresolved (for other lanes)

- U1 ib ∈ {2,3,14..23}: unobserved 0/115. 2,3 likely unencodable (any HUFFMAN
  → lane0 ≥9B → ib≥4; suffix-only 2-7B window never hit despite targeted hunt:
  medium periods p500-4000 gave ib 1,4,5). 14+ exceed u16 block ceiling
  (region ≤~65K → lane ≤~8K → ib≤13). Decoder acceptance/rejection of crafted
  ib: different lane.
- U2 40/16 batching: no byte signature (see Q2).
- U3 table maxlen 10, meta max 6-7, reserved modes 3-7, ib 0/24+: encoder never
  emits; decoder behavior needs crafted/corrupt-input lane.
- U4 suffix-tail '1' mechanism (stale vs flush bit): cosmetic, decode unaffected.
- U5 S5.6.b symbol-lane pad zeros: unchecked beyond consumed bits.

## Artifacts (all in this dir)

enc_probe.c (harness), parse.py, collect_lanes.py, test_alternatives.py,
blind_search.py, gen_corpora.py, gen_sweep.py, gen_hunt.py, raw_decode.py,
huff_decode.py, controls.py, survey_headers.py; 83 .bin/.lz pairs + .walk/.parse.
