# SUFFIXLANE2_B — large-d xblock + rep xblock + HUFFMAN suffix (gap-close)
Style: terse fragments. Depth max.
Wall: clean-room. LZMESH reads: KICKOFF full; 03 full; 02 L1-1001; 10 L133-298 (read_file offset+limit only, no search). Sibling: CONSISTENCY*.md heads only. No other reads. Writes: tmp/suffixlane2B only. No commits.
Oracle: Apple decoder black-box only. Harness: tmp/suffixlane2B/dec_harness (C, dlopen TARGET_DYLIB if set else linked compression_decode_buffer, scratch NULL, algo 0xE05). Host macOS 27, cache-linked libcompression.
Method: hand-forged streams (raw prefix + compressed setup/probe). No Apple encoder use. Each cell: exact-cap decode, verdict + ret + lens + sha.

## (a) d>4096 cross-block — 3/3 ACCEPT-EXACT
Prefix: raw block len=d, bytes[0:32]=0x00..0x1F, rest 0x41. Probe: 1 tok new_dist len32 (tok 0x3E, mc30), dist RAW 1B, suffix from lane0.
- d8192: sym 0x57 sb10 suf0 | tok 3E | byte_region 2B | bitstream 6B (payload 2B zeros + idx 02 00 00 10, ib2) | blk dec32 fo17 bo11 tot27
- d65536: sym 0x6F sb13 suf0 | bitstream 6B same shape | blk dec32 fo17
- d1048576: sym 0x8F sb17 suf0 | bitstream 7B (payload 3B + idx 03 00 00 10) | blk dec32 fo18
Evidence:
- a_d8192: verdict=ACCEPT-EXACT ret=8224 cap=8224 srclen=8225 gotlen=8224 explen=8224 sha=a749d88347855007
- a_d65536: verdict=ACCEPT-EXACT ret=65568 cap=65568 srclen=65569 gotlen=65568 explen=65568 sha=584ccc0cd87bd373
- a_d1048576: verdict=ACCEPT-EXACT ret=1048608 cap=1048608 srclen=1048610 gotlen=1048608 explen=1048608 sha=9fcb42e0c22c3146
Claim: distances 8192/65536/1048576 resolve cross-block exact. Suffix-lane (10/13/17 zero bits, lane0) accepted. C6/C7/C13 pass.

## (b) rep1/2/3 cross-block — 3/3 ACCEPT-EXACT
Prefix raw 8192 same pattern. Setup block: N new dists (8192,2,3,4..), each tok 0x3E len32, dists RAW, suffix lane0 10b0. Probe: 1 tok rep_slot len32 escape (extra 23), lit0, distc0, empty bitstream.
- rep1: setup N2 syms 57 01 dec64 fo19 | probe tok 0x0F len 17 dec32 fo11
- rep2: setup N3 syms 57 01 02 dec96 fo21 | probe tok 0x17
- rep3: setup N4 syms 57 01 02 03 dec128 fo23 | probe tok 0x1F
- Probe sources: 64/96/128 (all in raw prefix, across setup block). Probe exp 32x 0x41.
Evidence:
- b_rep1: verdict=ACCEPT-EXACT ret=8288 cap=8288 srclen=8248 sha=23406af244720407 src=64
- b_rep2: verdict=ACCEPT-EXACT ret=8320 cap=8320 srclen=8250 sha=aca68b8a2f5e5302 src=96
- b_rep3: verdict=ACCEPT-EXACT ret=8352 cap=8352 srclen=8252 sha=b138d5ad5b51a117 src=128
Claim: rep1/2/3 persist + resolve cross-block exact, incl across intermediate compressed block. MTF depth confirmed to slot3.

## (c) HUFFMAN-mode distances + suffix — 6/6 ACCEPT-EXACT
Structure: raw prefix len=d (same pattern), probe 1 tok new_dist len64 (tok 0x3F, extra 31, mc62), lit0 lenc1 distc1 HUFFMAN (flags 0x0400). Byte_region 2B (3F 1F). Bitstream: 1 HUFFMAN hdr (meta [1,1,0x9], bitmap 1<<g), packed 8x1b round-robin, main 1x1b lane0, suffix sb bits lane0. Lanes [10/11,1x7], ib4, idx5.
Tables: g10 syms 80/87 (D8192->87 suf0, D8193->80 suf1); g13 104/111 (65536->111 suf0, 65537->104 suf1); g17 136/143 (1M->143 suf0, 1M+1->136 suf1). Suffix 0 vs 1 discriminates naive-zero.
Evidence:
- c_huff_d8192: verdict=ACCEPT-EXACT ret=8256 cap=8256 srclen=8241 gotlen=8256 explen=8256 sha=81c2bf1d53b483f1 sym=0x57 g10 sb10 suf0 lanes=[10,1,1,1,1,1,1,1] ib4
- c_huff_d65536: verdict=ACCEPT-EXACT ret=65600 cap=65600 srclen=65585 sha=a850b180c5c81dae sym=0x6F g13 sb13 suf0 lanes=[10,1x7] ib4
- c_huff_d1048576: verdict=ACCEPT-EXACT ret=1048640 cap=1048640 srclen=1048626 sha=e9179b8e95a9396b sym=0x8F g17 sb17 suf0 lanes=[11,1x7] ib4
- c_huff_d8193: verdict=ACCEPT-EXACT ret=8257 cap=8257 srclen=8242 sha=4471dd6d2a8e975b sym=0x50 g10 sb10 suf1 lanes=[10,1x7] ib4
- c_huff_d65537: verdict=ACCEPT-EXACT ret=65601 cap=65601 srclen=65586 sha=33b7492b75486012 sym=0x68 g13 sb13 suf1 lanes=[10,1x7] ib4
- c_huff_d1048577: verdict=ACCEPT-EXACT ret=1048641 cap=1048641 srclen=1048627 sha=ef59f516491ecd61 sym=0x88 g17 sb17 suf1 lanes=[11,1x7] ib4
Claim: HUFFMAN-coded distance symbols + lane0 suffix (10/13/17b, 0 and 1) decode exact. Suffix-lane (separate pass, i%8) confirmed vs naive-zero (suf1 cells would mismatch if zero). Header/packed/main/suffix lane layout as spec.

## Checkpoints
- CK1 (a1-2): raw.log flushed.
- CK2 (a3+b1): raw.log flushed.
- CK3 (b2-3): raw.log + SUFFIXLANE2_B.md (a+b) flushed.
- CK4 (c1-2): raw.log flushed.
- CK5 (c3-4): raw.log flushed.
- CK6 (c5-6): raw.log + raw_c.log + this file flushed.

## Unresolved
- None. 12/12 exact. Open: multi-distance HUFFMAN lane wrap (9+ dists, suffix lanes 0..7,0) not probed; zero-bit suffix with HUFFMAN (sb0, no lane) not isolated; ib2/3/14-23 tails not hit (ib4 only here).
