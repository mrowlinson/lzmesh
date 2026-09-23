# LEVELS — selector/level behavior depth (live host codec)

Scope: own C harness + scripts in this dir only. No sibling lists assumed. R3.38 re-derived first.
Host: Darwin 27.0.0 ARM64, Xcode clang 21.0.0. Corpus: own deterministic gen (gen_corpora.c).
Tags: [MEASURED]/[APPLE-DOC]/[INFERRED+chain]. Part A treated UNPROVEN; consistency noted, not assumed.

## 0. Selector re-derivation 0xE00-0xE0F [MEASURED]

Probe: 65536B text, empty, 1B. Encode + scratch + self-decode + decode-as-E05.
Build: probe_selectors.c.

| sel | 64k-text enc | enc_nz | dec_scratch | enc_scratch | dec_self | dec_as_E05 | empty enc | 1B enc |
|---|---|---|---|---|---|---|---|---|
| 0xE00 | 37496 | 1 | 65536 | 323468 | 1 | 1 | 1 (`ff`) | 7 (`00 01 00 00 00 41 ff`) |
| 0xE01 | 7594 | 1 | 65536 | 1372044 | 1 | 1 | 1 (`ff`) | 7 (same) |
| 0xE02 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0xE03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0xE04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0xE05 | 3727 | 1 | 65536 | 1388428 | 1 | 1 | 1 (`ff`) | 7 (same) |
| 0xE06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0xE07 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0xE08 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0xE09 | 3727 | 1 | 65536 | 8728460 | 1 | 1 | 1 (`ff`) | 7 (same) |
| 0xE0A | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0xE0B | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0xE0C | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0xE0D | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0xE0E | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0xE0F | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Note: 64k-text here = probe_selectors.c fill_text (diff gen from corpora/text_64k.bin; sizes differ 3727 vs 5668). Acceptance set same.
Verdict: accepted = {E00,E01,E05,E09} only. 4/16. Rejected scratch 0/0. Empty/1B same set. [MEASURED]
APPLE-DOC: compression.h names only COMPRESSION_LZMESH=0xE05, buffer API only, macOS/iOS 27.0+. Others unnamed. [APPLE-DOC]
Decode scratch 65536 for all 4 accepted; encode scratch distinct: 323468/1372044/1388428/8728460. [MEASURED]

## 1. Ratio monotonicity [MEASURED]

Harness: enc_all.c. 15 files (text/binary/random x 4k/16k/64k/256k/1m) + 10 extra. Determinism: 3 runs identical (binary_1m/period64/repblk8k/text_1m checked). Roundtrip self-decode 100/100 ok.

### 1a. Text — strictly E00>E01>E05>=E09 at all 5 sizes

| corpus | n | E00 | E01 | E05 | E09 | r00 | r01 | r05 | r09 |
|---|---|---|---|---|---|---|---|---|
| text_4k | 4096 | 2403 | 1021 | 833 | 833 | 0.5867 | 0.2493 | 0.2034 | 0.2034 |
| text_16k | 16384 | 9400 | 3009 | 1947 | 1945 | 0.5737 | 0.1837 | 0.1188 | 0.1187 |
| text_64k | 65536 | 37519 | 10470 | 5668 | 5666 | 0.5725 | 0.1598 | 0.0865 | 0.0865 |
| text_256k | 262144 | 149633 | 39417 | 19064 | 18816 | 0.5708 | 0.1504 | 0.0727 | 0.0718 |
| text_1m | 1048576 | 598151 | 156199 | 63957 | 63453 | 0.5704 | 0.1490 | 0.0610 | 0.0605 |

E05-E09 delta: 0,2,2,248,504 (E09 <= E05, strictly better at >=16k). [MEASURED]

### 1b. Binary — E00>E01>E05>=E09 at 4/5; fails at 1m

| corpus | n | E00 | E01 | E05 | E09 | r00 | r01 | r05 | r09 |
|---|---|---|---|---|---|---|---|---|
| binary_4k | 4096 | 2383 | 1120 | 915 | 915 | 0.5818 | 0.2734 | 0.2234 | 0.2234 |
| binary_16k | 16384 | 9281 | 3412 | 2547 | 2547 | 0.5665 | 0.2083 | 0.1555 | 0.1555 |
| binary_64k | 65536 | 37107 | 10076 | 6656 | 6656 | 0.5662 | 0.1537 | 0.1016 | 0.1016 |
| binary_256k | 262144 | 148359 | 35471 | 22395 | 22395 | 0.5659 | 0.1353 | 0.0854 | 0.0854 |
| binary_1m | 1048576 | 592726 | 137940 | 84196 | 84200 | 0.5653 | 0.1316 | 0.08030 | 0.08030 |

binary_1m E09 = E05+4 (84200 vs 84196). Stable 3/3 runs. Mono fails here. [MEASURED]

### 1c. Random (incompressible) — all tie at n+6, 5/5

| corpus | n | E00=E01=E05=E09 | ratio |
|---|---|---|---|
| random_4k | 4096 | 4102 | 1.0015 |
| random_16k | 16384 | 16390 | 1.0004 |
| random_64k | 65536 | 65542 | 1.0001 |
| random_256k | 262144 | 262150 | 1.00002 |
| random_1m | 1048576 | 1048582 | 1.000006 |

Byte-identical across 4 sels at all 5 sizes (cmp same). 1 stored block + ff. [MEASURED]

### 1d. Periodic/repeat/zeros — no monotonic order

| corpus 64k (zeros 4k) | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| period1 (A*64k) | 79 | 27 | 27 | 27 |
| period2 | 8343 | 29 | 29 | 29 |
| period4 | 16538 | 32 | 32 | 32 |
| period8 | 24730 | 36 | 36 | 36 |
| period16 | 32925 | 49 | 49 | 49 |
| period64 (capped26) | 38815 | 67 | 722 | 722 |
| period256 (0..255) | 65542 (=n+6 stored) | 289 | 289 | 289 |
| repblk1k (1k rand x64) | 64524 | 1064 | 1062 | 1062 |
| repblk8ktext (8k text x8) | 37521 | 1732 | 1252 | 1267 (=E05+15) |
| zeros_4k | 27 | 27 | 27 | 27 (bytes differ E00 vs others, see §3) |

Anomalies stable 3/3: period64 E01 67 vs E05 722 (10.8x); repblk8k E09=E05+15. [MEASURED]

Verdict §1: strict E00>E01>E05>=E09 holds for text 5/5, binary 4/5; ties for random 5/5; FAILS for periodic/low-entropy (inversions §4). Not universal. [MEASURED]

## 2. Grammar invariance [MEASURED]

### 2a. Block walk 100/100 pass

Tool: walk.c. Hypothesis grammar: 00 stored (5+u32le), 01 comp (sB+10, sA/sB u16le at 5/7), FF end, 02-FE reject.
Corpus: 25 files x 4 sels = 100 streams.

- walk_ok 100/100, sum_ok (sum dec == in_n) 100/100, terminator on final byte 100/100, stored payload byte-identical 100/100 (walk fails on mismatch; 0 fails). [MEASURED]
- 184 comp blocks total: all satisfy sA>=9, sA<=sB, sB<ds, sB+10<remaining (184/184). [MEASURED]
- Random 20/20: 1 stored + ff, n+6. period256.E00: 1 stored + ff (only E00 stored among periodics). All other text/binary/periodic: 0 stored, all comp. [MEASURED]

Block counts (ncomp; nstored 0 unless noted):

| corpus | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| text_4k/16k/64k/256k/1m | 1/1/3/6/19 | 1/1/2/3/9 | 1/1/1/2/4 | 1/1/1/2/4 |
| binary_4k/16k/64k/256k/1m | 1/1/3/6/19 | 1/1/2/3/8 | 1/1/1/2/5 | 1/1/1/2/5 |
| random all | 1 stored | 1 stored | 1 stored | 1 stored |
| period1/2/4/8/16/64 | E00 3 each; E01/E05/E09 1 each | — | — | — |
| period256 | 1 stored | 1 | 1 | 1 |
| repblk1k/repblk8k | 3/3 | 1/1 | 1/1 | 1/1 |
| zeros_4k | 1 | 1 | 1 | 1 |

Higher level => fewer blocks (better ratio => more raw per encoded-budget). E05/E09 block counts identical on all 25 files. [MEASURED]

E00 text_1m block ds: 16385,32768,62448x16,255 (sum 1048576). 62448=0xF3F0 steady state; first 2 smaller; last 255 remainder. sA 15 (bytereg 6) x18, 11 (bytereg 2) x1. sB/ds ~0.57. [MEASURED]

### 2b. Footer 10B at sB — same container, level-specific values [MEASURED raw; layout INFERRED]

Raw: 10B at pos+sB, read as 5x u16le f0..f4. 184 blocks. All f0 (first u16le) high nibble 0 (max 1170=0x0492). Values observed for f0: {0,9,10,74,144,520,1168,1170} only. [MEASURED]

Counts per level (f0 histogram):

- E00 (85 blocks): 79x10, 4x9, 2x74. [MEASURED]
- E01 (41): 30x1170, 6x520, 2x9, 2x1168, 1x0. [MEASURED]
- E05 (29): 19x1170, 5x520, 2x9, 1x144, 1x1168, 1x0. [MEASURED]
- E09 (29): same as E05 exactly. [MEASURED]

E00 dominant pattern: `10 1 5 ds 0` (79/85). Variants: `9 1 5 ds 0` (4/85: period1 x3 + zeros x1, single-symbol), `74 1 1 255 0` (2/85: text_1m + binary_1m final 255B blocks). All E00 have f1=1,f4=0. f3==ds except? f3==ds in all 85 (f3 62448/32768/16385/16383/4096/25647/16384/255/1? zeros f3=4096, period1 f3=16385/32768/16383). bytereg 6 when f0=10 (1+5), 6 when f0=9 (1+5), 2 when f0=74 (1+1). [MEASURED]

INFERRED chain (Part A layout: f0=flags(modes 3b x4 + reserved 4b), f1..f4=token/length/literal/distance counts; S3.2 byte-region cursor RAW/REPEAT): E00 f0=10 decodes modes 2,1,0,0 (lit HUFFMAN, tok REPEAT, len RAW, dist RAW); f0=9 modes 1,1,0,0 (lit REPEAT for single-symbol); f0=74 modes 2,1,1,0. f1=1,f4=0,f3=ds,f2=5/1 + bytereg 6/2 exactly matches cursor math (1+5=6,1+1=2). Consistent, not proven. Strength: strong (85/85 fit, 2 independent byte counts). [INFERRED+chain]

E01/E05/E09: f0=1170 dominates (30/41,19/29,19/29). 1170=bits 10,7,4,1 => IF flags layout, modes 2,2,2,2 (all HUFFMAN). f0=520=bits 9,5,3? 520=512+8=2^9+2^3 => modes? consistent with mixed RAW/HUFFMAN on tiny period blocks. f0=0 all RAW (period64.E01, repblk.E05/E09 small?). f0=144=2^7+2^4 (period64.E05). [MEASURED raw + INFERRED layout same chain, moderate]

Text_64k examples: E00 3 blocks all `10 1 5 ds 0` (ds 16385/32768/16383, bytereg 6, bitreg 9372/18697/9374); E05 1 block `1170 3331 2035 1587 747` (bytereg 0, bitreg 5648). Period64: E01 `0 3 8 26 3` (bytereg 40, bitreg 7); E05 `144 2047 2048 26 2` (bytereg 28, bitreg 674; 2047 vs 3 tokens). [MEASURED]

Verdict §2a/2b: tag/offset/footer container identical across levels (100/100 walk, 184/184 constraints, 10B footer at sB, f0 high-nibble 0 always). Values level-specific (E00 f1=1,f4=0 always; E01/05/09 varied). Single-decoder compatible. [MEASURED for container; INFERRED for count/mode semantics]

### 2c. Cross-decode 4x4 = all 1s [MEASURED]

Tool: xdecode.c. 10 corpora (text_4k/64k/1m, binary_64k, random_64k, period1/64/256_64k, repblk1k, zeros_4k). Encode row x decode col, 1=byte-identical roundtrip (d==n + memcmp).

All 10 tables identical:

| enc\\dec | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| E00 | 1 | 1 | 1 | 1 |
| E01 | 1 | 1 | 1 | 1 |
| E05 | 1 | 1 | 1 | 1 |
| E09 | 1 | 1 | 1 | 1 |

160/160 pass. Sizes per row e.g. text_64k 37519/10470/5668/5666; period64 38815/67/722/722; zeros 27/27/27/27. [MEASURED]

Rejected decode sels (0xE02,E03,E04,E06,E0A,E0F) on E05 stream: 0/60 (all return 0, all 10 corpora). Decode validates membership, not transparent. [MEASURED]
Foreign decode on E05 stream: LZ4 0/10, LZFSE 0/10, LZBITMAP 0/10, LZRAVEN 0/10; ZLIB non-zero 3/10 (text_4k 828B vs 4096 true; text_1m 46041B vs 1048576; zeros_4k 22B vs 4096), 0 on other 7. ZLIB false-accepts some LZMESH (lengths wrong, content unchecked here). [MEASURED]

Byte-identity: random 5/5 identical across 4 sels; period1 E01==E05; zeros all 27B but E00 bytes differ (see §3); text_4k E05 vs E09 both 833B but bytes differ. [MEASURED]

Verdict §2c: no level field; one decoder handles all 4; selector validated as set, not per-stream. Grammar invariant. [INFERRED from 160/160 + 0/60; strong]

## 3. Level-0 character: literals-only? [MEASURED + INFERRED]

### 3a. Repblk vs random — E00 gain ~0-1.8%, E01/E05 ~98% [MEASURED]

Tool: matchgain2.c. 1k-rand-block repeated to nn vs pure random nn.

| nn | rand_E00 | rep_E00 | gain00 | rand_E01 | rep_E01 | gain01 | rand_E05 | rep_E05 | gain05 |
|---|---|---|---|---|---|---|---|---|---|
| 4096 | 4102 | 4102 | 0 | 4102 | 1064 | 3038 | 4102 | 1064 | 3038 |
| 16384 | 16390 | 16118 | 272 | 16390 | 1064 | 15326 | 16390 | 1064 | 15326 |
| 65536 | 65542 | 64590 | 952 | 65542 | 1064 | 64478 | 65542 | 1064 | 64478 |
| 262144 | 262150 | 257239 | 4911 | 262150 | 1064 | 261086 | 262150 | 1064 | 261086 |

E00 gain fraction of E01: 0%,1.8%,1.5%,1.9%. rep_E01/E05 constant 1064B at all sizes (perfect match chain); rep_E00 grows linearly (ratio ~0.98). [MEASURED]
Corpora check: repblk1k_64k E00 64524 vs random_64k 65542 (gain 1018); repblk8ktext E00 37521 vs text_64k 37519 (+2, zero gain from 8x repetition) while E01 1732 vs 10470 (gain 8738), E05 1252 vs 5668 (gain 4416). [MEASURED]

### 3b. Zeros 4k 27B all — different structure [MEASURED]

xxd: E00 `01 00 10 00 00 10 00 10 00 00 c0 ff fc 0f 00 00 09 00 01 00 05 00 00 10 00 00 ff`; E01/E05/E09 identical `01 ... 00 07 ff f6 0f 00 00 09 00 01 00 05 00 01 00 00 00 ff`.
Footer f3 (IF literal count): E00 4096 vs E01 1. ds 4096 both. E00 4096 literals (REPEAT `00`); E01 1 literal + match len 4095. Same size, different grammar usage. [MEASURED raw; INFERRED semantics same chain as §2b]
Period256_64k: E00 65542 stored (no gain) vs E01/E05/E09 289B. E00 cannot exploit period-256 (alphabet 256); higher can via matches. [MEASURED]

### 3c. Entropy without matches — E00 does Huffman/REPEAT [MEASURED]

- zeros_16k: all 27B (E00 compresses single-symbol perfectly). [MEASURED]
- 2-symbol random 16k (A/B 50/50): E00 2099 vs E01 2964 vs E05 2910 vs E09 2912. E00 beats higher by ~800B (0.128 vs 0.177). Higher levels hurt (spurious-match overhead). [MEASURED]
- Alphabet sweep 64k random over A symbols (alphabet_sweep.c):

| A | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| 2 | 8343 | 11577 | 12071 | 12018 |
| 4 | 16538 | 19681 | 20112 | 20064 |
| 8 | 24730 | 26260 | 30350 | 29915 |
| 16 | 32925 | 33162 | 38075 | 37968 |
| 32 | 41118 | 41138 | 42720 | 42721 |
| 64 | 49313 | 49313 | 49764 | 49764 |
| 128 | 57529 | 57529 | 57529 | 57529 |
| 256 | 65542 | 65542 | 65542 | 65542 |

Order inverted: E00<E01<E09<=E05 for A=2..64 (E00 best, E05 worst). Tie at 128/256. Printable subset same (A=2: 8343/11598/11422/11418). [MEASURED]

### 3d. Append-gain L=9 step — E00 0, others 7-10 [MEASURED]

Tool: append_gain2.c. Prefix 8k text + suffix L (random-letters vs copy-prefix). Gain=rand-match.

| L | g00 | g01 | g05 | g09 |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | -1 | 0 | 0 |
| 4 | 0 | 0 | 1 | 0 |
| 8 | 1 | 1 | 3 | 4 |
| 9 | 0 | 7 | 10 | 7 |
| 10 | 1 | 8 | 11 | 8 |
| 16 | 1 | 14 | 15 | 13 |
| 32 | 4 | 20 | 23 | 22 |
| 64 | 5 | 42 | 39 | 41 |
| 128 | 14 | 86 | 85 | 86 |
| 256 | 30 | 172 | 177 | 178 |
| 512 | 62 | 345 | 352 | 354 |
| 1024 | 135 | 677 | 708 | 709 |
| 2048 | 241 | 1319 | 1396 | 1396 |

At L<=8 all ~0-4 (entropy noise). At L=9 E01/E05/E09 jump +6/+7/+3, E00 stays 0. Match-specific gain (g01-g00): 7,7,13,16,37,72,142,283,542,1078 (~0.52-0.56/B for L>=64; E00 entropy-only ~0.12/B). [MEASURED]
Length sweep in random base (matchgain2.c, D=8192): L<=32 all 16390 gain 0 (block stays stored); L=64 E01/E05/E09 16382 gain 8, E00 0; L=4096 E01/E05/E09 12354 gain 4036, E00 0. Threshold = raw-vs-comp block flip, not min-match. Distance sweep L=512 D=512..14000: E00 16390 always (0 gain); E01/E05/E09 15916..15938 (~470 gain, flat, E01==E05==E09 per D). [MEASURED]

Verdict §3: E00 = no match finding, literals + entropy coding only. Evidence: rep gain 0-1.8% vs 98%; f1=1,f4=0 85/85; zeros 4096 lits vs 1 lit+match; L=9 step absent (0 vs 7-10); period256 stored. Small E00 gains (241/2048=0.12/B, 952/64k) = Huffman distribution effect, not matches. [INFERRED strong; chain = §3a+§3b+§3d+§2b footers]

## 4. Level 1 vs 5 vs 9: match-finding [MEASURED]

### 4a. Text/binary: E05 beats E01 ~2x; E09 ~= E05 [MEASURED]

text_64k 10470->5668 (46% smaller); text_1m 156199->63957 (59%); binary_64k 10076->6656 (34%); binary_1m 137940->84196 (39%). E09-E05: text 0/-2/-2/-248/-504; binary 0/0/0/0/+4. E09 usually tie/slightly better, 2 regressions (+4,+15). [MEASURED §1]

### 4b. Periodic capped26: E01 beats E05 10x for P>=63 [MEASURED]

Tool: period_sweep.c. 64k, byte='A'+(i%P)%26.

| P | E00 | E01 | E05 | E09 |
|---|---|---|---|---|
| 1 | 79 | 27 | 27 | 27 |
| 2..23 | 8343..37916 | 29..56 | 29..56 (==E01) | ==E05 |
| 31/32/33 | 38210/38047/38143 | 64/64/64 | 62/62/63 (E05 wins 1-2) | ==E05 |
| 48 | 39078 | 65 | 65 | 65 |
| 63 | 38782 | 67 | 734 | 734 |
| 64 | 38815 | 67 | 722 | 722 |
| 65 | 38849 | 67 | 714 | 714 |
| 96 | 39071 | 67 | 511 | 511 |
| 128 | 39199 | 67 | 402 | 402 |
| 200 | 39157 | 67 | 288 | 288 |
| 256 | 39198 | 67 | 241 | 241 |
| 512 | 39199 | 75 | 358 | 358 |
| 1024 | 39199 | 75 | 222 | 222 |
| 4096 | 39226 | 76 | 120 | 120 |

Byteval variant (byte=i%P): E01==E05==E09 for all P except P1000 (305 vs 458, E01 wins). No capped26 anomaly. [MEASURED]
P64 size sweep (capped26): E01 67B constant at 1k..256k (67,67,67,67,67,67,67,67,67); E05 91,100,120,160,241,402,722,1363,2681 (grows); E00 linear 653..154949 (ratio ~0.59). E01 perfect long-match chain; E05 fragments (2047 vs 3 tokens §2b). [MEASURED]

### 4c. Low-entropy random: E01 beats E05 (see §3c table). E09 between [MEASURED]

A=2: E01 11577 vs E05 12071 (-494); A=8: 26260 vs 30350 (-4090); A=16: 33162 vs 38075 (-4913). E09 slightly better than E05 (12018 vs 12071; 29915 vs 30350) but worse than E01. Higher-level match overhead hurts when matches spurious. [MEASURED]

### 4d. Isolated-match gain: E05/E09 ~= E01 +0-77B [MEASURED]

append_gain2 §3d: L=2048 E01 1319 vs E05/E09 1396 (+77); L=1024 677 vs 708/709 (+31); L=512 345 vs 352/354 (+7/9); L<=128 within ±3. Small-L E09 slightly worse than E05 (L=9: 7 vs 10). Distance sweep L=512: E01==E05==E09 per D (8/8). [MEASURED]

Verdict §4: L1/L5/L9 all find matches (L=9 step 7-10, distance-flat to 14k, rep constant 1064B). L5 usually beats L1 on match-rich (~2x text), loses badly on specific periodic/low-entropy (67 vs 722, -4kB alpha). L9 ~= L5 (block counts identical 29/29, sizes within ±0.8%, usually -0-500B, 2 cases +4/+15). No universal ordering. [MEASURED]

## 5. Open / unresolved

1. Period64-capped26 mechanism: why E01 constant 67B vs E05 growing to 2681B? Token counts 3 vs 2047 measured, but parser rule causing fragmentation unknown. Byteval same P no anomaly. Needs targeted parser probes (hash-chain length? lazy penalty?).
2. E09 regressions: binary_1m +4B, repblk8ktext +15B vs E05. Deterministic 3/3. Within noise or systematic (larger hash => different collisions)? Needs hash-size sweep (input-size steps per Part A OF-08 hypothesis — UNPROVEN, not tested here).
3. E00 residual gains: 241B/2048 (0.12/B), 952B/64k rep, 272B/16k rep. Attributed to Huffman distribution (INFERRED). Not proven no hidden 2B-match path (L1 hypothesized rep0-2B check per Part A — UNPROVEN). Needs 2B-repeat isolated test with alphabet control.
4. Footer layout: f0..f4 = flags+4 counts fits 184/184 (modes 0/1/2 only, counts <=ds, bytereg math 6/2, reserved nibble 0). Still INFERRED; no direct proof f1=token_count etc. Needs single-substream mutation tests (out of scope levels).
5. ZLIB false-accept 3/10 (828/46041/22B). Content garbage vs prefix? Not checked. Cross-codec hazard noted, not characterized per level (only E05 streams tested foreign).
6. E00 block sizes 16385/32768/62448/255: budget-doubling consistent (INFERRED) but rule constants (0x4000/0xF3F0 per Part A — UNPROVEN) not derived here. E01/E05/E09 budgets differ (fewer blocks) — no rule derived.
7. Scratch: enc 323k/1372k/1388k/8728k measured; mapping to hash_bits 18/21 (Part A — UNPROVEN) not tested. Needs input-size sweep for steps.
8. Min-match for rep vs fresh distance: L=9 step measured for fresh (append_gain2). Rep-slot min (hypothesized 2 per Part A — UNPROVEN) not isolated. Needs rep-chain test.

## 6. Artifacts in this dir

gen_corpora.c, probe_selectors.c, enc_all.c (+ratios.csv, enc/*.lzmesh 100 files), walk.c (+walkout/*.walk 100, walk_summary.txt), xdecode.c (+xdecode.txt), period_sweep.c (+period_sweep.txt), matchgain2.c (+matchgain2.txt), alphabet_sweep.c (+alphabet.txt), minmatch.c (+minmatch.txt), append_gain.c (+append_gain.txt), append_gain2.c (+append_gain2.txt). All built with xcrun clang -O2 -lcompression, run on host. No other reads.
