# GAP-08 PREDICTIONS — distance-representation edges L1+L2 (commit BEFORE probes)
Style: terse fragments. 70 cells. Pred BEFORE meas. No Apple contact yet.
Base spec: S2/S3/S4 Part A lines 1-1001. C13: d==0 or d>written => reject. C19: dist consumed.
Lane rule (pred): suffix i from lane i mod 8, LSB-first, bitpos carries, wrap concatenates.
Errcode pred: REJECT=>0 only, ACCEPT=>decoded_size only. No other codes. Census all cells.

## Forge templates (V2: C6-legal distinct window)
T-DISTINCT (A/B09/C17/E01/F01): small distinct window + long all-A prefix (C6 holds).
- lit=[41]+[01..64] (101 bytes: first 41, then 01..64). lit_count=101.
- tokA=0x07 (lit0 rep0 len_esc), lenA=[FF 63 07 00 00] (1891, match 1900 d=1). out0..1900 all-41 (1901).
- tokB=0xC0 (lit_esc rep0 len0), lenB=[61] (97, lit_run 100). out1901..2000=01..64, out2001=64, out2002=64.
- prefix len 2003. test toks dc x 0x20. tok_count=2+dc, len_count=6, dist_count=dc.
- ds=2003+2*dc. flags RAW. byte_region=101+(2+dc)+6+dc=109+2*dc. footer~124+2*dc+payload <<ds, C6 holds.
- tail: d>=2 non-overlap out[b]=out[b-d]. Prefix map: 0..1900=41, 1901+i=i (01..64), 2001=64,2002=64.

T-ALLA (B10+,C24+,E02+,F02+,D*): all-A.
- lit=[41], tok0=0x07 (lit0 rep0 len_esc), len_bytes=[FF C7 07 00 00] (1991, match 2000 d=1).
- prefix len 2001 all-41. test toks dc x 0x20. tok_count=1+dc, lit_count=1, len_count=5, dist_count=dc.
- ds=2001+2*dc. flags RAW (D: HUFFMAN, see). bytes pred: all-41 len ds.

T-L2 (G/H/I/J/K/L): huge all-A.
- lit=[41], tok0 rep0 long L=d-1 (0x07 + FF + u32le(L-9)), tok1 new len2 (0x20).
- tok_count=2, lit_count=1, len_count=5, dist_count=1 (unless noted). ds=d+2 (legal) or d+1/small (illegal).
- bytes pred ACCEPT: all-41 len ds. REJECT: ret 0.
- dist formula: d=(8<<sb)+low+8*suf-7. sym=(sb<<3)|low.

## L1-A lane1..7 dc2..8 DISTINCT V2 (7)
A02 dc2 d=[9,17]: sym 08/08, sb1/1, suf 0/1, lanes 0:1b(0) 1:1b(1). ds=2007.
 pred ACCEPT 2007. tail 5E 5F 58 59. t0 src1994/1995=5E/5F (lit94/95), t1 src1988/1989=58/59.
A03 dc3 d=[9,17,10]: sym 08/08/09, suf 0/1/0. ds=2009.
 pred ACCEPT 2009. tail 5E 5F 58 59 61 62. t2 src1997/1998=61/62.
A04 dc4 +d18 sym09 suf1. ds=2011. pred ACCEPT 2011. tail +5B 5C. t3 src1991/1992.
A05 dc5 +d11 sym0A suf0. ds=2013. pred ACCEPT 2013. tail +64 64. t4 src2000/2001=64/64.
A06 dc6 +d19 sym0A suf1. ds=2015. pred ACCEPT 2015. tail +5E 5F. t5 src1994/1995.
A07 dc7 +d12 sym0B suf0. ds=2017. pred ACCEPT 2017. tail +5E 5F. t6 src2003/2004=tail0.
A08 dc8 +d20 sym0B suf1. ds=2019. pred ACCEPT 2019. tail +61 62. t7 src1997/1998.

## L1-B wrap dc9..16 (8: B09 DISTINCT, B10..16 ALLA)
B09 dc9 d=[9,17,10,18,11,19,12,20,13]: syms 08/08/09/09/0A/0A/0B/0B/0C. sb all 1.
 suf=[0,1,0,1,0,1,0,1,0]. lanes: 0:[i0+i8]=2b(0,0) 1..7 1b. wrap lane0 concat.
 T-DISTINCT V2 ds=2021. pred ACCEPT 2021. full tail V2:
  5E 5F | 58 59 | 61 62 | 5B 5C | 64 64 | 5E 5F | 5E 5F | 61 62 | 59 61.
  t8 (13,2019) src 2006/2007=59/61 V2. wrap proof: t8 bytes 59 61 iff lane0 second read.
B10 dc10 ALLA d=alt 9/17 x5. ds=2021. pred ACCEPT 2021 all-41. lanes 0:2b 1:2b 2..7:1b.
B11 dc11 ALLA alt 9/17. ds=2023. pred ACCEPT 2023 all-41. lanes 0..2:2b rest 1b.
B12 dc12 ALLA. ds=2025. pred ACCEPT 2025. lanes 0..3:2b.
B13 dc13 ALLA. ds=2027. pred ACCEPT 2027. lanes 0..4:2b.
B14 dc14 ALLA. ds=2029. pred ACCEPT 2029. lanes 0..5:2b.
B15 dc15 ALLA. ds=2031. pred ACCEPT 2031. lanes 0..6:2b.
B16 dc16 ALLA. ds=2033. pred ACCEPT 2033. lanes 0..7:2b (full 2nd round).

## L1-C multi-wrap (7: C17 DISTINCT, rest ALLA)
C17 dc17 d=[9,17,10,18,11,19,12,20,13,21,14,22,15,23,16,24,9]:
 syms 08/08/09/09/0A/0A/0B/0B/0C/0C/0D/0D/0E/0E/0F/0F/08. sb1 all.
 suf=[0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0]. lanes 0:3b (i0,i8,i16) 1..7:2b.
 T-DISTINCT V2 ds=2037. pred ACCEPT 2037. tails i0..i16 V2:
  5E 5F|58 59|61 62|5B 5C|64 64|5E 5F|5E 5F|61 62|59 61|64 64|5B 5C|5E 5F|64 5E|59 61|5E 5F|5B 5C|5F 64.
  last (9,2035) src 2026/2027=5F/64 V2. 3rd use lane0 proof.
C24 dc24 ALLA alt 9/17. ds=2049. pred ACCEPT 2049. lanes 0..7:3b.
C25 dc25 ALLA. ds=2051. pred ACCEPT 2051. lanes 0:4b 1..7:3b.
C32 dc32 ALLA. ds=2065. pred ACCEPT 2065. lanes all 4b.
C33 dc33 ALLA. ds=2067. pred ACCEPT 2067. lane0 5b rest 4b.
C40 dc40 ALLA. ds=2081. pred ACCEPT 2081. lanes all 5b.
C46 dc46 ALLA. ds=2093. pred ACCEPT 2093. lanes 0..5:6b 6..7:5b.

## L1-D sb0-HUFFMAN (5, ALLA base + HUFFMAN modes)
D01 dc1 d=[1] sb0 sym00. modes: lit HUFFMAN, tok HUFFMAN, len RAW, dist RAW.
 HUFF headers valid Kraft (2-sym min: len1+len1). bitstream: headers + no suffix bits.
 ds=2003. pred ACCEPT 2003 all-41. suf pass 0 bits, lane pos irrelevant.
D02 dc2 d=[1,8] sb0/0 sym00/07. modes: all HUFFMAN except dist RAW? lit/tok/len HUFFMAN.
 ds=2005. pred ACCEPT 2005 all-41.
D03 dc3 d=[1,2,3] sb0. modes: dist HUFFMAN (table w/ syms 00/01/02 + filler for Kraft),
 others RAW. HUFF dist syms from lanes, suf 0 bits. ds=2007. pred ACCEPT 2007.
D04 dc4 d=[8,7,6,5] sb0. modes: all HUFFMAN (4 headers). ds=2009. pred ACCEPT 2009.
D05 dc5 d=[1,1,1,1,1] sb0 repeat shape but HUFFMAN-forced (not REPEAT). ds=2011.
 pred ACCEPT 2011. proves HUFFMAN+sb0 no lane read.

## L1-E U-sb3 (5: E01 DISTINCT, E02..05 ALLA)
E01 dc1 d=[57] sb3 low0 suf0 sym18. T-DISTINCT V2 ds=2005. lane0 3b(000).
 pred ACCEPT 2005. tail 2E 2F V2 (src 1946/1947=lit46/47). U-sb3 ACCEPT core cell.
E02 dc1 d=[60] sb3? v67 sb3 low3 suf0 sym1B. T-ALLA ds=2003. pred ACCEPT 2003 all-41.
E03 dc1 d=[113] sb3 max-ish? v120 sb3? floor log2 120=6 sb3 low0? 120&7=0, 120>>3=15 suf7 (3b 111).
 sym18 suf7. ds=2003. pred ACCEPT 2003.
E04 dc1 d=[57] HUFFMAN lit/tok + RAW dist (unaligned lane start). ds=2003. pred ACCEPT 2003.
 suffix 3b from lane0 at nonzero bitpos. proves unaligned suf read.
E05 dc2 d=[57,113] sb3/3 suf0/7. lanes 0:3b 1:3b. ALLA ds=2005. pred ACCEPT 2005.

## L1-F even-d (8: F01 DISTINCT, F02..08 ALLA)
F01 dc1 d=[2] sb0 low1 sym01. T-DISTINCT V2 ds=2005. pred ACCEPT 2005 tail 64 64 V2.
F02 d=[4] sb0 low3 sym03. ALLA ds=2003. pred ACCEPT 2003.
F03 d=[6] sb0 low5 sym05. pred ACCEPT 2003.
F04 d=[8] sb0 low7 sym07. pred ACCEPT 2003.
F05 d=[10] sb1 low1 suf0 sym09. pred ACCEPT 2003.
F06 d=[12] sb1 low3? v19 low3 suf0 sym0B. pred ACCEPT 2003.
F07 d=[14] sb1 low5 suf0 sym0D. pred ACCEPT 2003.
F08 d=[16] sb1 low7 suf0 sym0F. pred ACCEPT 2003.
Even pred: no parity reject. All ACCEPT.

## L2-G sb24 (4)
G24a min d=134217721 symC0 suf0 (24b). L=134217720. ds=134217723.
 pred ACCEPT 134217723 all-41. lane0 24b zeros.
G24b max d=268435448 symC7 suf16777215 (24b ones). L=268435447. ds=268435450.
 pred ACCEPT 268435450.
G24c mid d=200000000 symC7 suf8222784. ds=200000002. pred ACCEPT 200000002.
G24d illegal d=134217721 bytes=d-1. L=134217719 ds=134217722. pred REJECT 0 (C13).

## L2-H sb25 (4)
H25a min d=268435449 symC8 suf0. ds=268435451. pred ACCEPT.
H25b max d=536870904 symCF suf33554431. ds=536870906. pred ACCEPT.
H25c mid d=400000000 sym? v400000007 floor28 sb25 low7? 400000007&7=7 symCF suf? (400000007>>3)=50000000 low25: 50000000-33554432=16445568.
 ds=400000002. pred ACCEPT.
H25d illegal d=268435449 bytes=d-1. pred REJECT 0.

## L2-I sb26 (4)
I26a min d=536870905 symD0 suf0. ds=536870907. pred ACCEPT.
I26b max d=1073741816 symD7 suf67108863. ds=1073741818. pred ACCEPT.
I26c mid d=800000000 v800000007 floor29? 2^29=536M 2^30=1073M floor29 sb26 low7?
 symD7 suf? (800000007>>3)=100000000 low26: 100000000-67108864=32891136. ds=800000002. pred ACCEPT.
I26d illegal d=536870905 bytes=d-1. pred REJECT 0.

## L2-J sb27 (4)
J27a min d=1073741817 symD8 suf0. ds=1073741819. pred ACCEPT.
J27b max d=2147483640 symDF suf134217727. ds=2147483642. pred ACCEPT (2G dst).
J27c mid d=1500000000 v1500000007 floor30 sb27 low7? symDF suf? (1500000007>>3)=187500000 low27:
 187500000-134217728=53282272. ds=1500000002. pred ACCEPT.
J27d illegal d=1073741817 bytes=d-1. pred REJECT 0.

## L2-K sb28 (6)
K28a d=2147483641 symE0 suf0. ds=2147483643. pred ACCEPT (bytes=d, legal).
K28b d=2147483642 symE1 suf0. ds=2147483644. pred ACCEPT.
K28c d=2147483643 symE2 suf0. ds=2147483645. pred ACCEPT.
K28d d=2147483644 symE3 suf0. ds=2147483646. pred ACCEPT.
K28e d=2147483645 symE4 suf0. ds=2147483647=MAX. pred ACCEPT (max legal, bytes=d).
K28f d=2147483646 symE5 suf0. ds=MAX (cannot d+2, exceeds MAX). bytes=MAX-2=2147483645 <d.
 pred REJECT 0. arithmetic: d+2>MAX so no legal ds exists.

## L2-L sb29..31 always-reject arithmetic (8, small dst 4096, ds~2005 ALLA carrier + huge d)
L29min sb29 d=4294967289 symE8 suf0. d>MAX. pred REJECT 0.
L29max sb29 d=? max 2^33+7-15=8589934599? symEF suf536870911. pred REJECT 0.
L30min sb30 d=8589934585 symF0 suf0. pred REJECT 0.
L30max sb30 d=17179869175? symF7 suf1073741823. pred REJECT 0.
L31min sb31 d=17179869177 symF8 suf0. pred REJECT 0.
L31max sb31 d=34359738359? symFF suf2147483647. pred REJECT 0.
L29low7 d=4294967296 symEF? (29<<3)|7=239=EF suf0. pred REJECT 0.
L31mid sb31 low0 suf1 d=17179869185? (8<<31)+0+8*1-7=17179869177+8. pred REJECT 0.
All L: arithmetic d>MAX>=written => C13 must fire. No dst size fixes. Confirm as arithmetic.

## Census pred
ACCEPT count: L1 40/40 ACCEPT. L2: G3+H3+I3+J3+K5=17 ACCEPT, G1+H1+I1+J1+K1+L8=13 REJECT.
Total pred: 57 ACCEPT, 13 REJECT. All REJECT ret 0. All ACCEPT ret ds.
Bytes: DISTINCT 11 cells tail hex above + prefix distinct. ALLA ACCEPT all-41 len ds.
L2 ACCEPT all-41 len ds (verify first/last 16 + len, full memcmp if feasible to 600M, hash beyond).
