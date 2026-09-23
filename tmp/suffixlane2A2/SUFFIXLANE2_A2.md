# SUFFIXLANE2_A2 — nonzero-suffix odd-d, 3 cells

probe: Apple decoder black-box only. dlopen TARGET_DYLIB, compression_decode_buffer.
dylib: /usr/lib/libcompression.dylib (TARGET_DYLIB unset → default)
harness: sl2a2_harness.c + sl2a2_harness (this dir). no LZMESH impl linked.
builder: build_cells.py (RAW all, minimal 8-lane bitstream, lane0 1B + index 01 00 00 08)
cells: 3 ONLY. checkpoint after every cell. raw.log flushed incremental.

## cells

CELL d17:
 n_lits=17 d=17 L=20 sb=1 low3=0 sval=1 sym=0x08 token=0xf2 lit_run=16 len=0d
 decoded=37 bsoff=29 ftoff=34 blk=44 stream=45 sha stream 3f952e19dae1522f
 suffix_byte=0x01 index=01 00 00 08
 lits=00..10 match pos17 len20 overlap (20>17)
 expect exact: out[17..36]=00 01..10 00 01 02
 naiveA d+7=24 >17 → predict REJECT
 naiveB d-1=16 → predict ACCEPT shifted
 naiveC rev(suf,1)=1 dC=17 → same as exact (palindrome, no discrimination)

CELL d103-after103:
 n_lits=103 d=103 L=20 sb=3 low3=6 sval=5 sym=0x1e token=0xf2 lit_run=102 len=63
 decoded=123 bsoff=115 ftoff=120 blk=130 stream=131 sha 56fea13fb30c5173
 suffix_byte=0x05 index=01 00 00 08
 lits=00..66 match pos103 len20 non-overlap
 expect exact: out[103..122]=00..13
 naiveA 110>103 → REJECT
 naiveB 102 → ACCEPT shifted
 naiveC rev(5,3)=5 dC=103 → same (palindrome 101)

CELL d1000:
 n_lits=1000 d=1000 L=32 sb=6 low3=7 sval=61 sym=0x37 token=0xfe lit_run=999 len=ffe4030000
 decoded=1032 bsoff=1016 ftoff=1021 blk=1031 stream=1032 sha 29138b2b06fec797
 suffix_byte=0x3d index=01 00 00 08
 lits=i%256 match pos1000 len32 non-overlap
 expect exact: out[1000..1031]=00..1f
 naiveA 1007>1000 → REJECT
 naiveB 999 → ACCEPT shifted
 naiveC rev(61,6)=47 dC=888 → ACCEPT shifted (LSB vs MSB discriminates here)

## results (evidence lines)

E1 d17: src=45 dst_cap=4096 ret=37 ACCEPT. cmp exact MATCH. cmp naiveB DIFF char18. naiveC same as exact. out xxd 0000..0010 10 00 01..0e 0f10 000102.
E2 d103-after103: src=131 dst_cap=4096 ret=123 ACCEPT. cmp exact MATCH. cmp naiveB DIFF char104. naiveC same. out tail 606162..66 00..13.
E3 d1000: src=1032 dst_cap=8192 ret=1032 ACCEPT. cmp exact MATCH sha 9645e016a8fe53f7. cmp naiveB DIFF char1001. cmp naiveC DIFF char1001 (d888 ruled out). out tail e0..e7 00..1f.

verdict: 3/3 ACCEPT exact. naiveA (+7 bias-missing) ruled out (would REJECT). naiveB (-1) ruled out (output DIFF). naiveC (MSB-first) ruled out by d1000 (DIFF), non-discriminating on d17/d103 palindromes.

formula confirmed: distance=(8<<sb)+low3+8*suffix-7, suffix LSB-first lane i%8. C13 equality allowed (d==written accepted).

## files

- sl2a2_harness.c / sl2a2_harness
- build_cells.py / build.log
- cell-*.bin / *.expected.bin / *.naiveB* / *.naiveC* (where applicable) / *.out.bin
- raw.log (this run, flushed per cell)

## unresolved

- odd-d label vs d1000 even: ran d1000 as named. d1000 low3=7 odd suffix, d even. no d1001 cell (3 ONLY limit).
- lane>0 suffix assignment untested: all cells distance_count=1 → lane0 only. i%8 for i>=1 not probed.
- sb=0 nonzero-suffix impossible (0 bits): not applicable, min sb with sval!=0 is 1 (d17 covers).
- even-d nonzero-suffix beyond d1000: not probed (scope 3 cells).
- Huffman-mode distances: all cells RAW symbols + lane suffix. HUFFMAN symbol path not probed.
- two-build validation: host /usr/lib only. no second Apple build in scope.
