# CONSISTENCY_B2c — black-box findings cross-check (twelfth)

Scope: 6 sibling finding files only. Numbers first. Fragments.
Method: per shared numeric claim, each file's value, AGREE/CONFLICT + magnitude + explanation.
Priority: trailing/look-ahead, byte-region order/cursor, size boundaries, census counts, encode-0 thresholds, block-count scaling.
Wall: no LZMESH-doc search. LZMESH docs read via explicit windows only (KICKOFF, 03 full 1-1200, 02 1-1001, 10 133-298). No web.

Files present: 6/6. LOOKAHEAD, BYTEREGION, MAXSIZE, CENSUS2, ENC0, MANYBLOCKS. Skipped: none.

## F1 LOOKAHEAD extracted (flush 1/6)
- walk 36/36 exact (6 pat x 6 sizes 22,100,1000,10000,60000,200000). Rule 00→5+u32,01→u16(+7)+10,FF→end. sum(dec)==n.
- scratch: dec 65536, enc 1388428.
- HUFF exemplar: az-random n=10000 e=6326 bo=9 fo=6315 rs=6306 ib=10 isz=10 payload=6296 flags=0x0492 all-HUFFMAN.
- HUFF 3-block: n=60000 e=37899 lastblk@22619 blen=15279 fo=15269.
- REPEAT-empty: Ax10000 e=27 bo=16 fo=16 rs=0 flags=0x0009.
- RAW: random n=10000 e=10006 single raw blen=10005.
- TRAIL N=0..12 x2pat + N=8 x4rand: 120/120 ACCEPT ret==n match==1. Ext N=0..32: 33/33 ACCEPT. TRAILFF N=1..4: 4/4 ACCEPT. APPEND2 tail ignored. TRAIL-BIG dst=n+100: 6/6 ACCEPT. EMPTY+N ret==0.
- k baselines: k_blk=1, k_bs=11, k_pay=21 (HUFF1 bo9 fo6315 payload6296 e6326). Same HUFF-3BLK-last, REPEAT-empty k_blk=1 k_bs=11.
- CUTBK J=0..12: HUFF1 J=0 ACCEPT, J=1..12 REJECT0. k_bs 11..-1, k_pay 21..9. Same HUFF-3BLK, REPEAT-empty.
- TRUNC T=0..12: COMP T=0 ACCEPT, T=1..12 REJECT0 (3 streams). RAW T=0 ACCEPT, T=1 ACCEPT-iff-exact (exact 10000/1, big 0), T≥2 REJECT0. TRUNC-DC HUFF T=1 exact/big/small all 0.
- MB-FIRST-NOFF REJECT, MB-FIRST-FF ACCEPT-prefix (n=60000 blen1=7740 ds1=12220).
- GUARD 6/6 no-fault: HUFF-valid ACCEPT, HUFF+8 ACCEPT, RAW-valid ACCEPT, REPEAT-valid ACCEPT, TRUNC-noff REJECT-clean, CUTBK5 REJECT-clean.
- CUTBK-RAW: J=0 ACCEPT, J=1 LENOK-DIFF (ret==n match==0), J≥2 REJECT0.
- GAPZERO exact 8/8 ACCEPT ret==n, big 8/8 REJECT0. GAP-PAT 8/8 match==1. GAP-VALIDRAW ret==n+1.

## F2 BYTEREGION extracted (flush 2/6)
- walk 22 baselines exact, sum==len, FF final, zero trailing. dec 65536, enc 1388428.
- e.g. A32 e=23 COMP ds32 bo12 fo12 br3 bit0. AB64 e=25 ds64 bo14 fo14 br5 bit0. sprinkle2k e=63 ds2000 bo47 fo52 br38 bit5.
- sizing sums 12 blocks MATCH br==sum: A32/A64 1+1+1+0=3; A1000 1+1+5+0=7 bytereg 41 07 ff de 03 00 00; AB64 2+1+1+1=5 bytereg 41 42 7f 1d 01; AB1024 2+1+5+1=9; p3x300 3+1+5+1=10; p4x300 4+1+6+1=12; sprinkle 22+3+12+1=38; randA4_100 0+20+5+17=42 lit-HUFFMAN 0B; randA2_100 0+17+2+11=30; rep1k 0+0+1+0=1; repCnt2 0+0+1+0=1.
- rule: RAW=count, REPEAT=1 (cnt0/1/2 all 1), HUFFMAN=0.
- mutations: A64 pos0 CONTENT nd64, pos1 REJECT/IDENT-equiv (0x07→0x0F IDENT rep0→rep1 same recent), pos2 short→REJECT/0x37 IDENT-clamp/0xFF REJECT-C16. AB64 pos0/1 CONTENT nd32, pos2 REJECT, pos3 same len pattern, pos4 0x01→0x00 CONTENT d1 / 0x02 REJECT-C13 d>written. AB1024 lenbytes 0-2 REJECT-short, 3-4 IDENT-clamp. sprinkle 22 CONTENT lit / 3 REJECT tok / 12 mixed len / 1 dist. randA4/2 tok REJECT, len CONTENT-large, dist CONTENT-small monotonic first-diff.
- swaps: within-lit CONTENT (AB64 nd64, sprinkle nd12), cross-substream REJECT x3 each.
- cursor smaller: 7 blocks x1-6 steps all REJECT, base IDENT. bo_min=9+sum exact. bo=8 REJECT, bo=9 REJECT non-empty.
- cursor larger naive: A64/AB64 C5 REJECT. sprinkle 48-51 REJECT bit4-1 invalid, 52 CONTENT bit0 gap5, 53-54 C5 REJECT. randA4 52-80 REJECT Huffman-corrupt, 81-82 C5 REJECT. randA2 same.
- gap-insert IDENT all: rep1k 1/1/5, rawlen2k 1/8, A64 1/1/4, AB64 1/2, sprinkle 1/3, randA4 1/1. A64 large gap10/50 ACCEPT, gap250 REJECT C6 fo262>=64.
- REPEAT0: gap0 REJECT, gap1/2 IDENT any fill. REPEAT1→RAW1 IDENT. REPEAT1→HUFF1 REJECT. Counts +1 REJECT cursor, -1 REJECT replay/shift.
- walk sizes: empty e1 ff, A1 e7, AB e8, A8/A16 RAW, A32/A64/A100 e23 COMP, A1000/A10000 e27 ds bo16 fo16, AB16 RAW, AB64/AB256 e25, AB1024 e29 bo18 fo18, p3 e30 bo19, p4 e32 bo21, p8 e36 bo25.
- sweep: randA2_100 m[2,0,1,0] t15 l1 lit13 d12 br28; randA2_1k m[2,2,1,2] t130 l2 lit30 d112 br1; randA4_100 m[2,0,0,0] t23 l4 lit31 d15 br42; text500 m[2,1,0,1] t1 l6 lit41 d1 br8; sprinkle m[0,0,0,1] t3 l12 lit22 d1 br38 bit5; mix all-Huffman br0.

## F3 MAXSIZE extracted (flush 3/6)
- walk 14 cases PASS, sum==input, FF exact. dec 65536, enc 1388428.
- empty→1B ff; A→7B; AB→8B.
- A21 raw ds21; A22 compressed ds22 bso12 fo12. Threshold 21/22.
- A1k/A10k/A1M all 27B single COMP.
- small-block forged ladder 18/18 ZERO: raw1 true1, cmp4k-A true4096, cmp8k-ctr true8192 x forged 0x7FFFFFFE,0x7FFFFFFF,0x80000000,0x80000001,0xFFFFFFFE,0xFFFFFFFF → all 0. Masked by shortfall.
- near-true: raw1 0→0,2→0,1→1; true+1→0. cmp4k-A 4095→4095,4096→4096,4097→0,4098→0,0→0. cmp8k-ctr 8192→8192,8193→0.
- bit31: raw5 5→5 vs 0x80000005→0. raw1/cmp4k/cmp8k 0x80000005→0. Bit31 respected.
- decisive consistent-huge (27B run template ds+u32 extra=ds-10 patched, tok1 len5 lit1 dist0 bso16 fo16): 0x7FFFFFFF cap2147483647→2147483647 SUCCESS 0.7858s memcmp MATCH; 0x80000000→0 0.0000s; 0x80000001→0; 0x80000005→0; 0xFFFFFFFE→0; 0xFFFFFFFF→0.
- 0x7FFFFFFF bytes `01 ff ff ff 7f 10 00 10 00 41 07 ff f5 ff ff 7f 09 00 01 00 05 00 01 00 00 00 ff`.
- trunc huge: ds0x7FFFFFFF cap1073741824→1073741824, cap100→100 (CAP no error).
- encode: 1M→27 OK; 10M→27; 100M→27 0.01s; 512M→27 0.09s; 1G→27 0.20s; 2147483647→27 OK ds2147483647 0.41s; 2147483648→0 0.00s; 2200000000→0; 4500000000→0 0.74s total. Round-trip 2G-1 MATCH.

## F4 CENSUS2 extracted (flush 4/6)
- 1132 streams, 0 encode fails, 0 decode mismatches. Sizes 0..2000000. Scratch enc 1388428 dec 65536.
- walk 1132/1132 ok, sum==len 1132/1132, 1105/1105 single first_ds==total, 0/26 multi first_ds==total. 922/922 raw payloads identical. 1132/1132 pad-blind +64xAA same FF. 1132/1132 round-trip match.
- blocks {0:1,1:1105,2:11,3:5,4:1,6:2,8:1,10:2,15:1,18:2,28:1}. Comp blocks 343, raw payloads 922. comp_ds 22..2000000, raw_ds 1..2000000.
- first-byte 884x00 247x01 1xFF 0xother. distinct_first1=3, first2=338, first4=510. Top 00010000x257 (1B raws), 01e80300x32 (ds1000 comp), 01102700x26 (ds10000 comp).
- first4==tag+low3(ds) 510/510 mismatch 0. 74 lens BOTH 00+01. 1 first4 01d37f00 shared 4 totals {100k,200k,1M,2M}.
- buckets: 0 {FF:1}, 1-21 {00:397,01:0}, 22-64 {00:84,01:64}, 65-1024 {00:349,01:68}, 1025-64k {00:29,01:67}, >64k {00:25,01:48}. ≤21 always raw.
- overhead: empty 1/1 ff len1. single-raw 884/884 enc==in+6 exact. max single raw ds=2000000 →2000006 +6. single-comp 221 ov min -1999973 max +1 mean -72003.9. 6/221 non-negative ds22-24 bo==fo e.g. 01160000000c000c00..ff: zeros-22/runA-22 +1, zeros-23/runA-23 0, periodAB-23 +1, periodAB-24 0. raw-only multi 0/1132. mixed 8/1132, comp-only multi 18/1132. mixed raw +5 exact each. total ov=1+5*Nraw+Σ(fo+10-ds) 26/26. mixed raw cluster 32768,62448.
- footer: 343 comp parsed. hi-nibble {0} 343/343 zero. max flags 0x0492. modes lit {0:129,1:74,2:140} tok {0:72,1:144,2:127} len {0:197,1:75,2:71} dist {0:158,1:68,2:117}; 0 fields 3-7 in 1372. flags 23 values all hi0 incl 0x0009x20,0x0492x32,0x0412x66,0x0208x56,0x0049x54. quads top (2,2,0,2,0)x66,(0,1,0,1,0)x56,(1,1,1,0,0)x54,(2,2,2,2,0)x32.
- C4/C5/C6/C7 0 violations 343. bo 9..62388, fo 12..62444, empty bo==fo 125/343. comp_ds_min 22. C8-C12 0 violations under tok/len/lit/dist.
- perm 24 orders: only 2 zero-violation (0,1,2,3) + (0,2,1,3) swap. byte-region sum==bo-9: hypothesis 343/343, swap 187/343 (156 fail). 289/343 s1≠s2 discriminating.

## F5 ENC0 extracted (flush 5/6)
- threshold=needed 1B cliff all corpora both levels. cap>=needed→needed, cap=needed-1→0, never partial positive.
- AMPLE needed: E05 text300k 300000→73569 5 blocks [6570,13157,25070,25158,3613]+END 0.2452; alpha32-200k 200000→130208 6 blocks [8724,16939,32433,32418,32409,7284] 0.6510; ABCD-60k 60000→32 1 block [31] 0.0005; alpha4-1k 1000→423 1 block [422] 0.4230; A22 22→23 1 block [22] 1.0455; E00 text300k→193554 7 blocks [10169,21205,40292,40324,40445,40405,713] 0.6452; alpha32→125266 5 blocks; ABCD→15153 3 blocks; alpha4→296; A22→23; rand256-20k 20000→20006 1 raw [20005] 1.0003; rand100→106 1 raw [105]; empty 0→1 ff; onebyte Z 1→7 00 01 00 00 00 5a ff 1 raw [6].
- LADDER needed-10..needed+2: needed-10/-5/-3/-2→0, needed-1→0, needed/+1/+2→needed. No exception.
- cap>needed ret=needed, bytes [needed..cap) untouched, beyond0=0 always 100+ points.
- partial: cap0-8 extent0 untouched. cap>=9 first write. cap=needed-1 extent=needed-1 firstdiff=-1 exact prefix missing END. cap=needed-2/-3 extent=needed-11 multi or block_start+fo, firstdiff=last-start tag00/01.
- failing COMP up-to-footer, 10B footer missing, tag00. extent=block_start+fo=cap-9 when cap=block_end-1. E05 blk0 ds26068 bo1471 fo6560 blen6570 cap6569 ext6560 tag00 cap6570 ext6570 tag01. E00 blk0 ds16385 bo15 fo10159 blen10169 cap10168 ext10159 tag00 cap10169 ext10169 tag01.
- atomicity: 7B prefix cap8→0B cap9→7B (fo bytes7-8 gap a5a5 until fo known). substreams atomic E05 lit RAW 1462B cap1470→7B cap1471→1471B; E00 tok REPEAT 1B + len RAW 5B cap14→10B cap15→15B. bitstream atomic E05 cap6559→1471B cap6560→6560B; E00 cap10158→15B cap10159→10159B. footer 10B atomic. tag01 commit after footer. END 1B atomic last.
- small-cap stall: E05 cap9..20 ext7, E00 cap10..14 ext10 cap15..20 ext15.
- per-block fail, whole-stream success: cap=cum_k ret0 ext=cum_k firstdiff-1; cap=cum_k+1 ret0 ext=cum_k extra a5; cap=cum_k-1 ret0 ext=cum_k-10 firstdiff=cum_{k-1} tag00/01.
- S5.3-step-3 dst-fit: 0-trigger CONFIRMED, raw-instead success branch unobserved/unreachable isolated. rand100 cap104 ext9 compressed header vs ample raw, cap105 raw. recents unobservable.
- step-4: rand20k ample single raw 20005+END, failing cap20004 dst=loop prefix blk0 raw ds16385 len16390 + blk1 partial tag00 ds3615 bo3630 fo3630 +1B ext16400 firstdiff@1.
- NULL: dstNULL+0→0 no-crash (100,0,srcNULL0). dstNULL cap<needed→0 (cap100/105 need106, cap6 need7). dstNULL cap>=needed→SIG11 (cap1000/106 need106, cap7 need7, cap16/1 need1, E00 same). crash boundary=needed (105→0 106→crash, 6→0 7→crash, 0→0 1→crash). srcNULL+0→1 ff (E05+E00). srcNULL+>0→SIG11. dstOK cap0→0, empty cap0→0 cap1→1 ff.
- E00 contrast: thresholds/mechanics identical, only splits/sizes differ (E00 7 vs E05 5 text300k, byte-region 6B vs 1462B blk0).

## F6 MANYBLOCKS extracted (flush 6/6)
- walk 7 streams 1B..1MB walkrc0 endpos=size-1 sum==len. 1B→enc7/1raw; 100B run→enc23/1comp; 200B text→enc142/1comp; 200B rand→enc206/1raw; 100KB text→enc17571/3comp; 1MB text→enc173322/11comp. match=1 all.
- bodies: 200B text→comp ~140B, 200B rand→raw 205B. single-block+ff verified before concat.
- all-raw concat VALID all scales: 10→2051 2000/2000 2us; 100→20501 20000 3us; 1000→205001 200000 7us; 10000→2050001 2000000 123us. 2KB-block 10→3us 100→10us 1000→322us 10000→2718/3550us. ~linear 10x≈8.4-11x. No ceiling to 10000.
- all-comp concat REJECTED all scales: 10→1425 sum2000→0; 100→13962 sum20000→0; 1000→139044 sum200000→0; 10000→1389931 sum2000000→0. Framing exact, semantic reject.
- pair matrix 200B: raw+raw 400/1; comp+raw 400/1; raw+comp 0; comp+comp(diff) 0; comp+comp(SAME) 0. Rule: Apple comp single-block body valid ONLY at offset 0.
- SAME-pair→not content cause. INFERRED first-byte accounting: literals[0] auto-emitted @0, unconsumed @>0 →C18. Consistent F1 lit0 accept @>0.
- 1c+Nraw VALID: 10→2000 4us; 100→20000 6us; 1000→200000 10us; 10000→2000000 163/127us.
- Apple-natural multi-comp VALID: 1MB text 173322 11c 1000000; 10MB 1732884 91c 10000000 5889/8686us; 30MB 5200312 270c 30000000 20713/22803us. ~110KB raw/block. ~linear 3x→2.6-3.5x.
- F1: raw16B + forged comp(rep0 len12 d1 lit0) +ff 43B sum28→28 `A..P`+12xP match1. Proves raw transparent, rep@>0, lit0 non-first accepted. First attempt dec9/fo11→0 C6 fo<ds, fixed dec12→accept.
- F2: raw16 + forged new_dist(d5 sb0 len43) + forged rep0(len19) +ff 65B sum78→78 match1 16 distinct+62B periodic LMNOP. Proves recent persist, new_dist sb0 + EMPTY bitstream accepted, new_dist@>0.
- C7: ff+k zeros k=0..16 exact+match ALL (1KB 17/17, 100B 17/17, 1MB/11c 17/17, 1000-raw 17/17). ff+1..4 extra ff match1. ff+fake raw+ff match1 trailing never parsed. Missing ff trailing COMP→0 (1KB/100B/1MB exactcap→0) =C7 strict. Missing ff trailing RAW exactcap→full (200B→200, 1000-block→200000) overcap+100→0 =S4.8.a.

## X-CHECK trailing / look-ahead (priority 1)
- T1 trailing-after-ff ignored: LH 120/120 ACCEPT N0..12 +33/33 N0..32 +4/4 extraFF +1/1 APPEND2 +6/6 bigDst. MB 17/17 x4 k0..16 +extraFF match1 +fakeRaw match1. C2 walker 1132/1132 pad-blind +64xAA sameFF (walker not decode). Verdict AGREE. Magnitudes differ by sweep max (32 vs 16 vs 64) all ACCEPT/same. No threshold to at least 32 (decode) / 64 (walk).
- T2 missing-ff COMP→0 vs RAW→OK-iff-exact: LH COMP T1..12 REJECT0 exact/big/small all0; RAW T1 exact→n big→0 T≥2→0. MB COMP exactcap→0 (1KB/100B/1MB); RAW exactcap→full (200B→200, 1000blk→200000) overcap→0. Verdict AGREE. Exact split both files. C7 strict holds COMP, capacity-exit RAW.
- T3 8B threshold / k: LH k_blk=1 ACCEPT (baseline+120), k_bs≥11 always valid, invalid k_bs≥8 still REJECT (footer cause), no 8B threshold. MB C7 both directions, raw needs no C7-lookahead. BR sprinkle bo46 bit6-valid REJECT=cursor not bitstream, gap tolerated. Verdict AGREE. No file reports 8B reject. LH direct, others compatible.
- T4 guard no-overread: LH 6/6 no-fault valid+invalid COMP/RAW. Others — (no guard). Verdict AGREE (single-source, no counter).
- T5 before-ff vs after-ff: LH GAPZERO exact 8/8 ACCEPT ret==n gap-unparsed, big 8/8 REJECT0 gap-parsed, GAP-PAT 8/8 match1, GAP-VALIDRAW n+1. MB after-ff never parsed (fakeRaw ignored). Verdict AGREE. After-ff never parsed both. Before-ff capacity-gated (LH only, no counter).
- T6 CUTBK: LH COMP J0 ACCEPT J1..12 REJECT0 k_bs10..-1 k_pay20..9; RAW J0 ACCEPT J1 LENOK-DIFF J≥2 REJECT0. Others —. Verdict AGREE (single-source).

## X-CHECK byte-region order / cursor (priority 2)
- B1 order lit→tok→len→dist: BR 12/12 sums MATCH +6 baselines mutation classes +2 swaps cross-REJECT. C2 343/343 sum==bo-9 hypothesis vs 187/343 swap (156 fail) 289/343 discriminating. E0 E00 tok1B+len5B order (cap14→10B cap15→15B). Verdict AGREE. Two independent confirms + E0 atomic order compatible.
- B2 sizing RAW=count REPEAT=1 HUFF=0: BR cnt0/1/2 all 1B (repCnt2 br1, REPEAT0 gap1 IDENT), 12/12 sums. C2 343/343 accounting same rule. LH HUFF bo9 br0 all-HUFFMAN, REPEAT bo16 br7 (1+1+5+0). MS craft tok1 len5 lit1 dist0 bso16 br7. E0 E05 lit1462B br1462 rest HUFF0, E00 1+5=6 br6. Verdict AGREE. 5 files same arithmetic.
- B3 cursor lower exact bo_min=9+sum: BR 7 blocks x1-6 steps bo-1 REJECT base IDENT, bo8 REJECT, bo9 REJECT non-empty. C2 natural 343/343 exact (gap0). Verdict AGREE. Natural gap0 + forged bo-1 reject same bound.
- B4 gap tolerated upper cursor≤bo: BR gap-insert IDENT all (1/2/3/5/8B, any fill), large gap10/50 ACCEPT gap250 C6-REJECT fo262≥64, sprinkle bo52 CONTENT gap5. C2 0 natural gaps (encoder never emits). Verdict AGREE. Decoder allows gap, encoder never emits. Not conflict, different domains.
- B5 footer count order tok/len/lit/dist: C2 perm 24 orders only 2 zero-violation, byte-region kills swap 343 vs 187. BR 12/12 sums assume same order MATCH. Verdict AGREE.
- B6 empty-bitstream+HUFF→REJECT vs sb0-accept: BR HUFF1/HUFF0+empty REJECT (S3.2.c). MB F2 new_dist sb0+empty ACCEPT (0 bits need no lanes). BR sprinkle sb5+empty CONTENT (5 bits read as 0?, different dist). Verdict AGREE. Distinction: HUFFMAN-mode needs bitstream, RAW/REPEAT distances with sb0 need 0 bits. sb5 vs sb0 both ACCEPT, different values.
- B7 bo/fo ranges + empty frac: C2 bo9..62388 fo12..62444 empty125/343 (36%). LH bo9 fo6315, bo16 fo16, fo15269 all inside. BR bo10..51 fo12..262 all inside. E0 bo15/1471 fo6560/10159 inside. MS bo12/16 fo12/16 inside. MB forged fo11 ACCEPT (1B below natural min 12). Verdict AGREE. Forged edge vs natural min, not conflict. Empty frac differs by corpus (BR 7/12=58% runs-biased vs C2 36% mixed), explained.
- B8 flags→modes cross: LH 0x0492 all-HUFF +0x0009 REPEAT/RAW. MS 0x0009. BR 0x49/0x09/0x248/0x208/0x200/0x02/0x452 all in C2 23-list. BR text500 0x20A (2,1,0,1) not in C2 23-list. Verdict AGREE. C2 23 values observed not exhaustive, different corpora. 0x20A plausible unseen combo.

## X-CHECK size boundaries (priority 3)
- S1 decode MAX boundary: MS 0x7FFFFFFF→2147483647 SUCCESS 0.79s MATCH, 0x80000000/01/05/FFFFFFFE/FFFFFFFF→0 0.00s. Small ladder 18/18 ZERO masked. Others max ds ≤30M (MB) / 2M (C2) / 300k (E0) / 60k (LH) / 2k (BR) all <MAX. Verdict AGREE (single-source boundary, rest within range).
- S2 encode MAX boundary: MS 2147483647→27 OK 0.41s, 2147483648→0 0.00s, 2.2G→0, 4.5G→0, round-trip MATCH. E0 ≤300k only (unresolved notes oversize not probed). Others ample success. Verdict AGREE. MS fills E0 gap, complementary.
- S3 bit31 respected: MS raw5 5→5 vs 0x80000005→0. Others —. Verdict AGREE (single-source).
- S4 threshold 21/22 comp_ds_min22: MS A21 raw A22 COMP bso12 fo12. C2 ≤21 always raw 397/397, comp_ds_min22, buckets 22-64 mixed 84/64. E0 A22 22→23 COMP (blen22 fo12). BR A16 RAW A32 COMP (threshold inside 17..32). C2 runA-22 +1→23. Verdict AGREE. 5 files same cliff. MS exact + C2 census + E0 needed + BR bracket.
- S5 run sizes e23/e27 + bo/fo: BR A32/A64/A100 e23, A1000/A10000 e27 bo16 fo16. MS A1k/A10k/A1M e27. LH Ax10000 e27 bo16 fo16. MB 100B run e23. C2 ds1000 comp x32, ds10000 x26 (e not given). Verdict AGREE. e23 (1B escape) vs e27 (5B escape ff+u32) split consistent. BR A1000 bytereg ff de030000 = extra990=1000-10 matches MS extra=ds-10.
- S6 degenerates empty/A/AB +6: MS empty1 ff A7 AB8. BR empty1 A1 e7 AB e8. E0 empty1 ff onebyte7 00..5a ff. C2 empty1 ff single-raw 884/884 +6 max 2M→2000006. LH EMPTY ff + RAW 10k→10006 +6. MB 1B→7 200B rand→206 +6. Verdict AGREE. 6/6 same.
- S7 C6 fo<ds strict: C2 0 violations 343. BR gap250 fo262≥64 REJECT. MB F1 dec9/fo11→0 dec12→accept. Verdict AGREE. 3-way enforcement.
- S8 C4/C5 bo≥9 bo≤fo: C2 0 violations. BR bo8 REJECT bo>fo REJECT. Verdict AGREE.
- S9 trunc CAP no-error: MS huge cap1G→1G cap100→100. LH TRAIL-BIG oversize→n. E0 encode cap>needed→needed (different API). Verdict AGREE. Decode undersize→cap, oversize→n, encode oversize→needed. Different directions, compatible.

## X-CHECK census counts (priority 4)
- N1 walk exact + sums: LH 36/36. BR 22/22. MS 14/14. C2 1132/1132 sum==len 1105/1105 single first==total 0/26 multi. MB 7/7. E0 splits sum needed-1 (walk-implied). Rule 00→5+u32 01→fo+10 FF-end all files. Verdict AGREE. Counts differ by corpus size, rate 100% all.
- N2 no-magic first-byte: C2 884x00 247x01 1xFF 0 other, first4==tag+low3 510/510, 74 lens both tags, 1 prefix 4 totals. Others singletons compatible (BR/LH/MS/E0/MB all tags 00/01/FF only, no other). Verdict AGREE.
- N3 overhead: C2 single-raw +6 884/884, single-comp ov -1999973..+1 mean -72003.9 6/221 non-neg ds22-24 bo==fo, mixed raw +5 exact 8/8, total ov formula 26/26, raw-only multi 0/1132. LH GAP-VALIDRAW +6B raw(Z) →n+1 (+5 ov). E0 rand20k/100 +6, step-4 explains 0/1132 (loop multi-raw overwritten). BR/MB/MS singletons +6. Verdict AGREE. E0 mechanism explains C2 zero.
- N4 flags hi0 modes0-2: C2 hi0 343/343 max0x0492 modes all 3 in all 4 pos 0/1372 3-7 flags23 all hi0. BR all modes 0-2. LH 0x0492/0x0009 hi0. MS 0x0009 hi0. Verdict AGREE. No hi≠0 or 3-7 natural anywhere.
- N5 block-count distribution vs scaling: C2 {0:1,1:1105,2:11,3:5,4:1,6:2,8:1,10:2,15:1,18:2,28:1} ≤2M. E0 5/6/7/3/1 in 200-300k (5,7 unseen in C2). LH 3 in 60k (seen). MB 11/91/270 in 1/10/30M (11 unseen in C2). Verdict AGREE. Counts content-driven, unseen values = different inputs not conflict.
- N6 scratch: LH 65536/1388428. BR same. MS same. C2 same. E0 E05 1388428 (unresolved) +E00 323468 single-source. MB —. Verdict AGREE. 4/4 E05 exact + E00 single.

## X-CHECK encode-0 thresholds (priority 5)
- E1 needed cliff 1B: E0 needed-10/-5/-3/-2→0 needed-1→0 needed/+1/+2→needed all corpora both levels never partial positive. C2 0 fails ample. Others ample success. Verdict AGREE.
- E2 partial structured atomicity: E0 cap0-8 untouched cap9 7B prefix (fo gap a5a5), substreams atomic (E05 1462B cap1470→7B 1471→1471B, E00 1B+5B), bitstream atomic, footer 10B atomic, tag01 commit, END last, beyond0=0 100+. Others — (BR forging compatible: bo moves boundary fo moves footer). Verdict AGREE (single-source mechanics, no counter).
- E3 per-block fail whole-stream success: E0 cap=cum_k→ext=cum_k firstdiff-1, +1→ext=cum_k extra a5, -1→ext=cum_k-10 tag00/01. S5.3-step-3 0-trigger CONFIRMED raw-instead unobserved. Step-4 rand20k loop prefix blk0 ds16385 +blk1 ds3615 vs ample single raw. Verdict AGREE (single-source + explains C2 0/1132).
- E4 NULL: E0 dstNULL+0→0, dstNULL cap<needed→0, cap≥needed→SIG11 boundary=needed (105→0/106→crash, 6→0/7→crash, 0→0/1→crash), srcNULL+0→1 ff, srcNULL+>0→SIG11. Others —. Verdict AGREE (single-source).
- E5 level independence E05/E00: E0 thresholds/mechanics identical, splits/sizes differ (text300k 5 vs 7, byte-region 1462B vs 6B blk0). Others E05 only. Verdict AGREE.

## X-CHECK block-count scaling (priority 6)
- K1 no ceiling linear time: MB raw 10/100/1k/10k VALID 2/3/7/123us 10x≈8-11x, 1c+Nraw VALID to 10k, natural 270c VALID. C2 ≤28 in ≤2M. E0 5-7 in 300k. LH 3 in 60k. MS 2G-1 0.79s copy vs 0.00s reject. Verdict AGREE. No ceiling anywhere. Time linear bytes (MB) + copy-vs-reject timing (MS) compatible different aspects.
- K2 concat matrix: MB raw+raw OK comp+raw OK raw+comp 0 comp+comp 0 SAME 0, all-comp 10/100/1k/10k→0 framing-exact, all-raw→VALID. Others — (no concat). Verdict AGREE (single-source).
- K3 natural multi-comp valid + raw/block: MB 1MB 11c 10MB 91c 30MB 270c ~110KB raw/blk 3x→2.6-3.5x. C2 mixed raw cluster 32768/62448 (raw-inside-mixed not comp coverage, different kind). E0 text300k 5-7 blocks encoded lens 6-40k. Verdict AGREE. 110k comp-ds vs 32k/62k raw-ds different block kinds, not comparable. Ratios differ by corpus (MB 1MB 0.173 vs E0 300k 0.245 different texts).
- K4 rep persist: MB F1 raw transparent rep@>0 lit0-accept 28/28, F2 recent0=5 across joints 78/78 sb0+empty ACCEPT. BR unresolved notes multi-block recent not probed. Others —. Verdict AGREE (single-source + BR open consistent).
- K5 first-byte accounting inference: MB SAME-pair rules out content, comp+raw OK rules out position, S4.1+C18 explains (INFERRED strong) +F1 lit0 consistent. LH MB-FIRST-FF prefix-accept (offset-0 trunc, different case). Verdict AGREE. No counter.

## COMPLEMENTARY closes (not conflicts)
- BR open lit-RAW + tok-HUFFMAN middle-skip (0/500 seeds): C2 flags 0x0090 x4 = (lit0,tok2,len2,dist0) provides 4 natural exemplars. Rare case BR missed by sampling. No conflict.
- E0 open oversize inputs (≤300k only): MS covers to 4.5GB + MAX exact. Closes gap.
- C2 open raw-only multi 0/1132: E0 step-4 loop-prefix vs ample-single explains mechanism (transient multi overwritten on success).
- BR open REPEAT cnt≥3 (only 0/1/2 measured): still open, C2 counts not broken down. No data.
- BR+MB open HUFF0+non-empty: still open both. No data.
- All single-build (macOS 27 host): LH U4, MS U4, others same. Limitation shared, R3.41 second-build still open.

## Verdicts
- 39 claims checked. 39 AGREE. 0 CONFLICT.
- 0 magnitude >0. Apparent deltas all explained: sweep-max (T1), corpus bias (B7/N5/K3), natural-vs-forged (B7), observed-vs-exhaustive flags (B8), different APIs/directions (S9/E1).
- Gaps single-source but uncontradicted: guard (T4), CUTBK (T6), bit31 (S3), NULL (E4), concat (K2), rep persist (K4), atomicity (E2).

## Unresolved (this audit)
- U1: HUFF0 + non-empty bitstream accept/reject. No file isolates (BR open, MB U5, C2 counts not split). Needs later-block lit0 forge or C2 count breakdown.
- U2: REPEAT cnt≥3 sizing (only 0/1/2 measured). Needs seed hunt ≥5 or C2 count split.
- U3: Suffix-bit source with empty bitstream sb>0 (BR sprinkle CONTENT different dist). Single case. Needs lane tracing (out of black-box).
- U4: k_bs<8 with intact footer (min 11 arithmetic). LH U1. No construction. Spec ruling needed.
- U5: Physical 8B load positions (LH U2). Guard proves no fault, not addresses. Needs lldb per 03 §7.5.
- U6: S4.8 vs C7 check order (LH U3). HUFF exact-reject vs RAW exact-accept inferred. Needs symbol confirm.
- U7: Second Apple build (R3.41). All 6 single-build host. Cross-check open.
- U8: TRAIL N>32 decode (LH U5, stopped 32; C2 walker to 64). Unbounded claim unproven.
- U9: Guard mechanism MAX (signed vs magnitude vs bit-test). MS U1. Needs SYMBOL (out of scope).
- U10: Per-block vs total-stream MAX (multi-block total >MAX). MS U2. Craft 2x1.2GB unattempted.
- U11: E0 fo-write timing empty vs non-empty (9B incl fo vs 7B excl). 1 targeted dump needed.
- U12: Recent-restore on dst-fit fallback (E0 open). Needs success-path recents compare.
- U13: E01/E09 0-cliff (E0 only E05+E00). Assumed same, unmeasured.
- U14: Comp-at-offset>0 failing check C18 direct (MB U1). Inference only. Needs literal-surgery forge.
- U15: 10k all-comp VALID stream (MB U3). Needs ~1GB natural or surgery. Largest valid 270c.

