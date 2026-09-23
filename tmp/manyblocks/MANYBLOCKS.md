# MANYBLOCKS — multi-block robustness (live host codec)

Harness: own `mb.c` in this dir. Built: `xcrun clang -O2 -o mb mb.c -lcompression`.
Host: macOS 27 arm64, `COMPRESSION_LZMESH=0xE05` from SDK `compression.h`.
Tags: MEASURED / INFERRED+chain below. No other LZMESH contact.

## 0. Own framing walk verified first [MEASURED]

Walk per S2.8 (00→+5+u32, 01→+u16@7+10, ff=stop, else reject).
7 Apple streams (1B..1MB, raw+comp): walkrc=0 all, endpos=size-1 all,
sum(decoded_size)=input len all. Examples: 1B→enc7/1raw; 100B run→enc23/1comp;
200B text→enc142/1comp; 200B rand→enc206/1raw; 100KB text→enc17571/3comp;
1MB text→enc173322/11comp. Decode match=1 all.

## 1. Block-count scale: concat Apple single-block bodies + ff

Bodies: 200B text→comp (~140B), 200B rand→raw (205B). Each verified single-block+ff before concat.

### 1a. All-raw concat [MEASURED] — VALID at all scales

| blocks | built | walk | decode | match | dec_us | us/blk |
|---:|---:|---|---|---|---:|---:|
| 10 | 2051 | 10r+0c | 2000/2000 | 1 | 2 | 0.20 |
| 100 | 20501 | 100r | 20000/20000 | 1 | 3 | 0.03 |
| 1000 | 205001 | 1000r | 200000/200000 | 1 | 7 | 0.01 |
| 10000 | 2050001 | 10000r | 2000000/2000000 | 1 | 123 | 0.01 |

2KB-block repeat (20KB..20MB out): 10→3us, 100→10us, 1000→322us, 10000→2718/3550us
(2 runs), match=1 all. ~linear: 10x bytes ≈ 8.4-11x time. No block-count ceiling to 10000.

### 1b. All-compressed concat [MEASURED] — REJECTED at all scales

| blocks | built | walk | decode |
|---:|---:|---|---|
| 10 | 1425 | 10c sum=2000 | 0 |
| 100 | 13962 | 100c sum=20000 | 0 |
| 1000 | 139044 | 1000c sum=200000 | 0 |
| 10000 | 1389931 | 10000c sum=2000000 | 0 |

Framing walks exact (ff on last byte, sums exact) — reject is semantic, not framing.

### 1c. Pair matrix isolates cause [MEASURED]

200B bodies. raw=rand body, comp=text body.

| A | B | decode | match |
|---|---|---|---|
| raw | raw | 400 | 1 |
| comp | raw | 400 | 1 |
| raw | comp | 0 | 0 |
| comp | comp(diff) | 0 | 0 |
| comp | comp(SAME bytes) | 0 | 0 |

Rule: Apple comp single-block body valid ONLY at stream offset 0. Fails from block 2 on.
SAME-bytes pair still 0 → not match-content/state cause (identical output would satisfy
content refs); per-block accounting cause.

[INFERRED, strong] chain: (1) SAME-pair reject rules out distance/content mismatch;
(2) comp+raw OK rules out trailing-position intolerance in general; (3) S4.1 first-byte
rule fires only at global offset 0 — standalone comp block's literal stream accounts
literals[0] as auto-emitted; as block 2+ one literal goes unconsumed → C18 reject.
Consistent with F1-forged literal_count=0 block accepted at offset>0 (§2).

### 1d. Valid mixed at scale: 1 comp + N raw [MEASURED]

| blocks (1c+rest raw) | decode | match | dec_us |
|---|---|---|---|
| 10 | 2000 | 1 | 4 |
| 100 | 20000 | 1 | 6 |
| 1000 | 200000 | 1 | 10 |
| 10000 | 2000000 | 1 | 163/127 |

### 1e. Apple-natural multi-comp-block streams [MEASURED] — valid, rep chains across blocks OK

| input | enc | blocks | decode | match | dec_us |
|---|---|---|---|---|---|
| 1MB text | 173322 | 11c | 1000000 | 1 | — |
| 10MB text | 1732884 | 91c | 10000000 | 1 | 5889/8686 |
| 30MB text | 5200312 | 270c | 30000000 | 1 | 20713/22803 |

~110KB raw/block steady state. 270-block all-comp stream decodes exact.
Time ~linear in bytes (3x bytes → 2.6-3.5x time, 2 samples each, noisy).

## 2. Recent-state across blocks: forged rep chains [MEASURED]

Hand-built per spec Part A S2/S3 (empty bitstream, RAW/REPEAT modes only).

- F1: raw(16B "A".."P") + forged comp(rep0, len12, d1, literal_count=0) + ff.
  43B stream, walk 2 blocks sum=28 → decode=28, bytes `ABCDEFGHIJKLMNOP`+12x`P`. match=1.
  Proves: raw transparent to recent state; rep usable at offset>0; literal_count=0
  non-first comp block accepted.
- F1-construction note: first attempt dec=9/fo=11 → decode=0, exactly C6
  (fo<decoded_size) enforcement. Fixed dec=12 → accept. C6 confirmed live.
- F2: raw(16B) + forged new_dist(d=5,sb=0,len43) + forged rep0(len19) + ff.
  65B stream, walk 3 blocks sum=78 → decode=78 match=1, bytes = 16 distinct +
  62B periodic `LMNOP` from d5 (block3 output `NO...` pattern, NOT d1-run `MM...`).
  Proves: recent[0]=5 set in block2 read in block3 → recent_distances persist across
  block boundaries; new_dist with suffix_bits=0 + EMPTY bitstream accepted (suffix
  pass over 0 bits needs no lane bytes); new_dist usable at offset>0.

Verdict: rep_index usable end-to-end across 1000s of blocks (Apple-natural §1e) and
across forged block joints (F2). No block-local reset observed anywhere.

## 3. C7 / last-block-at-buffer-end [MEASURED]

Base streams: 1KB text (1c), 100B run (1c), 1MB text (11c), 1000-raw concat.

- ff + k trailing zero bytes, k=0..16: decode exact + match=1, ALL cases
  (1KB: 17/17; 100B: 17/17; 1MB/11c: 17/17; 1000-raw: 17/17).
- ff + 1..4 extra ff bytes: match=1 all. ff + fake raw block + ff: match=1
  (trailing never parsed; decoder stops at first ff).
- Missing ff, trailing COMPRESSED block: decode=0 (1KB exactcap→0; 100B exactcap→0;
  1MB exactcap→0). = C7 strict-`<` enforcement (fo+10 !< remaining).
- Missing ff, trailing RAW block: exactcap→full length match=1 (200B→200;
  1000-block→200000); overcap(+100)→0. = S4.8.a source-exhausted path
  (return written iff written==capacity), raw needs no C7-style look-ahead.

## Verdicts

1. No block-count limit to 10000; decode time ~linear in output bytes. [MEASURED]
2. Naive concat of Apple comp bodies INVALID from block 2 (decode 0); raw concat
   always valid; comp-first+raw-tail valid; Apple-natural multi-comp valid to 270 blocks.
3. First-byte/literal accounting is the joint constraint, not recent-state or match
   content (SAME-pair proof). [MEASURED + INFERRED chain §1c]
4. rep_index + recent[4] fully functional across block joints, forged and natural.
5. Trailing bytes after ff (0..16+, any content) always ignored; first ff ends stream.
6. C7 live-confirmed both directions: comp-at-end-without-ff→0; raw-at-end-without-ff→OK-iff-exactcap.

## Unresolved

- U1: exact failing check for comp-at-offset>0 is C18 by inference only; no direct
  read of decoder internals (out of role scope). Discriminating follow-up: forged
  comp block at offset>0 with literal_count>0 and token stream NOT consuming
  literals[0] — predict accept; inverse (consuming) — predict 0.
- U2: whether a comp block with literal_count>0 at offset>0 can EVER be valid via
  concat (needs literal-stream surgery: drop literals[0], re-count) — not attempted.
- U3: 10000 all-comp VALID stream not built (would need ~1GB natural input at
  ~110KB/block or literal-surgery concat). Largest valid all-comp: 270 blocks/30MB.
- U4: decode-time linearity measured at 2 samples/size, noisy at small sizes; no
  worst-case (adversarial bitstream) timing attempted.
- U5: empty-bitstream + HUFFMAN-mode block (S3.2.c reject rule) not probed here.
