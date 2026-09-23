# CEILINGSRC3 — generalizer probe: other token shapes

Wall: KICKOFF o1/l500; 03 o1/l500+o501/l500+o1001/l500+o1201/l100 full(1200); 02 o1/l500+o501/l501 (1-1001 ONLY); 10 o133/l166 once closed; sibling CEILINGSRC2_A o1/l500+o501/l200. No search/grep LZMESH. No other reads. Writes tmp/ceilingsrc3/ only. No commits.
Target: host /usr/lib/libcompression.dylib arm64e via own dlopen harness only. Black-box compression_decode_buffer(0xE05) NULL scratch. No static.
Q: does 2704+round32(R+1)>65536 hold for OTHER token shapes? Test rep0, suffix-lane, multi-token, HUFFMAN, position.

## Universal predicate (tested)
REJECT iff r32up(4dc)+r32up(dc)+r32up(lc)+r32up(litc)+r32up(tc)+2576>65536. r32up(0)=0. litc=1+sum(R). 2704=special case tc1/dc1/lc5-6 (32+32+32+32+2576).

## Cells
(a) rep0 1tok L16 tc1 dc0 lc6: R62815 litc62816 tot65456 PRED ACCEPT; R62816 litc62817 tot65488 PRED ACCEPT. Edge shifted (overhead 2640): R62879 litc62880 tot65520 ACCEPT; R62880 litc62881 tot65552 REJECT.
(b) new_dist d103 sb3 suf5 1tok L16 tc1 dc1 lc5: R62815 tot65520 ACCEPT; R62816 tot65552 REJECT. Bitstream 5B payload[05]+index[01 00 00 08]. DistSym 1E.
(c1) 4tok first3 R0L2 + last R L16 tc4 dc4 lc5: R62815 litc62816 ds62838 tot65520 ACCEPT; R62816 tot65552 REJECT.
(c2) 4tok first3 R500L2 + last R L16 tc4 dc4 lc20 litc64316/64317: both tot67024 REJECT. Proves sum not max.
(d) tok-HUFFMAN 1tok L16 tc1 dc1 lc5 (2-sym main EE/EF len1, meta 0/1 len1, gb bit29, blobs 9/1x7 ib4 reg21B): R1000 tot3728 ACCEPT; R62815 tot65520 ACCEPT; R62816 tot65552 REJECT.
(e) 2tok huge+minimal tc2 dc2 lc5: first-huge R62815 tot65520 ACCEPT / R62816 tot65552 REJECT; last-huge same. Order-indep.

## PREDICTED (PREDICTED.txt 12 pre-decode + PREDICTED2.txt 5 pre-decode print)
a_rep0_R62815 ACCEPT / a_rep0_R62816 ACCEPT / b_d103_R62815 ACCEPT / b_d103_R62816 REJECT / c1_R62815 ACCEPT / c1_R62816 REJECT / c2_R62815 REJECT / c2_R62816 REJECT / e_first_R62815 ACCEPT / e_first_R62816 REJECT / e_last_R62815 ACCEPT / e_last_R62816 REJECT / a_rep0_R62879 ACCEPT / a_rep0_R62880 REJECT / d_huff_R1000 ACCEPT / d_huff_R62815 ACCEPT / d_huff_R62816 REJECT.

## MEASURED (results.log, 5 checkpoints)
a_rep0_R62815 ds62832 ret62832 ACCEPT bytes1 HIT
a_rep0_R62816 ds62833 ret62833 ACCEPT bytes1 HIT
b_d103_R62815 ds62832 ret62832 ACCEPT bytes1 HIT
b_d103_R62816 ds62833 ret0 REJECT bytes0 HIT
c1_4tok_R62815 ds62838 ret62838 ACCEPT bytes1 HIT
c1_4tok_R62816 ds62839 ret0 REJECT bytes0 HIT
c2_4tok500_R62815 ds64338 ret0 REJECT bytes0 HIT
c2_4tok500_R62816 ds64339 ret0 REJECT bytes0 HIT
e_first_R62815 ds62834 ret62834 ACCEPT bytes1 HIT
e_first_R62816 ds62835 ret0 REJECT bytes0 HIT
e_last_R62815 ds62834 ret62834 ACCEPT bytes1 HIT
e_last_R62816 ds62835 ret0 REJECT bytes0 HIT
a_rep0_R62879 ds62896 ret62896 ACCEPT bytes1 HIT
a_rep0_R62880 ds62897 ret0 REJECT bytes0 HIT
d_huff_R1000 ds1017 ret1017 ACCEPT bytes1 HIT
d_huff_R62815 ds62832 ret62832 ACCEPT bytes1 HIT
d_huff_R62816 ds62833 ret0 REJECT bytes0 HIT
All dylib=/usr/lib/libcompression.dylib. ACCEPT ret==ds bytes exact. REJECT ret==0.

## Score / verdict
17/17. UNIVERSAL. Same formula everywhere. Per-shape edges via counts only:
- new_dist tc1dc1: 2704+r32up(R+1), edge 62815/62816.
- rep0 tc1dc0: 2640+r32up(R+1), edge 62879/62880 sharp.
- multi: litc=1+sumR, cumulative. c2 both REJECT kills max-R.
- suffix sb>0: same edge. Bitstream size irrelevant.
- HUFFMAN tok: same edge. 2576 always, mode-indep.
- position first/last: identical.
No v2. No shape-dependent formula needed.

## Files
probe.c probe craft.py huff.py PREDICTED.txt PREDICTED2.txt results.log checkpoint1-5.log *.bin CEILINGSRC3.md. No commits. No writes outside dir.

## Unresolved
- U1: lit-HUFFMAN huge (litc 62816 HUFFMAN-coded, ~8KB lanes) not crafted; tok-HUFFMAN huge-lit-REPEAT covers mode-indep but not lit-HUFFMAN lane pressure. Predict same formula, untested.
- U2: count-crossing (tc/lc/dc 33+ -> +32 buckets, Rmax shift) untested; here tc<=4 dc<=4 lc<=20 same bucket.
- U3: rep1/2/3 slots, multi-suffix (dc>1 sb>0, lane interleave) untested; rep0 + single-suffix only.
- U4: Pal 65407, signed-vs-hs, misaligned scratch: inherited, untouched.
