# CONSISTENCY_B — half-B black-box findings audit

Style: terse fragments, numbers first.
Scope: shared numeric claims across half-B finding files only. No LZMESH docs beyond allow-list. No half-A contact.

## Ledger
| claim | files:values | verdict |
|---|---|---|
<!-- flushed per file below -->

## Per-file notes

### 01 LEVELS.md (present)
- sels accepted {E00,E01,E05,E09} 4/16; reject rest; empty 1B ff; 1B 7B same all sels
- dec_scratch 65536 all 4; enc_scratch 323468/1372044/1388428/8728460
- text E00>E01>E05>=E09 5/5; binary 4/5 (1m E09=E05+4); random tie n+6 5/5; periodic inversions (P64 E01 67 vs E05 722; A2 E00<E01<E05)
- walk 100/100; comp constraints 184/184 (sA>=9,sA<=sB,sB<ds,sB+10<rem); block counts E05==E09 all 25 files; E00 1m ds 16385,32768,62448x16,255
- footer f0 vals {0,9,10,74,144,520,1168,1170}; hi-nibble 0 all 184; E00 f1=1 f4=0 85/85; bytereg 6/2 math fits
- xdecode 160/160; reject-sel decode 0/60; foreign 0/40 except ZLIB 3/10 nonzero (828/46041/22B)
- E00 no-match: rep gain 0-1.8% vs 98%; L=9 step 0 vs 7-10; zeros f3 4096 vs 1
- L=9 fresh-match step: E01/E05/E09 jump +6/+7/+3 at L=9; E00 0
- P-sweep capped26 P>=63 E01 67 vs E05 511-734; byteval no anomaly
- low-entropy A2 E01 11577 vs E05 12071 (-494)

### 02 BUDGET.md (present)
- dec 65536 enc 1388428; walk 186/186; C8-C12 309/309; degenerate 0B ff, 1B 7B, 1Krand n+6, 1Ka4 comp 420
- a4 500K ds 16721,39167,76735,76919,... steady ~76840 stdev ~100; ratios 2.342,1.959,1.002
- a8 500K ds 9446,22041,48451,51202... steady ~52800; 5M late ~54393 drift +1500; seed ranges incl Part-A 9503/22028/48503
- U-shape ds0: a2 23421 a4 16721 a8 9446(min) a16 9876 a32 13467 a64 15916 a80+ 16385
- incompressible plateau: B0 16385 B1 32768 Bmax 62448 (dips -4..-16 accidental matches); seeds stable
- S1=tok+lenc+litc+5*distc resid +0..+7 vs B=16384/32768/62448; MAE 1.4-8; weight5 confirmed (w4/w6 MAE 300-9000, w1 1200-36000)
- best-fit S1 16387/32770/62450 = +3/+2/+2 above clean hex; rule start 16384 double cap 62448; B1=2xB0 exact; B2 65536->62448 x1.906
- scratch margin max S1 62454/16=3903.375<3904; caps 0x4000 untested (max tok11373)
- prefix-causal full blocks byte-ident 3/3 tests; no total-size effect 32K->5M E05
- no-fixed-block slopes 0.297/0.455/0.875; outliers only content boundaries
- fallback gates: a249 blk0 el16393>raw16390 kept comp => gate fo<ds not el<raw; second-level a252 mixed vs a254 single raw unpinned

### 03 RESBITS.md (present)
- dec 65536 enc 1388428; walk 18/18; thresh 21 RAW 22 COMP; tags 02/03/7F/80/FE reject
- baseline flags {0049,0009,0208,0002,0412,0492,0012}; hi-nibble 0 18/18
- flags[15:12] IGNORED 80/80 ACCEPT-EXACT (RAW/REPEAT+Huffman, empty+nonempty bitstream)
- modes 3-7 REJECT 180/180 all fields (incl minimal 1-bit 0002->0003)
- C-DEC0 REJECT 16/16; C-DEC>input dstcap-dependent (exact ACCEPT-EXACT 15/15; big REJECT; textmix P1-big ACCEPT-OTHER +1B anomaly)
- C-DEC<small boundary exactly f2<dec (16 REJECT 17 ACCEPT on f2=16); multi far-truncate REJECT (counts), near M1 ACCEPT
- C-BO: F1>=9 (9 A 8 R) + F1<=F2 (== A +1 R); F2 +-1/+-2 all REJECT
- C-FO: EXACT(fits,0-follow) 5/5 R; TR1/TR5/TR0 15/15 R; full sweep 55/55 R => strict +1-follow
- C-TOK0 REJECT 15/15; TOK +-1 all REJECT
- bit31 COMP REJECT 35/35 all dstcaps (vs DEC-MAX 0x7FFFFFFF ACCEPT exact) => discriminator; RAW REJECT 18/18 confounded (MAX also REJECT)

### 04 container/RESULTS.md (present)
- dec 65536 enc 1388428; walk 16/16; degenerate ff/7B/8B exact hex; max f1 62465 max blen 62475 max ds 1000000 min COMP blen 22
- TRUNC 39/39 zero; UNDERSIZED dec=cap 21/21 prefix-ok no-signal (cap0->0, cap>true->true)
- BADTAG 253/253 + 5/5 2nd-block; single-byte 00/01/02/7F/FE/FF all dec=0
- TRAILING_IGNORED 12/12 (encoder prop not decoder); early-FF prefix ok
- FOREIGN 4/4 reject; reverse ZLIB_FALSE_ACCEPT 2/3 (74B garbage, cap-fill garbage)
- BITFLIP 125 total: ZERO 55 SILENT 46 SAME 24; big-cap unmasks 8/8 to ZERO; ds=0 always ZERO
- FORGED: 0->0; >=0x80000000->0 (boundary 0x7FFFFFFF oversized vs 0x80000000 reject exact); over->cap-or-0 (no true+1 w/ cap>true); under thresh c05=69 c04=17 stream-dependent
- MINMATCH=14 D1024 (1-13 gain0, 14 gain2, 15+ +1/B); confirm 14/15/16; outlier D2048 ~100; dist-sens 4/14 found; large-D thresh 512 (4M), 16-32k (12M)
- WINDOW_OK 16777216 (both seeds hit L4k); L256 pays to 256k, 0 at >=1M; CROSS_BLOCK 3/3 (1M/16M/12M+64k)

### 05 CURVES.md (present)
- SDK sels LZMESH 0xE05 LZFSE 0x801 ZLIB 0x205; scratch 1388428/65536; roundtrip 44/44; determinism 16/16 ident; seed var +0.30%/0%
- excess bin 1.47174 (47.174%); A4 1.22434 A8 1.23351(reversal +0.00917) A16 1.16340 A32 1.04395 A64 1.01306 A128 1.00379 A256 1.00042
- TRACKS_LZFSE yes max|d| 5.53% mean 2.00%; vs ZLIB max 10.18% (A2) else <=3.6%
- N-sweep A256 enc-N=+6 exact 16K/64K/256K; A2 marginal ~1.46 b/sym
- text anchors: repeat 295B 0.45%; salad 14325B 21.86%

### 06 GRAMMAR.md (PRESENT PARTIAL — on-disk trunc @L127 mid-S3.10.b, rest missing)
- walk 38/38; degenerate ff/7B/8B; run thresh n<=21 stored n>=22 comp (22..256->23B, >=300->27B); scratch dec 65536 enc 323468/1372044/1388428/8728460
- S3.9 bit layout CONFIRM 20+ toks: lit0-2/3esc, new_dist, rep0-3 (rep3 forged-legal, encoder 0/300+), len 0-6/7esc new0, 0-30/31esc new1; widening same bits[4:0]
- S3.9.a values CONFIRM 50+ replays (total==ds or ds+2 terminator); cursor order lit-extra then match-extra per tok
- S3.9.b min2 CONFIRM (mc0 terminator ml2, OVER+2 accepted truncated; level0 3 blks all c0)
- S3.9.c min9 PARTIAL: e05 tail9 terminator vs tail10 match9 CONFIRM; e05 no new<9 (smallest counted mc20); FAILS e01 (new4 ml6) + rep8 e05 (AB5 ml8<9 taken); hash8B/lookahead9 UNRESOLVED
- S3.9.d CONFIRM (Apple returns 105 on terminator stream)
- S3.10 decode_len CONFIRM 20+ pts: esc 3/7/31; extras 0-254 1B; 255->u32 5B (N265 ff ff000000); N266/N310/N65536/N1M exact; ladder 3,4,7,8,31,32,255,256,300,64K
- S3.10.a cursor-bounds UNRESOLVED (no forging); S3.10.b bytes CONFIRM redundancy 255=5B (N264 fe 1B vs N265 5B)
- MISSING (trunc): S3.10.b wording tail, S3.11 distance, S3.12 recents, unresolved list

### 07 LANES.md (present)
- walk 83/83; corpus 83f/120blk/115 non-empty/331 HUFFMAN hdrs/~6MB; end-to-end exact 83/83; degenerate 1B hex + 16M->27B exact
- Q1 index: top5=ib CONFIRM 115/115 (alts falsified neg); idxsize=max(4,(7ib+12)/8) 115/115 (ib1->4, 16 blks); 7f LSB-first CONFIRM (MSB falsified); lane7 implicit CONFIRM (8th-field mismatch 5v18/320v632/1536v4065; capacity 8ib+5>idx8 ib>=4)
- ib observed {1:16,4:3,5:6,6:18,7:4,8:1,9:3,10:15,11:22,12:22,13:5}; 2,3,14-23 OPEN; encoder ib=bitlen(maxlane) 115/115; spare 5-25 (ib13 exactly 5)
- S3.3.f u32le load: bytes exist in whole buffer not region (off+4>rs all large) => remaining-source reading
- S3.3.a ib 1..23 half-OPEN (0/24+ untested)
- Q2 lane assign i%8 CONFIRM 83/83 + suffix 12/12 (h_skew60 lanes [0,0,1,1,1,0,0,0]); min HUFFMAN counts L17/T19/N23/D116 (>10); batch 40/16 OPEN unobservable
- Q3 order lit->tok->len->dist(sym) then suffix CONFIRM (swap controls Kraft 1488/1128/1552 FAIL); no-realign CONFIRM (38b waste proof); consumption exact
- Q4 header 11x3 meta + 32b bitmap lane0 CONFIRM 331/331 Kraft==1 exact, 0 zero-bitmap; group-8 CONFIRM 180/180; meta_max {1:44,2:16,3:92,4:101,5:78} never 6-7; degenerate 2x1b 44/331; table Kraft 331/331; table_max 1-9 (10 never emitted, OPEN); canonical+bitrev CONFIRM joint; bitmap LSB-first CONFIRM
- B1 modes 14 combos (2,2,2,2)x54, all-RAW x13; HUFFMAN->nonempty 115/115; B2 RAW-dist suffix-only bitstreams CONFIRM (h_tiny60 60/60 exact; empty<=>0HUFF+0sb 5/5); B3 suffix-tail bits nonzero (0x02/03/03/05 = suffix+'1'+0s) S5.6.b-as-written CONTRADICTED for suffix; B4 strict-consume+zero-peek 83/83 (over-read harmless)

### 08 REPLAY.md (present)
- scratch 65536/1388428; walk 21 streams exact; roundtrip 19/19; degenerate hex; badtag02->0; trunc->0
- substrates run100 23B/abab 29B/period3 (token models ~40 confirmed predictions)
- S4.1.a CONFIRM 3/3 (b9 flips B*100/CB*500/AYZ...); S4.1.b CONFIRM 4/4 (litc0->0 clean+naive); S4.1.c CONFIRM once-per-stream (splice refire 0/6, no-refire-adjusted 2/2 exact)
- C13 half-CONFIRM (d3>2->0, d8>2->0, d1 ok; d==0 unrepresentable min formula=1 UNTESTABLE); C14 CONFIRM 2/2; C15 CONFIRM (control exact); C16 CONFIRM 2/2
- C18/19/20 CONFIRM 6/6; C21 behavior CONFIRM mechanism ambiguous (tok>=2B inseparable); trunc carve-out CONFIRM (cap50->50 exact)
- C17 REFUTED-as-equality REFINED clamp-down/reject-under: over 12/12+2 (dec 99..15->ret==dec exact); under 4/4 ->0; S4.5 true+1 NOT reproduced 3/3 ->0; C6 floor bisect 12->0/15->15
- S4.4.a CONFIRM (B*101 seed track); d<len CONFIRM 3 shapes; S4.4.b CONFIRM 30 probes (ret=min(cap,true) exact, no-signal, cap1/2 fine)
- BONUS: REPEAT+count0->reject (S3.2.b enforced); HUFFMAN+empty->reject even count0; mode3->reject; recents survive RAW (rep0 after 32768B RAW); 2nd-block litc0 accepted (only global-0 needs litc>=1)

### 09 FALLBACK.md (present)
- walk 12 vectors exact; run16M = S3.13 bytes exact
- per-block size trigger = C6 (fo<ds) NOT tot<raw: 4 OVER blocks kept (over+1..+4, fo-ds -4..-1 exact hdrs/footers); 0/200+ COMP fo>=ds; flip pair alph170 COMP vs alph180 RAW
- mixed kept totals<input (COMP+RAW combos); dst-fit trigger CONFIRM + quirk: cap==pos+COMP exact emits COMP then ff fails ->0 (46920->0 vs 46919->R); model block-alone check no ff reserve; 6/6 + singles
- S5.4.d OPEN (max metric 2048/3904; budget cap 62448/16=3903 just below; likely unreachable)
- whole fallback = sum_blocks(excl ff) > inlen strict: ties kept (1500 COMP enclen1501 sum==inlen; 40k RC sum40000==inlen); 12/12 new-symbol muts collapse, 4/4 same-alpha keep; 0/500+ kept multi sum>inlen; pure rand 50k pre 3-RAW 50015>50000 -> single 50006
- terminator len2 rep0 CONFIRM 16x c0 (lit3 always; 00/40/80 0/100+ OPEN); truncation INFERRED (lit==ds +2 over, decoder truncates); non-last exact-fill no terminator
- recents persist across RAW CONFIRM (rep long dist0 after 32768B RAW, dist!=1 chain); init slot0=1 CONFIRM, slots1-3 OPEN
- parser save/restore OPEN (run inconclusive identical; lazy-C blueprint ready); first-byte CONFIRM, pos1 OPEN

### 10 XCODEC.md (present)
- scratch E05 1388428/65536 E00 323468 E01 1372044 E09 8728460; others ZLIB 270336/131072 LZFSE 684288/47376 LZ4 32768/0 LZMA 0/30080 LZBITMAP 545755/8320 LZRAVEN 10907568/35424 BROTLI 0/0
- single comp small: ZLIB ret=en-5 exact (22/111/44/284), out==LZMESH[5..] 100%; single comp large (low16=0) ZLIB 0; single raw ZLIB 0; LZFSE/LZ4/LZMA 30/30 zero
- multi comp-first: ZLIB ret=ds0 exact (9536/9916/13379/16139/49075) 100% verbatim; raw-first F1 staged 92794=16385+32768+43641 3x100%; LZFSE/LZ4/LZMA 18/18 zero
- reverse foreign->LZMESH 46/46 zero (tags ed/62/fd invalid); levels: self-E05 decodes all, ZLIB rules framing-determined
- forged single comp: minus -> forged correct-prefix (wide -1000..-1, tc1-7), plus ->0; ALPHA16-8K (tc1699) INVERTED narrow plus [+1,+2] extra 0f/0f08, minus ->0; raw single all 7 ->0; x2/0/MAX/7FFFFFFF/80000000 ->0 6/6
- forged multi comp uniform: narrow minus [-2,-1] -> sn+delta (tail divergent), plus ->0; blk1 same; raw-first all 9 ->0; MIXED (tc4 all-RAW) INVERTED narrow plus [+1,+2] extra 84/f284
- ZLIB mechanism INFERRED: raw deflate stored-copy NLEN-ignored LEN=ds0&0xFFFF chained BFINAL; 6/6 100% verbatim; LEN0->0 explains large; CMF01 accepted no-Adler
- S4.5 FOREIGN-REJECT PARTIAL (LZMESH<-foreign 46/46 + strict3 48/48 zero; ZLIB->LZMESH 11/16 false-accept); S4.7.a 1991 = instance not universal (rets 22..92794, none 1991); LZFSE-on-ZLIB NOT reproduced 0/6; S4.7.b CONFIRMED strengthen; FORGED-SIZE REFUTED universal -> 4 regimes (raw-all0 / fewtok-wide-minus / manytok-narrow-plus / multi-narrow-minus-or-plus)

### 11 MODESEL.md (present)
- walk 143/143 (cur==bend all, C1/C4-C7/C8-C12 all 1); degenerate ff/7B/8B; S3.13 cross-check A1000 same shape
- Test1 count0->RAW 81/81 (dis78 len3); forge REPEAT0 no-extra->0, +1extra->22 match1 (wasteful allowed); HUFFMAN0+empty->0
- Test2 single->REPEAT: lit 1,22,100,500,1000,5000 tok1 x101 len1,2 dis1 x29; 0/572 violations; REPEAT before Test3 (count1/2 single->REPEAT); gap 3..21 unobserved INFERRED-hold
- Test3 n<=10->RAW: 0/103 HUFFMAN<=10; smallest HUFFMAN lit11 tok24 len30 dis49; boundary 10 RAW vs 11 HUFFMAN (bin2_110 vs skew90_50 lit11); formula 8n<=n+73: 80<=83 T, 88<=84 F
- Test4 size-compare: same-n flips n11/n12/n24/n31 (entropy decides); uniform large RAW (lit256 distinct256); flip ranges tok RAW<=31/HUFF>=44, dis RAW<=37/HUFF>=49
- Test5 else-HUFFMAN 103 rows all n>=11 multi
- S5.5.b rollback UNPROVEN: 9+ suffix-only payloads exactly v>>3 padding-zero, no stale; behaviorally indistinguishable
- S3.2.a cur==bend 143/143 encoder-minimal; forge +1extra accepted, overrun rejected; S3.2.b 81/81 RAW0; S3.2.c HOLDS incl count0 (B/B2/B3/B4/D2 ->0; controls A/F/G match1); converse FALSE (suffix-only 5B all-RAW/REPEAT); S3.2.d constant-fill HOLDS table-reuse untested; S3.2.e untested single-block
- BONUS S3.11 CONTRADICTED: encoder transmits v>>3 fully (suffix_bits+1 bits), not implicit-leading; 12+ lanes exact (0x02/03/04/07/0D/19, 20/1F/3F); decoder reads sb+1 bits t=v>>3 dist=(t<<3)+low3-7; S5.6.b HOLDS above leading

### 12 TERM.md (present)
- 397 trials (R1 140 R3 216 R4 28 R5 13); streams raw1B/1KB/100KB/500KB-8blk/6blk/100KBraw/craft3raw/splices; all WALKOK; scratch 65536/1388428
- R1-A1 raw missFF: cap==written(1)->1 success-looking; cap>written->0 + silent 1B write
- R1-B1K/C100K comp missFF: ALL caps ->0 mlen0 (exact-quirk NOT firing, written==0)
- R3-M1/M2 multi comp missFF: big->0 mlen=sum-all-but-last (445176/415665); half->cap Y; blk0end all->0/0; blkNend big->0 mlen=sum-all-but-last-complete (134226/84606); prefix==decodable->Y
- R3-R100K raw missFF: exact/prefix/minus1/half->Y; plus1/double/huge->0 mlen100000; midB0 big->0 mlen=cut-5 (avail payload)
- R3-CRAFT 3raw: missFF exact->Y big->0 mlen; blkNend big->0 mlen=prefix prefix->Y; midB1 big->0 mlen=1000+997 (partial raw contributes); fullPlus00->Y
- R4: complete-trailing-comp +1B suffices (empty+nonempty identical; 1B vs 8B same 16 trials) => C7 binding not look-ahead; Rmid avail->Y avail-1->Y; CR-splice missFF+exact->1010 Y huge->0 mlen1010; RC-splice full->0 mlen100 (replay offset-sensitive)
- R5: trailing raw header incomplete adds 0 (1000 Y); payload partial adds avail (1005 Y)
- verdicts: loop-exit CONFIRMED refined (END->written; trailing ignored 6 trials; source-out->written iff ==cap else 0; written=decodable-prefix: raw full+avail, comp all-but-trailing-no-follow, partial-comp 0); exact-quirk CONFIRMED refined (cap==decodable-prefix fires 8 shapes; naive full-exact FALSE); undersized CONFIRMED (ret==cap prefix zero-signal full+trunc); 1-follow-byte gate MEASURED

### 13 PADDING.md (present)
- walk 42/42; 85 blks (78 COMP 68 non-empty+10 empty, 7 RAW); C1-C7/C8-C12 78/78; sels E00/01/05/09 enc 6/6 xdec-E05 6/6; scratch dec 65536 all enc-E05 1388428
- empty bs 10: dc=1 sb=0 0bits 8/10 => sb0 needs 0 lanes
- index: top5 plausible 68/68 vs low5 4/68 full 0/68; LSB wins via ib-formula 68/68 (MSB 18/66) + balance + low3; ib {1:3,2:1,7:4,8:1,9:2,10:17,11:23,12:15,13:2} range 1..13 (0,3-6,14-23 missing); spare zero 68/68; low3 ib7=1 4/4 (=L6 top), ib13=5,4 2/2 (=L6 top3), else 0 62/62 => OR-preserves-low3; tiny idx ib1 01..08 ib2 02..10
- S5.6.b REFUTED universal REFINED by writer: 516 lanes flip-tested 514/516 LSB-contig; extrabyte 0/516; FULL 74; pad 440 = 78 ZERO + 362 NZ (82%)
- suffix writer single-1+zeros 349/349 (dc>0 pad lanes 100%); tiny 4/4 k==sb (per16 02 k1 d16; per64 08 k3 d64; match5k 71 02 k1 sb9 d5000; incr 20 k5 d256); large 345/345; multi-flip 19/19; FULL 51 no-terminator (rule k==8 none else 1+zeros); anomalies resolved (1 multi k7 2-false, 2 noncontig 1-false each)
- symbol writer zeros 76/78 no-suffix (85% pad lanes); uniform exact 14424->1803/14352->1794; 13 NZ dc0 UNRESOLVED (C0/C1 x7 pad96, k2 x4 varied, k7 x2 single1; stale falsified; speculative explains 6, garbage plausible 9 but C0 7x systematic); 2 ZERO dc>0 = symbols-lanes (dc2->lanes0,1) not anomalies; 2 multi dc>0 symbols-lanes UNRESOLVED
- ceil SUPPORTED (0 extrabyte + 4/4 tiny + 2/2 uniform + 10/10 first FULL + 514/516 contig)
- ib=bitlen(maxlane) 68/68 (1->1 3x, 2->2 1x, 75-103->7, 217->8, 379->9, 567-970->10, 1118-2039->11, 2151-3595->12, 4287/5158->13)
- OR-top5 SUPPORTED (top5==ib 68/68, spare0 68/68, low3 6/6 data)
- i%8 SUPPORTED (singles lane0 4/4, 2-suffix 0,1, N%8=1 +1sym 72b=65+7, N%8=0 header-only 65b, balance <=20); single-HUFFMAN UNRESOLVED (min litc HUFFMAN 847); lanes1-7 order UNRESOLVED
- header lane0 SUPPORTED (extra H*65/8: H4 34.2 vs 33, H3 26.3 vs 25, H1 7.1 vs 9, H2 6.7 vs 17 w/ variance-explained outliers -8.4/-1/3.3); codelen-start UNRESOLVED (used%8==0)

### 14 S313.md (present)
- BYTES 27/27 ident; FIELDS 78/78 CONFIRM 0 CORRECT; roundtrip 16777216/16777216; determinism 2/2; sha256 4a6f55..46b4b; scratch dec 65536 enc 1388428
- F03 decoded_size 16777216 (00 00 00 01); range !=0 <=0x7fffffff; F04/F05 bo==fo==16; C4 16>=9 C5 16<=16 C6 16<16777216 C7 26<27 pass
- byteregion 7B 41 07 ff f6 ff ff 00 exact; bitstream empty 0B; flags 0x0009 modes 1/1/0/0 resv 0 all<=2
- counts tok1 len5 lit1 dis0; C8 1!=0 C9 1<=N C10 5<=N C11 1<=N C12 0<=1 pass
- cursor 1+1+5+0=7==region exact; S3.2.c vacuous pass; token 07 lit0/new0/rep0/len7esc limit7
- extra ff->u32le f6ffff00=16777206 (0x00fffff6) x3 methods; cursor 1+4=5/5 C20; S3.10.b 16777206>=255 ->5B
- match_code 16777213 match_len 16777215 >=2 legal; dist rep0 recent[0]=1 (init assumed U2); first-byte A; total 1+0+16777215=16777216==ds; END@26 len fo+10=26 0-trailing sum==input
- replay 7 steps; C13 d1<=written1 pass; C17/C18/C19/C20 pass
- unresolved U1-U14: single-build; recents 1-3/MTF/persist/restore; new1/lit-esc paths; 1B-extra/255-boundary; Huffman zero-cov; S3.11 d-count0; overlap non-discriminating; first-byte alternative; OF-02/03; rejection paths; S4.2.e bound; S5.x levels/budget/modesel/lazy/hash; S4.5/6/8; 16MiB coincidence/max-single-ds

### 15 HASHSIZE.md (present)
- 650+ encodes; walk 36/36 (9f x4sel); degenerate exact all sels; xdec-E05 36/36 MATCH
- splits N200k: F_text e00 [16385,32768,62448,62448,25951] e01 [28012,56678,107176,8134] e05==e09 ds [31973,66351,101676] (elens differ interior same total); F_mut e00 RAW,RAW,COMP,COMP,COMP e01 [16385,58147,125468] e05 [16385,59872,123743] e09 [16385,59974,123641]; F_rand single RAW all; tokenheavy/sparsemu splits; minimal multi D0=16385 all 8cx4sel
- prefix-vs-whole 544 encodes: diff_hash+K>=1 60 total YES46 NO14; all 14 NO = fallback13 + tail-merge1 w/ same-hash controls also NO; ZERO hash-attributable NO
- L9 steps: 32767 (19->20) K1 YES fd5350 outlen 5525 flat; 65535 (20->21) K1 YES outlen 10719 flat; tok/sparse smooth +1/dip-within-bucket; 131071 (clamped) K2 YES
- levels vs clamp: e01/e05 hc18 all YES-except-edge; e09 60 diff 46 YES; e00 same NOs => hash-independent; verdict no level hash-dependence
- causality 40 pairs: 38/40 YES; 2 NO = fallback single-vs-multi same-total-200k (e00); verbatim fd=100005 proof; text e05 ds identical K2 YES fd interior fo
- NOT-hash effects: fallback bisect last-single n35768 out35774 first-multi n35769 out35770 (multi>input kept vs single 35775 => compares vs single not input); tail-merge remainder 9 (8 merged 9 split, 2 boundaries l5+l9)
- verdicts: S5.7.d UNPROVEN evidence-against (steps predicted absent 11/11+15/15+16/16 YES); clamp18/21 UNPROVEN no-evidence (0/544 attributable); S2.9.b HOLDS w/ 2 qualifications else strictly FALSE (38/40 + 46/46; fallback + tail-merge); levels none
- unresolved: U1 8191 + U2 16383 untestable (need N<thresh both >D0 16385 impossible); U3 S5.3s4 exact condition; U4 tail-merge generality (9 at 2 bounds); U5 Frand trivial

### 16 DISTMAX.md (present)
- walk 40+ streams rc0 sum==input END-last incl 268MB/1GB/2GB; degenerate exact; scratch 65536/1388428; C1-C12 all 1; cursor_end==bo 12+ no-Huffman
- Q1 encoder window L4096 gain: L5 1M HIT3972 4M HIT3649 8M MISS 12M HIT2775; 2^24-1 mixed (MISS/HIT2689/MISS/MISS) 2^24 mixed (HIT2715/MISS/HIT318/MISS) 2^24+1 mixed (MISS/HIT2477/MISS/MISS); 19M/24M/2^25 MISS => lottery not ceiling; L9 2^24-1 HIT 2^24+1 HIT 2^25 HIT1372 3/3 36M/40M HIT (max D=41943040 exact) 44M/48M/2^26/2^28 MISS => horizon H in (40M,44M] encoder-only
- Q2 decoder C13 exact no-abs-cap: 4K d4101=dst ACCEPT d4102 REJECT; 33M d33554433=dst A dst+1 R; 67M 2^26-1/2^26/dst A dst+1 R; 268M 2^28-1/2^28/2^28+1/dst A dst+1 R; 1G 2^30-1/2^30/2^30+1/dst A dst+1 R; 2G natural MAX-6 A, MAX-5=2147483642 A, MAX-4=2147483643 R; round-caps 2^24/25/26/28/30 all ACCEPT when legal; d0 unrepresentable (min1)
- verdict OF-05: enforced max RELATIVE d<=written (C13) exact both sides 6 scales 4K->2G; NO abs cap below MAX-5 (2147483642 max demonstrated); theoretical ~MAX-2 untested
- Q3 k ranges table k0:1..8 ... k27:1073741817..2147483640 k28:2147483641..4294967288 k31:17179869177..34359738360; k31 point d17582522368 @67M REJECT; k<=28 each >=1 legal ACCEPT; k>=29 min 4294967289>MAX>=dst always C13-reject; k-cap vs C13 indistinguishable (no k-check evidence, simplest none); GAP representable 2^35-8=34359738360 vs acceptable ~2^31 ~16x
- unresolved: U1 horizon shape (42M x seeds); U2 d in (MAX-5,MAX-2]; U3 k>=29 path; U4 single-build

### 17 FUZZ.md (present)
- CASES 5200 pass 5200 ANOMALIES 0; empty 6; >=1COMP 3557; raw-only 1637; max blks 3; max enc 65542; orig 120928070 enc 67016228; 341.6s
- per-case walk-exact + roundtrip + determinism 2x
- flips x200: zero 62 len-same 21 len-diff 117 (silent corrupt, no checksum) other/timeout/crash/io 0
- truncs x200: zero 198 len-same 2 (both raw-only cut L-1 FF-amputated; all 6 comp L-1 ->0) => raw fills cap no-lookahead vs comp strict
- mut anomalies (timeout/crash) 0; unresolved none

### 18 APIEDGE.md (present)
- 214 matrix + ~60 suppl; 7 crashes (SIGSEGV NULL+len>0); 0 timeouts; SDK _Nonnull [APPLE-DOC]
- scratch enc 323468/1372044/1388428/8728460 dec 65536 x4; match 03-appendix
- baselines e05: encA4096=27 (hex 01 00100000 1000 1000 41 07 ff f60f0000 0900 0100 0500 0100 0000 ff) encB=79 encR=4102 (raw+6); dec 4096/4096 TAILDIRTY 0
- enc NULL: dst-NULL+size>0 CRASH even srclen0; src-NULL ok iff len0 (byte ff); src-NULL+len>0+dst0 CRASH (reads src first)
- dec NULL: dst-NULL+big+srclen0 ->0 clean (short-circuit); src-NULL+len>0+dst0 ->0 clean (checks dstsize first); asymmetries vs enc MEASURED
- src0: enc 8/8 ret1 ff all sels iff dst>=1 else 0; dec 16/16 ret0
- dst0: enc 4/4 0; dec garbage 5/5 0 + BlobA 2/2 0 (11/11)
- scratch NULL vs explicit byte-ident 4/4
- ladders: enc exact-1->0 exact+1->exact (27/79/4102); dec undersized->cap IS_PREFIX 1 (1/2048/4095), oversized->truth tail 0 (3/3); enc oversized tail 0 (4/4)
- overlap: enc 4/4 ident incl in-place; dec same/+1 ->0 crash-free fail-closed
- unaligned 7/7 ident no-requirement
- enc too-small staging: 0-8 untouched; 9 hdr (tag00 gold); 11 +41 07; 12-15 11B+AA; 16-25 16B byteregion+AA; 26 true-prefix tag01; >=27 success; stages 9->+2->+5->+10->+1 all-or-nothing; R raw 5,6 untouched 4101 DIRTY
- garbage 100/100 ret0 crash-free; 7/100 DIRTY@0; 13/13 raw-tagged msb0<=>DIRTY msb1<=>clean; tiny-dst dirty->cap clean->0 (dst1 5/5 vs 2/2; dst16 same; dst64 4/6); guard bit31 INFERRED (copy-then-fail trunc)
- selector: dec e00/01/05/09 all 4096 ident (ignored); enc B 8k/64k/256k e00 4680/37138/148186 e01 78 e05 79 e09 79; e01 beats e05/09 by 1B 3 sizes (monotonic FAILS); e05==e09 bytes ident; R all-equal; A8192 all 27 (e00 hash differs)
- both-NULL 6 rows; verdicts 10; unresolved: 1B-cause, R-4101 bytes, dec-overlap-far, garbage thresholds, wrong-size scratch, x86 signals, multi-block ladders, threads

### 19 LAZY.md (present)
- t0 A100 COMP22 tok1(07) len1(5a) lit1 dist0 rep0 mlen99 1+99=100
- n0 100B rand RAW106 (+6); n1 AB50 COMP24 lit2 tok1(7f) len1(41) dist1(01) lit1 new d2 mlen98 1+1+98=100; b1 115B COMP93 lit65 tok1(ff) len2 dist1(16) lit64 new mlen50
- backext k0-10: lit_run 79-k mlen 50+k enc 109-k; tok ff dist18 bs5; NO cap at 7 in direct-find path (hash hits); S5.8-step2 collision-forced OPEN
- long-match 38/39/40/41 BLOCKED OPEN (no baseline deferral; overlap forces early take)
- lazy deferral: 8/9 vs 30 hashed NO greedy (lazyA/B s0-2, L5==L9); 3 vs 30 fresh->fresh YES (lazyE 1t); 3 vs 30 fresh->rep0 YES (lazyD 2t); 3 vs +2rep0 YES (lazyF step7 CONFIRM); rep1 L4 vs rep0 L30 NO rep-fast-path (lazyC 4t)
- deferral threshold between (3 defers, 8/9 greedy); +2 hashed OPEN; L9==L5 on lazyB (search not cause)
- min fresh: 3,4,5,6,7,8 taken mid-input w/ 9B look-ahead (minmid/L4-8, lazyA8/B7/C3/D3/E3); 6/7/8 near-end remaining<9 NOT taken -> lits + dummy L2 rep0 (min2_L6/7/8)
- S3.9.c REFUTED-as-length-floor; 9 = remaining-input look-ahead gate INFERRED (8-vs-9 remaining contrast)
- dummy terminator: lit fills ds exact, L2 clamped 0 out (1+64+50+26=141==ds)
- rep fast-path immediate CONFIRM (lazyC rep1 L4 vs p+1 rep0 L30; t0 rep0 L99); fresh immediate OPEN

### 20 RECENTX.md (present)
- ~40 encodes walk exact; shapes 1xR/25xC/[C,C]/[C,C,C]/[C,R]/[C,R,C]/[C,R,R]; prefix-causal base[:9836] stable 12 ext; thresh run21 RAW run22 COMP
- decoder init PROVEN 1,1,1,1: rep0/1/2/3 toks 07/0F/17/1F all ret15 A*15; sanity new d1 ret39
- encoder init: D1-first run22/23/100/1000 tok07 rep0 dc0 => [0]=1; D2..D8-first per2-8 ALL new1 dists 01..07 dc1 (toks 7F/BF/FF...; no 2..8 in init); 2nd D1 after 1 new tok2=4F rep1 => [1]=1; 3rd D1 after 2 new rep2 => [2]=1; 4th D1 after 3 new ALL-new d2d3d4 (D1 sym00 NEW not rep3) => encoder avoids rep3, [3] encoder-unobservable
- run_then_d2 07BF: after rep0 D2 still new (sel0 no-op)
- decoder MTF PROVEN: sel0 no-op (A0 A0 00 then 0F=d2 + 17=d1); sel4 shifts 4 (after 2,3,4,5: 5/4/3/2 4/4); sel4 drops [3] (after ..6: rep3=3 4/4); intermediate I1 rep1->rep1=4 ([3,4,2,1]) I2 rep2->rep1=4 I3 rep2->rep2=3 I4 rep3->rep3=3 ([2,5,4,3]) 4/4; 6-tok chains
- encoder MTF: same-D rep0 (7A87 dc1); depth1 rep1 (74F98F); depth2 rep2 (74F9FA97); depth3 4distinct ALL-NEW dc5 (rep3 NOT used); evict 5distinct ALL-NEW dc6 (ambiguous, decoder disambiguates drop); rep3 sweep 0xE05 200t (new878 rep050 rep151 rep271 rep30) E01 60t rep0-only E09 60t (rep26/033/118/30) => slots 0..2 only (L1 rep0-only); decoder slot3 forge-only
- consumption #new==distc 20+ RAW (mix1 b0 2/2 b1 0/0)
- xblock persist: decoder forge B0+B1 rep0 dc0 ret65 d2-continue MATCH (reset MISMATCH); encoder mix1 b0 [D,2,1,1] b1 CF rep1 dc0 lit3641 match191 rt-match => d2 across boundary (reset-intent would mis-decode); L1 mix1 b1 C7 rep0 2nd point
- raw restore: decoder forge C+R+C rep0 ret85 d2 MATCH persist-untouched; encoder [C,R,C] found (b0 HUFFMAN unreadable, b2 ALWAYS new 7 suffixes) => restore required-consistent, no direct rep-across-raw; [C,R] tails + [C,R,R] verbatim; structural note (raw only small-tails/large-random; b0 HUFFMAN when big; 60-trial search)
- unresolved: U1 enc init[3] (decoder=1, 0/1400+ toks); U2 enc slot count 3v4 (new-safe either way); U3 enc rep-across-raw (decoder proven, enc inferred); U4 HUFFMAN rep incl rep3 (RAW/REPEAT scope)

### 21 MINMATCH.md (present)
- walk 400+ exact single-comp RAW/REPEAT; scratch 65536/1388428; determinism True
- gain E05 D512 H256: L1/2 miss (07c0 tc2 dc0); L3 HIT (07e1c0 tc3 dc1 len3) gain -5; L4-7 -4..-1; L8 break-even 0; L9 +1; L10-32 +1/L flat 581; L33 STALL 582 (len31 esc +1B); L34-40 +1/L; modes [0,0,0,1] d37 bs5 on hit
- step=L3 decision; break-even L8/9; prior "no gain <=8" = break-even NOT decision; fresh 3-7 taken despite -5..-1; no step 14 (5 seeds); stalls fresh L33 + rep L9
- multi-seed L3/4/5 hit 19/20 (miss 101/9999); L8/9 20/20; miss gap-dependent 10/10 flip => eviction not rule; near D10-48 min 3 floor 3 D<=512
- rep: L0-1 miss tc3; L2 HIT 07ffc0c0 (rep0 len2 NON-TERMINATOR + terminator c0); L3 07ffc1c0; L4-8 c2-c6; L9+ c7 esc; gain L2:0 L3:+1 +1/L; E01 rep IDENTICAL (rep0 min2 both); rep1 L2/3 miss L4 hit (0a) D512-16K (rep1 min4, 1 seed; L3 hit as FRESH dc2); far rep0 D4096 L2-4 miss L5+ truncated => eviction
- fresh 3 vs rep0 2 differ (rep byte-compare reaches format min)
- levels D512: E00 tc1 c0 always NO matches; E01 L1-5 miss L6+ hit (step6 stable 6/6); E05 step3 E09 ident (L3 -5..L9 +1 same toks); grammar same shape (E01 L9 e7 == E05 L9 e7) => finder/rule not grammar
- distance clean B-gaps E05: L3 D<=4095 hit D>=4096 miss (exact 4095/4096); L4 <=65535/>65536; L5 <=1048575/>1048576; L6+ @16M hit L40 @20M hit (>20M); E09 same tiers; E01 L<6 never L6 @512/1M/16M hit no-tiers
- RULE D<16^L i.e. distbits<=4L (L3<4K L4<64K L5<1M L6+<=window); E01 L>=6 full-window; E00 none
- random-gap EFFECTIVE (eviction-confounded): D64-512:3 D1024:5 D2048:9 (0/10@8 10/10@9) D4096:~15-16 D8192:~32-40 fuzzy (L32 7/10); non-monotonic D6144<=13<D4096 + fuzzy => eviction; far short rejected despite +25B (D8192 L30) => hard-rule/finder not cost; E01 far D2048 L9 miss/L15 hit D4096+ miss
- S3.9.b CONFIRMED+EXTENDED (c0 terminator +2-trunc every multi-tok + real rep0 L2); S3.9.c REFUTED (fresh 3-8 emitted; step 3 E05/09, 6 E01; 9=break-even; 8B-hash/9B-lookahead false as stated, multi-hash INFERRED)
- mechanism: multi-hash (3B+longer; E01 longer-only E00 none); eviction stochastic + truncated; parser D<16^L; rep0 direct min2 level-indep; size-only conflates decision/break-even/eviction
- unresolved: rep0 far clean-gap min; rep1 =4 (1seed) rep2/3 untested; E01 hash shape; window >20M; 14-step text untested; eviction model; lazy interplay

### 22 HASHWORD.md (present)
- framing 100+ N0-313 walk exact; thresh 16A RAW22 21A RAW27 22A COMP23 (21/22); toks RAW/REPEAT per S3.9/10/12
- lattice P32 N64 D32 XOR@k: k1-3 single miss (t0 fd/fc/fb NEW 31/30/29; litc33/34/35; enclen 61/62/63); k4+ double hit (t0 e1/e2.. NEW 3/4.. + t1 rep0 28/27..; enclen 63); random-P32 control k1-5 same
- verdict width 3 (1..3 break start-hash, 4+ preserve)
- pairs carrier200+P9+P9' N218 XOR@p: exact 40B tc2 t1 e7 NEW9 full-hit; p1-3 43B tc2 t1 c0 trunc (prefix 0/1/2 miss, suffix 8/7/6 miss rem<9); p4 48B tc3 t1 e1 NEW3 (prefix3 hit loses +5); p5-9 47/46/45/43/42 NEW4-8 (prefix hit loses +4..+2/tie/wins)
- verdict 9 positions matter full-9; prefix iff first-3 same (p>=4) + rem9; suffix never (rem<9)
- fresh middle rem>=33: L1 miss L2 miss (3rd differs) L2+GAP0=2 HIT e1 NEW3 (TEST2+GAP1) L3 HIT e1 NEW3 (4th differs) L4/L8/L9 HIT (lose/lose/win) => fresh min 3 width exactly 3
- fresh rem sweep L4: rem8 miss 65B dc0; rem9 HIT 70B e2 NEW4 (loses +4); rem10/14 HIT => look-ahead exactly 9
- fresh end rem=L: L4/L8 miss (HUFF lit L8) L9 match => end-9 = look-ahead not hash
- rep end rem=L D32: L2-8 miss (L8 wins -8 yet rejected) L9/12 HIT c7 => end gate 9
- rep middle rem>=33: L1 miss (format min2) L2 HIT c0 L3 c1 L4 c2 L8 c6 L9 c7 => rep min 2
- rep rem sweep L4: rem8 miss rem9 HIT c2 rem10 HIT => rep look-ahead exactly 9 (parser not hasher, rep memcmp)
- contrast fresh hash3+LA9 greedy-losing; rep memcmp+LA9+min2; no 8B evidence (3B superset)
- S3.9.c: 8B REFUTED sole-width (width 3); 9B-LA CONFIRMED both paths (65v70 + 81v80); min9/never<9 REFUTED absolute (middle 3-8/2-8 taken; 9 emergent at-end rem=L)
- unresolved: 3 hashes (only 3B proven; 8B additional not ruled out, redundant); greedy cost model/lazy thresholds; k24-29 RAW vs k30 COMP non-monotonic (hash-sizing? lazy?); HUFF@litc41 pay threshold; level dependence (E05 only); D>32/eviction scale

### 23 SUFFIXLANE.md (present)
- 71 streams walk 71/71 sum==len; 58/58 C1-C12; cursor leftover 0 58/58; 47/47 ib==bitlen(maxlane) brute-unique; ib {1,2,10} spare [6,25] never<5 (48); 11 EMPTY 0-tracked-bits; scratch 65536/1388428
- S3.5.b i%8 CONFIRMED: 30+ single->lane0 only; dc2 M1 lane0=09 lane1=0d; M1b REPEAT 0x1b lane0=0d lane1=0e (same sym distinct vals); dc8 M2 lanes 0d..0e 1B each ib1 pay8 8/8; dc9 M3 suf8->lane0 0x75; dc19 M4 lens [2,2,2,1,1,1,1,1] suf16/17/18->lanes0/1/2 no-disc@16 replay 602/602; dc46 M5 HUFFMAN restart exact 8/8 (bits 356/158/163/155/150/159/133/146 -> 45/20/21/20/19/20/17/19) replay 33500/33500; global-continuation dies Kraft 1280
- S3.6.b separate-suffix-pass CONFIRMED INFERRED+chain (nosym bit0 exact; HUFFMAN [hdrs][syms lane0-run][suffix lane0-run]; interleaved desync over-read refuted; 11/11 replay incl 2655+1822)
- S3.11 bit-order LSB-first low-v>>3 CONFIRMED: lane=(v>>3) LE truncated (100->0d 1000->7d 5000->71 02 8185->00 04 32761->00 10 1048569->00 00 02 16777209->00 00 20); 100% recon + replays
- reader (sym=(sb<<3)|low3, d=(8<<sb)+low3+8*suf-7) CONFIRMED: (sb,low3) match v=d+7 planted sb0-21 d2..16777209 (2^k-7 k3-24 swept); d1->rep dc0 (init 1s); recon==d + dc2655 replay
- writer (S3.11.a low-sb + S5.6.b pad-zero suffix) REFUTED: lanes hold FULL v>>3 (sb+1 bits) ceil(sb/8) flush; 14/14 bit-sb SET higher-zero; d2041 sb8 [00] cut d524281 sb16 [00 00] cut; M3 0x75 proves overwrite mask+assign (sb+1)-field @cum-sb advance sb (OR predicts 7d spec 35)
- observable rule: field sb+1, advance sb, flush ceil(tracked/8); last-top survives iff tracked%8!=0; above-zero; reader impact NONE (sb-read + formula correct); byte-ident MUST reproduce; mechanism INFERRED
- batch-16 continuity CONFIRMED number UNPROVEN (no disc @16/17/18; refill-need M5 worst 16/17/28/19 <=57; analytic 2x21=42<=57; literal 16/40 no static mark)
- side: S5.5 match (dc1 REPEAT, <=10 RAW, skewed HUFFMAN); S5.3.a terminator c0 OVERHANG+2 per-block clamp 13319->13317 (S4.4.b needs per-block clause); step-4 fallback (524281 rand+1match -> single raw); grammar/MTF/first-byte replay 11/11
- unresolved: U1 batch 16/40; U2 symbol-lane pads; U3 ib {3-9,11-23} + OF-04; U4 sb>=22 (d>16M); U5 resv/mode3-7; U6 quirk cause; U7 parser small-D

### 24 PARITY.md (present)
- builds host macOS 27.0 26A428 (/usr/lib, 83 imgs) vs sim iOS 27.0 24A434 (RuntimeRoot cryptex, 48 imgs); both scratch 65536/1388428; sels E00/01/05/09 accepted; parity_probe.c host+sim; simctl spawn only
- byte-ident E05 25/25 0 divergences: degenerates 0/1/2B (1/7/8B); 21B stored 27B; 22B comp 23B; 1K run 27B; per2/3/4/8/16/64 29/30/32/36/49/97B; 4K text 281B; 1K binary 289B; 4K rand 4102B; 4K a2 797B a4 1432B; 4K zeros 27B; 4K sparse 83B; 10K d9K-repeat 703B; mixed 16K 10224B 32K 23884B (2blk) 64K 50911B (3blk) 100K 79456B (3blk) 200K 162073B (5blk); sha256 table host==sim triple-oracle
- selectors E00/01/09 x 05/12/14: 9/9 ident file-cmp; RT-E05 9/9; xdec 9+9/9; E01 case12 260B < E05/E09 281B non-monotonic (both agree)
- xdec matrix 100/100 + sel 18/18 + local RT 25/25 both
- supporting: degenerates exact hex; thresh 21 tag00 22 tag01; determinism 25/25 + 25/25; walk 50/50 (multi 2/3/3/5 ident; case14 single raw)
- verdict HOLDS-ON-BOTH (encoder bitstream E05 25 + sel spot + xdec); closes CR-035 sim-vs-host OPEN

### 25 PALPARITY.md (present)
- legs host27 26A428 vs sim26.5 23F77 (palparity-265 dedicated, simctl spawn); 26.5 dylib 961088B sha5b66dd..f54e nm621 ctrl1 Pal11 (7f+rep_distance/4/8/maxDistance) Msh0; 27.0-sim cache-only not extracted
- accept set IDENTICAL 16/16 (E00/01/05/09, rest enc0/scratch0)
- delta table 23 cats: scratch enc 323468/1372044/1388428/8728460 IDENT; dec 65536 IDENT; corpus 23/23 hex IDENT; LEVEL sweep c08 E00=37716 E01=107 E05=E09=116 IDENT; walk 23/23 IDENT; framing IDENT; footers 16blk IDENT; multi c21 3blk c22 19blk IDENT; TRUNC 8x0 IDENT; BADTAG 5x0 IDENT; SHORTCAP 6 (capx4/fullx2 prefix-ok) IDENT; FOREIGN 8x0 IDENT; CORRUPT (0/65536+54B-prefix/0) IDENT; FORGED 6vals (0,1,0,0,0,0) IDENT; RESFLAG 5/5 ignore IDENT; RESMODE 20/20 reject IDENT; RESBIT31 reject IDENT; RES2 HUFFMAN (ignore/rejectx4/reject) IDENT; DECSEL E-fam ok 65536x4 0x100/0x0->0 IDENT; xdec 4/4 IDENT; determinism IDENT; wide-sweep 2 diffs out-of-codec (D1 zlib-dec-scratch 131072 vs 131216 +144; D2 0xD00/01/05/09 accepted es10907568 ds35424 enc148 vs all-zero LZRAVEN-absent)
- Pal/Msh codec delta ZERO
- bytes 23 corpora table (0/1/2B, 21RAW27B, 22COMP23B, 1Krun27B, 64Krun27B, 68B-text74B-raw, 64K-text116B f0002, rand1K1030B rand64K65542B, perAB29B, per4-4K32B, zeros27B, dupdist8252B f0208, text256K116B, a16K5264B f0412, per64-8K160B, run16M27B, text1M116B, rand256K262150B, mixed192K65681B 3blk, matchfar1M1048704B 19blk); full-diff 2920706B zero-content-diff; flags 0000/0002/0009/0049/0090/0200/0208/0412; c18 27B S3.13-class
- resbits: hi-ignored (5/5 RAW/REPEAT + HUFFMAN 1000/F000); mode3-7 reject 20/20+4/4; bit31 reject raw+comp; tok0 reject
- decsel: E-fam ignored-inside, 0x100/0x000 ->0
- side: S4.7.a NOT reproduced c08 (zlib->0 BOTH legs, payload-dependent); LZ4-0x402 enc0 both; lzma~zlib-fam
- INFERENCE rename-only no-bitstream-change (11 Pal + 23/23 + scratch/sel/levels); falsifier none in ~2.9MB + 100+ probes
- unresolved: sim27 leg; 27.0 Msh symbols/tables; rep_distance*/maxDistance bytes; >64K raw-only multi-raw rule (16385/32768/62448 in c22); false-accept shape; D1 cause

### 26 TIEBREAK.md (present)
- walk all (0-1000B runs, periods, rand, text, ties n35-146) MATCH; scratch 65536/1388428; 21 RAW27B 22 COMP23B (0049 tok1 len1 lit1 dis0 EMPTY)
- small COMP RAW/REPEAT readable; dist<=8 sb0 EMPTY exact d=1+low3; p2-8 sym=p-1 EMPTY; p9/10/12/16/20/24 syms 08/09/0B/0F/0B/0F (sb1); p12/p20 share 0B (suffix differs)
- suffix widths CONTRADICT S3.11.a: s1 payload 02/03 (2b suffix+1), s2 04 (3b 00+1); encoder sb+1 bits s>=1, 0 s=0; decoder width OPEN
- terminator len2 rep0 CONFIRMED trailing-lits (overrun ds+2 e.g. 79->81 OK) => decoder clamps to decoded_size (clause absent PtA 1-1001)
- Q1a/Q3 same-pos two-new tie: L25 D26/D25(s10,s2)/D51(s12,s2) same-cost n77 -> NEAR sym10 (lanes 04 04 = D26+D25 not D51=07); far+1/far+26 ignored (far51 -> separate T2); L27 NEAR sym12; determinism 10+5xproc
- verdict NO TIE OCCURS (far not candidate; single-slot most-recent; >26B-bias implausible)
- Q1c/Q2/Q3 lazy p-vs-p+1 equal-gain: TieA s1 (9@D21 vs 10@D12) -> M0 CURRENT; TieB 10v11 -> M0; TieC s2 (9@D34 vs 10@D25) -> M0; ctrl M1+1 -> M1 lazy; ctrl M0-better -> M0; determinism 10+5xproc
- verdict EXACT TIE -> CURRENT (strictly-greater to skip); direction first-found WINS over smallest-distance (D12<D21 x2, D25<D34) + most-recent-pos 3/3 (D1<D0 forced layout)
- Q1b match-vs-lits: D12 s1 L5/6 NOT L7-10 TAKEN (thr7); D8 s0 L5/6 NOT L7 TAKEN (sym07; rule not cost); D40 s2 thr7 (sym17); D200 s4 L6 NOT L7/8 TAKEN (sym27); D1000 s6 L7 TAKEN L6 NOT BUT accidental len3 new D672 TAKEN pos978 (OPEN anomaly)
- verdict fresh L>=7 take / L<=6 skip s0-s4, no-tie jump; CONTRADICTS S3.9.c min9/never<9 (7,8 observed); finder <=7B or multi-hash (S[0]!=F1[0] taken)
- Q3 lattice: same-sb buckets (s1 9..24, s2 25..56; s+1 bits s>=1); same-sym 2+ dists (0B: d12 suf0 / d20 suf1; 02 vs 03); same-pos moot (most-recent); p-vs-p+1 CURRENT 3/3
- rules R-TB1 single-slot most-recent; R-TB2 skip iff gain(p+1)>gain(p) strict; R-TB3 L>=7 take L<=6 skip; R-TB4 terminator + clamp; R-TB5 suffix sb+1 bits s>=1 (enc; dec OPEN)
- unresolved: U1 D1000 len3 accident (structured retest + suffix decode); U2 decoder suffix width (33+ same-sym REPEAT test); U3 rep-vs-rep/new ties IMPOSSIBLE (argument, second-S updates recent); U4 hash lengths (<=7B or multi; 7B-hash vs 4B+min7 inseparable); U5 min9-vs-min7 (gain-step vs taken/not; level sweep out-of-scope E05-only)

### 27 DISTCOST.md (present)
- enc.c/walk.py/extract.py own; walk 10 vectors exact (+6 raw, 1M-zeros 27B); ~250 blks balanced; 40+ fresh dists 100-500000 exact; first-byte+MTF replay confirmed; zeros filler (rand->raw unusable); determinism+roundtrip
- Q1 near-vs-far EQUAL L20: 54/54 NEAR (near1000 x22 far incl straddles 1017/2041/4089/8185/16377/32761/65529 same-bucket ladders; near100 x8; L12-64 x6); no far win, no 2^k effect; tie-break most-recent=cheapest
- Q2a same-pos NO tradeoff: Ln20 vs Lf20-64 (dL0-44, 12 pairs dsb0-7) 174/174 NEAR mpos p2 mlen Ln; Ln12 vs Lf20-200 (dL+188 17x) 5/5 NEAR; far-isolation 5/5 found (to 100K); sub-thr (1000,5000): Ln5/6 -> FAR@p2 (30/64) Ln7 -> FAR@p2+1 SKIP (Lf-1) Ln8/9/10 -> NEAR@p2
- INFERRED chain>=2 most-recent-first first-len>=7 wins NO-compare NO-cost (explains Q1/Q2a/fall-through/Ln7-skip/Ln>=8-stay) 180+ pts 0 exceptions; adequacy T=7 exact (6 falls 7 stops); 8B fresh TAKEN (tension S3.9.c note)
- verdict same-pos degenerate (no indifference curve; "scores by dist-cost" FALSE same-pos)
- Q2b lazy+1 COST CONFIRMED steps d+7=2^k: Ln7 trick (p2+1 near-6 inadequate -> far surfaces); flip=min-Lf-SKIP: near1000 far<=8184 flip Lf10 (next9 d+2) far>=8185 flip Lf11 (next10 d+3); edge EXACT 8185=2^13-7 (8184->10, 8185/6/7->11 single-dist resolution)
- flip table: dsb0-3 -> d+2 (11pts); dsb4-7 -> d+3 (9pts); dsb8-11 -> d+4 (4pts (100,20K-200K)); dsb12 -> d+5 (1pt (100,500K)); 25+ flips (3-8 encodes each)
- INFERRED skip iff 4*(lenN-lenC) > sb(far)-sb(near)+4 STRICT 25/25 + 3/3 held-out + edge-predicted; strictness via dsb8 d4-not-d3 (12>12 false); cost = suffix_bits steps (d+7=2^k NOT bitlen(d) 8192-vs-8185 MEASURED)
- verdict lazy CONFIRMED (+1 hash prices Dsb vs 4Dlen+4 penalty; form INFERRED Ln7-forced current-len untestable)
- Q3 rep discount INFINITE: rep0-equal REP sel0 (20/20 gap21); rep1-20 vs fresh4000 L30-100 REP sel1 4/4 mlen20 (+80 never wins); rep7 STAYS vs fresh7 SKIPS 15/15 fars; no fresh-win threshold; "rep always wins" SUPPORTED same-pos rep0/1
- S5.8: step1 SUPPORTED (rep0 zg + rep1 4/4 + far2000 STAY vs 15/15 SKIP; no lazy after rep); step2 OPEN (no preceding lits); step3 INDIRECT (t3 hash1978 fresh beats rep1-1 vs t4 hash20 rep1; order H>39 before rep? single-pair weak) direct OPEN (shadowing Ln7<39); step4 CONFIRMED +1 (suffix_bits strict 4Dlen>Dsb+4; no-cost same-pos); step5 OPEN (no rep0@+1); step6 REFINED (+1 SAME first-adequate chain, near-6 falls to far; penalty +4 here, +5/+8 unprobed); step7 OPEN
- INFERRED order H-probe -> H>39 take-fresh -> rep0? -> rep1+? -> else-H -> lazy (S5.8 order INCOMPLETE as-written; weak single-pair)
- theorems: through-match (equidistant+rep0 => prefix absorbed; break iff p0 covers t3 or zero-gap); shadowing (adequate>=7 most-recent hides older); separation-impossible (rep0-vs-fresh-longer, hash>39-vs-rep0 CONSTRUCTIBLY UNTESTABLE)
- xsel Ln8/Lf64: E09 ident E05 (127B 7toks; no L9 diff); E01 differs (9toks; len6/dist71 + len6/dist15 taken; T-lower/faster; first-adequate holds); E00 lit-only tc1 dc0 (extractor refuses HUFFMAN)
- unresolved 10: step2/step5/step7 designs; step3 direct; >39-vs-rep0; rep0-vs-fresh-longer; lazy dsb>=13 (to 501K done; predict d5 @13-15 d6 @16+); formula uniqueness (Ln7-fixed); sel generality (T7/curve E05-only; E01 takes 6); mixed raw+comp (single-block only)

### 28 LEVELPARSE.md (present)
- framing 44/44 (11ix4sel) sum==in END-0 match1; degenerate ff/7B/8B; thresh 21 RAW 22 COMP; scratch dec 65536 enc 323468/1372044/1388428/8728460; E09-E05=7340032=(2^21-2^18)*4 (u32 tables 2^18/2^21 INFERRED); E05-E01=16384=2^14 (extra state OPEN); E00 small no-hash
- replay exact 6 vectors (run100 E05 07 mlen99; per8-10K E01 ff lens04.. dist8; text1k E05 e1/ff dists31/45 + lanes 04..08 ib1; text1k E01 ff dist45; mixed20k E05 ff/4f/c0 dist12 t1-rep1 vs E01 ff/7f/c0 dists12,1 t1-new SAME-value-diff-coding; terminator c0 5000+2 clamp rule block_start+ds (S4.4.b underspecified; e00 15999+2 too); stop-bit suffix+1+zeros (02/04/06 + 0x79/18 12b suffix2169 d50120 bit12=1); C13 post-lit (dist8 out1->8))
- Task1 L1-no-lazy: 13/15 clean (L1 p9@far+rem vs L5/L9 q20-100@near +1lit; L1-ctrl p9 proves find; RAW VERIFY; enc diffs 400/398 399/397 440/438 420/418); 2 OPEN (s31 p-extended-41 accident gap1-last==X; T3 gap50-10 5/5 no-defer all-levels + boundary 40-47T/48F/49T/50F non-monotonic same-sb p129-139/q71-81 not-cost not-backext => hash-collision@+1? OPEN)
- verdict L1-no-lazy CONFIRMED 13 paired; L5-lazy CONFIRMED; L9==L5 15/15
- Task2a rep0-2B CONFIRMED both (2-8@20 rep0 c0-c6; rep0-2@24 beats hash-20@50 3 seeds rep-first S5.8-step1)
- Task2b single-hash: hash-min L1=6 vs L5=3 (short_test d60/d30: 2 neither; 3/4/5 L1-miss/L5-find; 6+ both; fuzz s1018/21/22 wild); rep L1-rep0-only vs L5-rep0/1/2 (REP0 12@12 both; REP1 15@30 L1-new vs L5-rep1; REP2 15@50 L1-split-8+7 vs L5-rep2; REP3 4-40@70 BOTH-new even 40; rep1_short 2 miss-both 3 L5-new-hash 4/5 L5-rep1 6+ L1-new/L5-rep1) => "three rep slots"=0,1,2 (not 0-3); mixed20k t1 new-vs-rep1 confirm; candidate same-p controlled 0/5 diff (both most-recent) vs wild s1025 1 diff (L1 6@90 vs L5 22@451 OPEN)
- verdict Task2: rep0-2B both CONFIRMED; single-hash CONFIRMED (L1-min6/L5-min3 + rep0-only/rep0-2; "three hashes" count OPEN >1 only)
- Task3a +1-full 0 evidence: fuzz 0/60 + 0/80 + 0/6 long + 0/10+ far + targeted p9/q5-shapes ident + traps 15/15 L9==L5 => 0/150+ diffs (penalty-+4-explains OPEN / clause-unproven)
- Task3b table-size CONFIRMED behavioral: L9-only steps 16382->16383 (L5 SAME 9458 / L9 DIFF 9983v9993 dec 4720v4725B enc7738v7704 d34; 1B-suffix 9KB-earlier), 32766->32767 (SAME / DIFF 9993v9996 +1B-content enc15199v15206), 65534->65535 (SAME / DIFF len4725v4726 enc29781v29756 d25); controls 16384->16385 SAME/SAME, 40000->40001 SAME/SAME; L1 SAME@steps; L0 trivial/no-effect; formula S5.7.d SUPPORTED (18->19@16383, 19->20@32767, 20->21@65535 +2 stabilities; 8190->8191 trivial; >131070 stable); far-retention to 5M both find (279@1M 293@2M 459@5M; no miss; bigger=speed not correctness)
- verdict S5.7.c: L0 SUPPORTED (ratio OPEN); L1 CONFIRMED (rep0-2B + single-min6 + rep0-only + no-lazy-13); L5 CONFIRMED-except-count3 (rep0/1/2 + min3 + lazy-13 + 2^18-stability); L9 SPLIT (+1 OPEN 0/150+ / 2^21 CONFIRMED + formula SUPPORTED); S5.7.d CONFIRMED-L9 (breaks) HOLDS-L1/L5 + within-step (S2.9.b HOLDS-in-step BREAKS-across L9)
- unresolved 9: gap1-48/49/50; S3.9.c-min9-vs-6/3 (cost-dependent? far-sweep needed); s1025 candidate; +1-zero-evidence; E05-E01-16K; rep3-never (>40? 100+?); L0-ratio-0.53; three-hashes-count; far-350K-raw-vs-400K-find (block-economics)

### 29 METAEDGE.md (present)
- scratch 65536/1388428; corpus 29 inputs; enc 29/29 E05; own framing/lane/header/replay
- walk 29/29 exact; 37 COMP + 5 RAW; C1/C2/C4-C7 37/37; 21 blks >=1 HUFFMAN; 68 HUFFMAN hdrs (lit21 tok19 len13 dis15); lane-index 31/31 ib1-12 (tiny1 large7-12); 6 empty-region 0-HUFFMAN; byteregion slack0 37/37; meta Kraft==1 k10==1024 68/68
- S3.8.d degenerate CONFIRMED 12/12 (meta nz2 both-len1 pair (in-use,0) in-use 3/4/5/6/7 = log2(8/16/32/64/128)); 5 minimal two-valued genuine (rand2 [0,1] rand4 [0,2] rand64-tok [0,1]); nz1 0/68 (never emitted); in-use=0 sub-case UNOBSERVED + dead-branch proof (HUFFMAN-count>0 needs nz-main; count0 always RAW; forged all-0 rejects M8/M9 dec0) => decoder-no-special-case HOLDS via S3.7.c; pair-choice OPEN
- meta limits: 748 vals {0:411 1:68 2:70 3:81 4:86 5:32} max5 gt5/gt7 0 (encoder-cap-5 HOLDS 68); field-6/7 decoder-accept OPEN (Kraft-confounded); gb popcount 1-32 (0/68 zero); forged gb0 ->0 3/3 (S3.8.a CONFIRMED decoder); gb+1bit31 ->0 2/2; gb-1bit0 ->0 2/2
- used=8pc EXACT replay-proven 29/29 (used+8 ->21/29 8-fail; used-8 ->21/29 SCATTER-SHORT 8; used=pc ->0/21); main-Kraft==1 68/68 only exact-used
- packed start lane0 CONFIRMED: weak 68/68 start0; rotation SAME 12/68 (=degenerate) DIFF 56/68; replay start0 29/29 vs start1-7 21/29 (same 8 HUFFMAN fails: rand128-silent + 7 hard C13/15/17/escape); sym1 21/29; suffix1 16/29
- per-header 68-row table (cnt/metaMax/metaNz/gb/pc/used/pkR/mainMax/mainNz/rot); main-max-10 reached #3/#61/#62 (S3.7.a cap MEASURED)
- mutations M0x3 healthy; M1 trunc50% ->0; M2 gb0 ->0 3/3; M3 +bit31 ->0 2/2; M4 -bit0 ->0 2/2; M5 meta-Kraft-break ->0 2/2; M6 RAW-payload-flip ->50000 silent-1B-diff; M7 lane0-lastbit ->50000 IDENTICAL (unread zero-pad S5.6.b-consistent); M8/M9 packed-all0 ->0 (own agrees main-kraft-fail)
- side F1 block-end clamp INFERRED (29/29 needs clamp; 21/29 w/o; 11 blks last-match 2->0 never-partial/mid/lit; dists 1..22997); F2 tiny-bs = RAW/REPEAT suffix (6 blks rs5-6B ib1 psz1-2; suffix-pass unconditional sb>0; suffix_start1 fails 13/29); F3 lane-tail unread MEASURED (M7 ident)
- unresolved: U1 meta-6/7 accept (0/748; synthesis needed); U2 +1-pair (encoder-dead, no spec impact); U3 ib13-23 (max12; OF-04); U4 RAW-first HUFFMAN-later start (implicit covered, replay confirms); U5 single-build

### 30 S34EXACT.md (present)
- trigger sum(block_lens) > input_size strict (sum EXCLUDES ff) <=> ENC_incl_ff > input+1; kept iff sum<=input; S5.3-step4 CONFIRMED modulo ff-accounting
- V1: kept-max ENC==IN+1 (D+1 sum==IN): 2blk 43x e00 + 30x e01/05/09 (45000->45001 R16385+C28615; 44650->44651 C28265); 3blk R+R+C 78595->78596 (D+1) ..78600; discarded-min loop+2 INFERRED+chain-validated (44833: bl28444 S4 loop44835=IN+2 final44839 vs neighbor 44834 D0; 78594: loop78596=IN+2 final78600 vs 78595 D+1); no kept multi D>=+2 (2blk sweeps max+1; 3blk max-2; single max+1 run22); T=IN+1 ENC / T=IN sum; gap 1B; ENC>=IN FALSIFIED (D0 kept); ENC>IN FALSIFIED (D+1 kept); CONFIRMED discard iff ENC>=IN+2 <=> ENC>IN+1 <=> sum>IN
- V2: vs-input CONFIRMED; vs-input+6 FALSIFIED (loops+2 <=IN+6 discarded); vs-first-raw FALSIFIED (kept >> first-raw); single-raw = IN+6 exact payload-ident
- V3: per-block bl<ds+5 (S>=-4): S-3 kept (A252 C32768>32771; finals sneg D-10812); 757 kept-final COMP all bl<=ds; step-4 fires marginal-mixed (+2 S4/+9 k1/+14 A252 60014), multi-raw (+11 2blk/+16 3blk/+21 4blk 120k); single max D+1 run22 (C22>22 S0 kept; S<0 discarded same-rule ambiguous)
- V4 level NONE: flip-pairs ident 4 levels (44833 SR / 44834 D0; 78594 SR / 78595 D+1); max-kept +1 all levels (43/30/30/30 same bytes); post-loop generic
- V5 walk 68/68 (17cx4sel) + degenerates + 21/22 all-levels
- OPEN: per-block min S (-3 seen, -4 allowed-unseen); with-matches levels (pinned no-match; presumably identical); 4-block (120k +21 consistent unprobed); code-shape (pre-ff sum vs post-ff ENC identical; mid-vs-post indistinguishable); R+C+R +1 (max-2 100 seeds; pinned via R+R+C)

### 31 TAGREJECT.md (present)
- HOST scratch 65536/1388428 E05; tagreject.c/2 own; dec NULL-scratch dst-CC-prefill
- walk 14 corpora exact (0/1/2/21/22/100/1000/4K/200K/300Kx4/1M; 6/10/7/1/3 blks; alpha256 single-raw-fallback); degenerates ff/7B; 21 raw / 22 comp
- controls: raw-A ret1; end-only ret0 (success-ambiguous); cap0 ret0; A100 enclen23 tag01 ret100
- TAG1 pos1 253/253 reject dst-untouched (cc cc cc, no partial); TAG1B alt-body 6/6 reject (body-independent tag-driven)
- TAG2X pos2 253/253 reject dst=41-prefix (prefix decoded, invalid 0 bytes, ret0 not partial-1)
- pos3 sampled 3/3 (02/7F/FE) ret0 dst4142; after-COMP 3/3 ret0 dst100x41
- verdict pos-independent REJECT; error model sequential-abort prefix-remains ret0 (callers ret0=fail even valid-prefix)
- FF mid-stream: 3a rawA+END ret1; 3b +rawB+END ret1 d1cc (trailing-valid ignored); 3c +garbage ret1; 3d +END ret1; 3e ret2; 3f END-first ret0; 3g compr100+rawB ret100; 3h +DEADBEEF ret100; 3i/3j cap1 ret1; FFTI trailing-invalid 5/5 ret1 (never examined); TRUNC 4/4 ret0 (ambiguous)
- verdict first-FF hard-stop trailing-never-read ret=prefix-len; encoder MUST single-FF-0-trailing (Apple trail0 all); decoder MUST-NOT reject trailing
- V1 pos1 253/253; V2 pos2 253/253; V3 pos3/COMP; V4 abort-model; V5 FF-stop; V6 FF-first ret0 untouched (empty-vs-error indistinguishable)
- unresolved: U1 cap<prefix + later-badtag (1-vs-0?); U2 interior invalid-tag-values N/A; U3 single-build; U4 explicit-scratch assumed

### 32 LOOKAHEAD.md (present)
- scope S3.4.a/S2.4-C7 UNPROVEN; host 27 E05; scratch 65536/1388428; own C only
- walk 36/36 (6pat x 6sizes 22-200K) endpos+1==elen sum==n; HUFFMAN exemplar n10000 e6326 bo9 fo6315 rs6306 ib10 isz10 pay6296 flags0492; 3blk n60000 e37899 last@22619 blen15279 fo15269; REPEAT-empty A10000 e27 bo16 fo16 rs0 flags0009; RAW rand10000 e10006
- Exp1 trailing N0-12 x00/AA + N8x4rand: 120/120 ACCEPT ret==n match1; ext N0-32 33/33; TRAILFF 4/4; APPEND2 ret==n1 tail-ignored; TRAIL-BIG 6/6; EMPTY+N ret0
- verdict ff-need-not-final trailing-ignored-unconditional no-0-12-threshold; look-ahead-past-ff FALSE-observably (16/16 content-insensitive ident exact+oversized)
- Exp2 k-sweeps (B=blkstart): baseline k_blk1 k_bs11 k_pay21 (HUFF1 bo9 fo6315 pay6296 e6326; same 3BLK-last REPEAT-empty)
- 2a TRAIL k_blk1+N k_bs11+N k_pay21+N N0-12(ext32) ALL ACCEPT => "reject iff k<8" FALSE k_blk (1 accepts); no upper (33 accepts)
- 2b CUTBK strip-J+ff: J0 ACCEPT; J1-12 REJECT0 (k_bs10..-1 k_pay20..9; HUFF1/3BLK/REPEAT same) => FALSE k_bs/k_pay (10/9/8 + 20..9 reject); cause footer/index corruption; valid k_bs<11 unconstructible (min fo10+ff1); S3.4.a-vacuous-as-stated (no valid k_bs<11)
- 2c TRUNC T0 ACCEPT T1-12 REJECT0 (HUFF1/3BLK/REPEAT); RAW T0 A T1 A-iff-exact (10000/1 vs big-0) T2+ R0; TRUNC-DC HUFF T1 all-dst 0 => C7 HOLDS COMP framing (blen rejects blen+1 accepts); rationale-look-ahead UNPROVEN (1B suffices); COMP-needs-ff vs RAW-capacity-exit
- 2d multi n60000 blen1 7740 ds1 12220: first-only-noff dst-ds1 REJECT; +ff ret12220 prefix => non-last COMP also C7/terminator
- 2e guard PROT_NONE: HUFF-valid A nofault; HUFF+8 A; RAW-valid A; REPEAT-valid A; TRUNC-noff R0-clean; CUTBK5 R0-clean => no over-read-past-end (8B-loads within remaining; missing -> clean-0 not fault)
- Exp3 REPEAT/RAW exempt? TRAIL 30/30 + 30/30 ACCEPT same-HUFF; TRUNC-T1 REPEAT R0 (like HUFF) RAW A-iff-exact; CUTBK-RAW J0 A J1 LENOK-DIFF (ret==n match0 ff-for-last) J2+ R0; guard nofault
- verdicts: REPEAT-COMP NOT-exempt C7/ff; RAW exempt-iff-fills (T1 exact/big split); no bitstream-conditioned exemption (REPEAT==HUFF patterns); RAW-J1 no-integrity-check
- Exp4 GAPZERO G1-8 exact-dst 8/8 ret==n (unparsed capacity-exit) big-dst 8/8 R0 (invalid-raw); GAP-PAT 8/8 match1; GAP-VALIDRAW 10001/1 continues; after-ff never-parsed / before-ff iff-dst-unfilled; loads-may-touch-gap-high-bits output-invariant
- verdicts PtA: S3.4.a-8B-refill-rule UNPROVEN-observable (no 8B threshold; k_blk1 accepts; k_bs>=11 always; k_bs>=8 rejects footer-cause; guard clean) => reword port-guidance not MUST (discriminating k_bs<8-intact-footer arithmetically-impossible 10+1); C7-strict HOLDS framing (T1-reject/+ff-accept) rationale-UNPROVEN (1B suffices; simpler terminator-presence); REPEAT-not-exempt RAW-capacity-exit
- evidence lines TRAIL120/120 ext33/33 TRAILFF4/4 APPEND2 TRAIL-BIG6/6 TRUNC-split CUTBK-split GAP8/8+8/8+4/4+10001 GUARD6/6 MB EMPTY; unresolved U1 k_bs0-7-intact-impossible; U2 physical-loads (lldb 03-7.5); U3 S4.8-vs-C7-order; U4 single-build; U5 N>32-unswept

### 33 BYTEREGION.md (present)
- walk 22 baselines exact sum==len trail0 match1; scratch 65536/1388428; e.g. A32 e23 ds32 bo12 fo12 br3; AB64 e25 bo14; sprinkle2k e63 bo47 fo52 br38 bit5
- sums 12 blks MATCH (A32 1+1+1+0=3; A1000 1+1+5+0=7; AB64 2+1+1+1=5; AB1024 2+1+5+1=9; p3 3+1+5+1=10; p4 4+1+6+1=12; sprinkle 22+3+12+1=38; randA4 0+20+5+17=42; randA2 0+17+2+11=30; rep1k/cnt2 0+0+1+0=1)
- verdict RAW=count REPEAT=1 (cnt0/1/2 all 1) HUFFMAN=0
- mutations order signatures: A64 pos0-lit CONTENT / pos1-tok REJECT (0F IDENT rep-equiv) / pos2-len REJECT-short/IDENT-clamp/REJECT-ff(C16); AB64 pos0/1-lit CONTENT pos2-tok REJECT pos3-len same pos4-dist 00-CONTENT-d1/02-REJECT-C13/08+ REJECT; AB1024 lenbytes 0-2 REJECT-short 3-4 IDENT-clamp (ff+u32le layout); sprinkle 22-CONTENT/3-REJECT/12-mixed/1-dist; randA4/2 tok-REJECT len-CONTENT-large dist-CONTENT-small-monotonic; rep1k/cnt2 len-only middle-skip
- swaps: within-lit CONTENT (AB64 nd64, sprinkle nd12); cross REJECT x6; boundaries exact order lit->tok->len->dist
- cursor smaller: 7 blks x1-6 steps ALL REJECT (incl still-valid-bitstream cases 46/50 => cursor-check); bo8 REJECT (C4); bo9 REJECT non-empty; bo_min=9+sum exact
- cursor larger naive: A64/AB64 C5 REJECT; sprinkle 48-51 REJECT (bit4-1 invalid) 52 CONTENT (bit0 gap5 suffix-as-0?) 53-54 C5; randA4/2 52-80 REJECT (Huffman-corrupt not gap)
- gap-insert (bo+fo bumped, bitstream preserved): IDENT all (rep1k 1/1/5, rawlen2k 1/8, A64 1/1/4, AB64 1/2, sprinkle 1/3, randA4 1/1, A64-large 10/50 ACCEPT 250 C6-REJECT fo262>=64)
- verdicts: lower exact+enforced (MUST-NOT-pass); upper NOT-enforced (MAY-end-early gap-ignored any-fill); naive-larger = corruption/C5/C6; max-gap bounded C5/C6/C7/u16
- REPEAT exactly-1: cnt1 3 cases (bo-1 R base IDENT); cnt2 repCnt2 br1 mutate-CONTENT; cnt0 forge gap0-REJECT gap1/2-IDENT (needs1 value-unused); REPEAT1->RAW1 IDENT; REPEAT1->HUFF1 REJECT (S3.2.c cnt1)
- RAW exactly-count: 12 sums; bo-1 REJECT; count+1 REJECT (cursor); count-1 REJECT (replay/shift); RAW0 0 bytes; cnt1 IDENT-swap
- HUFFMAN 0 bytes: randA4/2 lit-skip first-byte-tok; rep1k middle-only; HUFF1/HUFF0+empty REJECT (S3.2.c; HUFF0+nonempty UNTESTED)
- verdicts PtA: S2.3 SUPPORTED (walk22 + forge); S3.2.a SUPPORTED-w/-correction (order CONFIRMED, MUST-NOT-pass CONFIRMED, exactness REFUTED => cursor<=bo gap-ignored); S3.2.b SUPPORTED RAW0 (REPEAT0 needs1, encoder-never-emits); S3.2.c SUPPORTED tested (HUFF0+nonempty OPEN); C4/C5/C6 SUPPORTED
- unresolved: HUFF0+nonempty; REPEAT cnt>=3 (cnt2 1seed); lit-first middle-skip baseline; sprinkle-bo=fo suffix-source; resv/modes; xblock; C6/C7 beyond spot

### 34 MAXSIZE.md (present)
- host 32GiB; E05 NULL-scratch; no binary/web/queries
- walk 14 cases PASS sum==input trail-exact match; scratch 65536/1388428; ff/7B/8B; A21 raw A22 comp (bso12 fo12); A1k/10k/1M all 27B single-comp
- forged ladder small: raw1/cmp4k/cmp8k x 7FFFFFFE/7FFFFFFF/80000000/80000001/FFFFFFFE/FFFFFFFF = 18/18 ZERO (MASKED shortfall, not C3-proof); near-true raw1 0->0 2->0 1->1 (true+1->0 NOT true+1); cmp4k 4095->4095 4096->4096 4097/4098/0->0 (true-1 forged, true+1 0); cmp8k 8192->8192 8193->0
- bit31: raw5 5->5 SUCCESS vs 80000005->0 80000000->0 7FFFFFFF->0 (low-bits-5 same, bit31 respected not masked); sign-vs-magnitude inseparable black-box
- decisive consistent-huge (27B run template ds+u32 patched, validated ident ds1000/4096/10000/1M): 7FFFFFFF cap-exact -> 2147483647 SUCCESS 0.79s memcmp-MATCH (bytes 01 ffffff7f 1000 1000 41 07 ff f5ffff7f ...); 80000000/80000001/80000005/FFFFFFFE/FFFFFFFF -> 0 0.00s (no copy); trunc-huge cap1G->1G cap100->100 (CAP no-error)
- inference explicit pre-decode guard (consistent would-pass C17/C6/C9-12/scratch; 0.00s-vs-0.79s => reject-precedes-copy)
- encode-side: 1M/10M/100M/512M/1G -> 27 OK (0-0.20s); 7FFFFFFF -> 27 OK 0.41s (bytes 01 ffffff7f...); 80000000/2.2G/4.5G -> 0 0.00s no-scan; roundtrip 2G-1 MATCH
- verdicts: MAX 0x7FFFFFFF BOTH encode-input + decode-ds EXACT; small-ladder MASKED; bit31 respected; "up to 4GB" vs 2GiB-1 discrepancy CONFIRMED (u32-ceiling 4294967295 enforced 2147483647; FFFFFFFF rejected); OF-02 was-UNPROVEN now MEASURED single-build
- unresolved: guard mechanism (cmp vs sign vs bittest); per-block-vs-total (2x1.2GB craft unattempted); raw-huge (2GB payload unattempted); 2nd-build; true+1-vs-S4.5 (cap/method? no G1); 4GB prose meaning

### 35 CENSUS2.md (present)
- 1132 streams 0-enc-fail 0-dec-mismatch; enc.c + gen/deep scripts; E05 explicit-scratch; sizes 0-2M; blks {0:1 1:1105 2:11 3:5 4:1 6:2 8:1 10:2 15:1 18:2 28:1}; 343 comp 922+ raw; comp_ds 22-2M raw_ds 1-2M
- walk 1132/1132 (FF-final-only; 00 5+u32; 01 fo+10; n bounds-only); sum==len 1132/1132; single first_ds==total 1105/1105 multi 0/26 (first-u32 = block not stream); raw-ident 922/922; pad-blind (+64AA same-FF) 1132/1132 (no stream-length needed); roundtrip 1132/1132; scratch 1388428/65536
- no-magic: first1 884x00/247x01/1xFF/0-other (3-only); first2 338 distinct first4 510; top 00010000x257 (1B-raws) 01e80300x32 (ds1000) 01102700x26 (ds10000); first4==(tag,ds) 510 mismatch0 (ds<2^24 tag+low3); 74 lens BOTH 00+01 (content-dependent); 1 first4 4-totals (01d37f00 -> 100K/200K/1M/2M prefix!=stream-len); buckets 0:{FF} 1-21:{00:397} 22-64:{00:84,01:64} 65-1024:{00:349,01:68} 1025-64k:{00:29,01:67} >64k:{00:25,01:48} (<=21 always-raw)
- verdict S2.1 SUPPORTED (1132 walk + 3-only + 510==(tag,ds) + 74-both + 1-multi-total + 1132-pad-blind); tag-reject/checksum OPEN
- overhead: empty 1/1 ff; single-raw 884/884 enc==in+6 0-exceptions (max ds2M -> +6); single-comp 221 ov min-1999973 max+1 mean-72003.9; 6/221 non-neg (zeros/run22 +1, zeros/run23 0, perAB23 +1, perAB24 0; ds22-24 bo==fo empty-bs); comp-emitted at +1/0 (< raw+6); raw-only-multi 0/1132 (5N+1 UNPROVEN-no-data); mixed 8/1132 comp-multi 18/1132; mixed raw +5-exact (big-half-2M 1c +17r +END = -999882); total-ov formula 1+5Nraw+sum(fo+10-ds) 26/26; mixed raw sizes cluster 32768/62448 (32768,15x62448,14134); encoder-budget out-of-scope
- verdict ov: single-raw +6 CONFIRMED 884/884; empty->1 CONFIRMED; multi-raw-5N+1 OPEN-no-data; comp/multi content-dependent
- footer 343 blks: hi-nibble {0} 343/343 0-nonzero (max flags 0492<1000); modes lit{0:129 1:74 2:140} tok{0:72 1:144 2:127} len{0:197 1:75 2:71} dist{0:158 1:68 2:117} 0/1372 fields 3-7 (all-3-modes all-4-pos); flags 23 distinct hi0 (0000x23 0002x9 0008x2 0009x20 000ax7 0012x6 0040x1 0042x1 0049x54 004ax1 0080x28 0088x2 0090x4 0200x4 0202x4 0208x56 0248x2 0280x2 0412x66 0450x2 0452x14 0490x3 0492x32); quad top (2,2,0,2)x66 (0,1,0,1)x56 (1,1,1,0)x54 (2,2,2,2)x32
- C4-C7 0-violations 343 (bo 9-62388 fo 12-62444; bo==fo 125/343); comp_ds_min 22 (matches <=21-raw); C8-C12 0-violations 343 (order tok/len/lit/dist); perm-24-orders 2-zero-viol ((0,1,2,3) + (0,2,1,3) len/lit-swap C10/C11-ambiguous); byteregion hypothesis 343/343 vs swap 187/343 (156-fail; 289 discriminating s1!=s2) => order CONFIRMED swap-REFUTED
- verdict S2.5 SUPPORTED (343 fo+10 + 343 hi0 + 1372 modes0-2 + 343 byteregion + perm-kills-23/24); hi!=0/modes3-7-decoder OPEN
- unresolved: U1 tag-reject (mutation probes); U2 multi-raw-5N+1 (0/1132; fallback?); U3 hi/modes-decoder (mutation); U4 single-comp-+1/0-vs-fallback (6 tiny); U5 checksum/silent (bit-flip)

### 36 ENC0.md (present)
- enc0_probe/phase2/3/4 own; E05 + E00-contrast; host27 NULL-scratch; APPLE-DOC(task-prose) enc0-iff-nofit-or-error
- threshold needed 1B-granularity all-corpora both-levels (cap>=needed -> needed; needed-1 -> 0; never partial-positive): E05 text300k 300000->73569 5blks [6570,13157,25070,25158,3613] 0.2452; alpha32-200k ->130208 6blks 0.6510; ABCD-60k ->32 1blk 0.0005; alpha4-1k ->423 0.4230; A22 ->23 1.0455; E00 text300k ->193554 7blks 0.6452; alpha32 ->125266 5blks 0.6263; ABCD ->15153 3blks 0.2525; alpha4 ->296 0.2960; A22 ->23; rand20k/100 ->20006/106 single-raw; E05 empty ->1 ff; onebyte-Z ->7 (00 01..5a ff)
- ladder needed-10..+2 (needed-10/-5/-3/-2/-1 ->0; needed/+1/+2 ->needed; 10-multi/single x2lv + raw/empty/1B); cap>needed ret=needed bytes-untouched beyond (text300k cap73570 ret73569 beyond0; all beyond0=0 no-overrun)
- partial-on-0 structured: cap0-8 extent0 untouched (first-write cap>=9); needed-1 extent=needed-1 firstdiff-1 (all-blocks-complete missing-END: text300k73568, alpha32-130207, rand20k-20005, onebyte-6B 00 01..5a); needed-2/-3 extent=needed-11 multi (block_start+fo; last-tag 00-vs-01: text300k73558@69955, alpha32-130197@122923, E00-193543@192840; single ABCD tag00/01@0)
- failing COMP = up-to-footer tag00 (extent=blkstart+fo=cap-9 @block_end-1: E05-blk0 ds26068 bo1471 fo6560 cap6569-ext6560-tag00 cap6570-ext6570-tag01-commit; E00-blk0 ds16385 bo15 fo10159 cap10168/10169 same)
- atomicity: 7B-header-prefix (cap8->0B cap9->7B; fo-2B gap-a5a5 until-known: E00-cap10 00 0140..0f00 a5a5 c0); substreams-atomic (E05-lit-RAW1462 cap1470->7B cap1471->1471B; E00-tok-REPEAT+len-RAW cap14->10B cap15->15B); bitstream-atomic (E05 cap6559->1471B cap6560->6560B; E00 10158->15B 10159->10159B); footer-atomic (6569->6560B 6570->6570B); tag01-commit-after-footer; END-atomic-last
- beyond-cap 0 100+ points; small-stall E05 cap9-20 ext7 / E00 cap10-14 ext10 cap15-20 ext15 (level-diff = byteregion-sizes same-logic)
- per-block-vs-stream: failing-unit per-block (first-nonfit sub-component); success whole-stream (all+END): cap=cum_k ret0 ext=cum_k firstdiff-1 (6570/19727/44797/69955 E05-text; all-multi both-lv); cap=cum_k+1 ret0 ext=cum_k (extra-a5 untouched; <9 no-partial-header); cap=cum_k-1 ret0 ext=cum_k-10 firstdiff=cum_{k-1} tag00/01 (6569@0 19726@6570 44796@19727)
- S5.3-step3: fit-check CONFIRMED 0-trigger; raw-instead SUCCESS-branch UNOBSERVED likely-unreachable-when-compressed<raw (compressible failing = compressed-partial never-raw-sub; rand100-cap104 compressed-partial 9B 00 64..6f00.. vs ample-raw 00 64..33ff..; cap105 raw-IS (raw<compressed first-condition selects; dst-fit redundant); no cap success-via-dst-fit-alone)
- incompressible multi-chunk step-4: rand20k-ample single-raw-20005+END (overwrite); failing-cap20004 = pre-step4-loop (blk0-raw-complete ds16385 len16390 payload==src + blk1-header-partial 00 1f0e..2e0e..+1B ext16400; firstdiff@1 16385-vs-20000) => loop-writes-raw-per-block step-4-overwrites-on-success-only
- NULL: (dstNULL,0)->0 no-query (E05/E00 srclen100/0 + bothNULL); dstNULL+cap<needed ->0 no-crash (100/105<106 rand100; 6<7 onebyte); dstNULL+cap>=needed -> SIGSEGV (1000/106 rand100; 7 onebyte; 16/1 empty; E00-1000; boundary=needed crash/no-crash 105->0/106->crash 6->0/7->crash 0->0/1->crash); srcNULL+0 -> SUCCESS-1 ff (E05/E00; same valid-empty); srcNULL+>0 -> SIG11 (E05/E00 len100); dstOK-cap0 ->0 (100 + empty-0-untouched / cap1 ->1 ff); INFERRED no-explicit-NULL-checks (dst fit-check masks crash cap<needed; src no-precheck len>0)
- xlevel: thresholds identical (needed-1->0 needed->needed every-corpus); mechanics identical (prefix/tag00-01/cum-trio/<9/9-7B/atomicity/END/beyond0/NULL-boundary/srcNULL); diffs = splits/sizes only (E00-7blks vs E05-5 text300k; blk0-byteregion 6B vs 1462B)
- verdicts 6 (threshold-atomic / partial-structured / per-block-unit / step3-trigger-not-branch / NULL / level-independent); unresolved: fo-timing-empty-bs (cap9 9B-vs-7B); recents-restore-dst-fit; explicit-scratch-contrast; E01/E09-cliff (E05+E00 only); oversize-near-MAX (<=300k only)

### 37 MANYBLOCKS.md (present)
- mb.c own; E05 SDK; host27; no other contact
- walk 7 streams (1B-1M raw+comp) rc0 endpos=size-1 sum==len (1B->7/1raw; 100B-run->23/1comp; 200B-text->142/1comp; 200B-rand->206/1raw; 100K-text->17571/3comp; 1M-text->173322/11comp); match1 all
- raw-concat VALID all scales: 10->2000/2000 2us; 100->20000 3us; 1000->200000 7us; 10000->2M 123us; 2KB-blk 10/100/1000/10000 -> 3/10/322/2718-3550us match1 (~linear 8.4-11x/10x); no ceiling to 10000
- comp-concat REJECTED all scales: 10/100/1000/10000 (built 1425/13962/139044/1389931; walk-exact sums-exact) -> 0 (semantic not framing)
- pair matrix 200B: raw+raw 400/1; comp+raw 400/1; raw+comp 0; comp+comp(diff) 0; comp+comp(SAME) 0 => Apple-comp-body valid ONLY @offset0; SAME-reject => per-block-accounting not content/state
- INFERRED-strong S4.1-first-byte joint-constraint (SAME rules content; comp+raw rules trailing-intolerance; literals[0]-auto-emit unconsumed -> C18); consistent F1-litc0-accept
- 1comp+Nraw valid scale: 10/100/1000/10000 -> 2000/20000/200000/2M match1 (4/6/10/163-127us)
- Apple-natural multi-comp valid: 1M-text 173322 11c; 10M 1732884 91c 5889/8686us; 30M 5200312 270c 20713/22803us match1 (~110KB raw/blk steady; ~linear 2.6-3.5x/3x)
- forged rep chains: F1 raw16 + comp(rep0 len12 d1 litc0) + ff = 43B walk-2 sum28 -> 28 match1 (ABCDEFGHIJKLMNOP+12xP; raw-transparent; rep@offset>0; litc0-nonfirst accepted); F1-note first-dec9/fo11 ->0 C6-live (fixed dec12 accept); F2 raw16 + new(d5 sb0 len43) + rep0(len19) + ff = 65B sum78 -> 78 match1 (16 + 62B-LMNOP-d5 NOT d1-run; recent[0]=5 blk2->blk3 persist; new-sb0+EMPTY-bs accepted; new@offset>0)
- verdicts: no-limit-10000 linear; naive-comp-concat INVALID-2+ / raw-valid / comp-first+raw valid / natural-multi-comp valid-270; first-byte joint-constraint (SAME-proof); rep/recent[4] xblock forged+natural; trailing-0-16+ ignored first-ff-ends; C7-live both-directions (comp-noff->0 / raw-noff->OK-iff-exactcap)
- unresolved: U1 failing-check C18-inference-only (discriminating forged litc>0 consume-vs-not); U2 litc>0-concat surgery (drop-literals[0] re-count unattempted); U3 10000-allcomp-VALID unbuilt (~1GB natural or surgery; max-valid 270/30M); U4 timing 2-samples noisy/adversarial-unattempted; U5 HUFFMAN+empty S3.2.c unprobed

### 38 LENBOUND.md (present)
- host27 clang21 E05; scratch 65536/1388428; own C+scripts; enc->mutate->dec; walk-first; inputs-exhaustive-listed
- bases: A in-A100 23B (01 6400..0c00 0c00 41 07 5a 4900 0100 0100 0100 0000 ff; ds100 bo12 fo12 flags0049 m1,1,1,0 tok1 len1 lit1 dist0 br3; tok07 lit0/new0/rep0/len7esc len5a=90 consumption1 match97/99 total100 ret100); B in-A1000 27B (ds1000 bo16 fo16 flags0009 m1,1,0,0 tok1 len5 lit1 dist0 br7 ff de030000 u32-990 consumption5 match997/999 total1000 ret1000); C in-ABCx10 25B (ds30 bo14 fo14 flags0208 m0,1,0,1 tok1 len0 lit3 dist1 br5 41 42 43 b9 02; tokb9 lit2/new1/len25-noesc consumption0 total1+2+27=30 dist02-sb0-d3 ret30)
- walk 14 streams PASS (16/21 RAW; 22/23/50/100/200/264 COMP23B; 265/266/500/1000/5000 COMP27B; abc30; sum==N END-final trail0 slack0 C1/C4-C12); thresh 21/22; 255-redundancy N264-fe-1B vs N265-ff-ff000000-5B
- mutants framing-PASS slack0 C1-12 (reject = replay/cursor not framing)
- escape-tail (non-255 needs1): orig 1/REPEAT/5a 12/12 23B 1/1 ->100 ACCEPT; A1raw 1/RAW/5a ->100 ACCEPT (mode-equiv control); A0 0/RAW/empty 11/11 22B 1/0 ->0 REJECT; boundary has0-R has1-A (cursor+1>end rejects; S3.10.a/C16 1B)
- 255-limb (needs4-after-ff): B1 lenc1 ff 12/12 ->0 R; B2 ffde ->0 R; B3 ffde03 ->0 R; B4 ffde0300 (has3) ->0 R; orig has4 ->1000 A; boundary has3-R has4-A (4B-needs-4)
- C20 exact-end: consumption1 count0(A0,-1)->0 count1->100 count2-leftover1 (A2rep/A2raw0/A2rawFF)->0 count3-leftover2 (A3rep)->0; consumption5 count4(B4,-1)->0 count5->1000 count6-leftover1 (B6/B6b)->0 count7-leftover2 (B7)->0; consumption0 count0(C)->30 count1-leftover1 (C1/C1b [00]/[ff])->0; leftover1+2 reject @0/1/5 exacts accept => == not <=
- lenc0+escape: A0 needs1 ->0; B0 needs5 ->0; C0 needs0 ->30 (empty legal iff consumption0)
- verdicts: S3.10.a CONFIRMED (§1 0/1 + §2 0-3/4); C16 CONFIRMED (A0/B0/B1-B4); C20 CONFIRMED == (8-leftovers + 3-exacts); caveat no-reason-0 attribution-via-elimination
- unresolved: lit-esc-direct (headroom-base needed); HUFFMAN-lengths (bitstream surgery); multi-escape-order (dual needs2, multi-tok a30b30-tok2-len2 unparsed); REPEAT-count0-framing (0-vs-1 untested); 2nd-build; C14/15/17-19 dist/lit cursors

### 39 REPEATDIST.md (present)
- scratch own-dir; wall listed; enc.c + parse.py + gen/dump own; E00/01/05/09; MEASURED/INFERRED; S3.2.d/S3.11 UNPROVEN-tested
- walk: empty ff; A 7B; AB 8B; A21 RAW26+ff=27 A22 COMP23 (21/22); A16M 27B ident-S3.13 (flags0009 t1 l5 lit1 d0 m1,1,0,0 br7 bs0); scratch 65536/1388428; cursor RAW-count/REPEAT-1-iff->0/HUFFMAN-0 order-lit,tok,len,dist pred==br 500+ blks
- Q1a count1 sb0 empty-lanes: AB100 (100B->25B flags0248 t1 l1 lit2 d1 m0,1,1,1 br5 41 42 7f 41 01; dist01-sb0 d2; bs0; cursor 2+1+1+1=5); per3/4/8 d3/4/8 bs0 (02/03/07); verdict 1Bx1 0-suffix-bits sb0 empty-bs
- Q1b count1 sb>0 single-lane t=v>>3 (sb+1 bits): per9 0x08-sb1 bs02..08 pay02 t2 v16 d9 (bit0-suffix bit1-leading bits2-7-pad); per16 0x0f pay02 t2 d16; per25 0x10-sb2 pay04 t4 d25; d600 0x37-sb6 pay4b=75 v607 d600 (7b bit7-pad); d1000 0x37 pay7d=125 d1000; d2000 0x3f-sb7 payfa=250 d2000; d5000 0x4f-sb9 pay0271=625 d5000 (10b 2B); d9000 0x57-sb10 pay0465=1125 d9000 (11b); verdict single sb+1=t LE-LSB-first zero-pad (S3.11-"sb-bit"-off-by-one; formula holds)
- Q1c count2-8 same-sym independent-suffixes 1-per-lane: S8 D57-113 all-0x18-sb3 t8-15; sm2 (disc2 bs08 09 lanes1,1 tok-fc fc c0 len-d1 02 02 br230 dec1); sm3 +0a; sm4 +0b; sm5 +0c; sm6 +0d; sm8 (disc8 pay08-0f -> d57-113 all-planted-order tok-fc*7 c1 39 c0); verdicts 1B-count2-8 + N-suffixes-N-lanes (4b-used 4-pad) + same-sym-independent (distinct-payload + match1 => independent; same-would-corrupt p2^-240)
- Q1d count20/40 large: cyc8_20 disc20 0x18 br314 (litc+1) bs45 ib5 lanes[20,4,3,3,3,2,3]; cyc8_40 disc40 bs59 lanes[21,5,5,5,5,5,4]; cyc5_20/cyc4_20 disc20 bs41/42; verdict 1B-x20/40 (tok/len-HUFFMAN-0); suffixes-present-inseparable (RAW-isolation Q1c/e)
- Q1e 2-per-lane k-suffixes + ONE-leading-1 (sb>0) sb0-len0: L9 lane0 (i0+i8 t8) 0x40 (000+000+1 = 7b); L10 lane1 (i1+i9 t9) 0x49 (001+001+1); c5n9 lane0 (t8+t11) 0x58 (000+011+1); c5n10 lane1 0x61 (001+100+1); c4n9 lane0 (sb2) 0x10 (00+00+1 = 5b); n4-large-sb 0x37 pay40-43 (64-67 = >>3); mixed-RAW-10dist lanes[1,2,1,1,1,1,1] (lane0 6+0+1=7b len1; lane1 6+6+1=13b len2); sb0-len0 evict1 (0x00@i4 lanes0-3=1 lane4=0) evict2 (lanes1,1,1,1,0,1,1; new-d1-after-eviction recent-evicted)
- rule INFERRED-high: sb0 0b (lane-len0 iff only-sb0); sb>0 k-occ used=sum(sb_i)+1 (k-suffixes-LSB-contig + single-top-1) len=ceil(used/8) pad-zero (single sb+1=t); fits 22+6+2+2 payloads predicts len1/2 incl mixed; S3.11-"sb-bit"-WRONG => sum(sb)+1-shared-1 (formula holds suffix=low-sb); encoder-inverse omits packing
- Q2 rep-interplay repeated-new-vs-rep: same-sym-diff-suffix => repeated-new NOT-rep (sm2-8 fc-new len28 disc==N 2-8/20/40; e.g. sm4 fc*4+c0); same-D => rep-after-first disc==1 (samedist-N4 fc + c7*3 + c0; N8 fc + c7*7 + c0 len-HUFFMAN-16; bs single-08); new-d1-after-eviction (0x00 recent-evicted; init-1s first-d1-rep); terminator c0 rep0-lastD (sm2 ends c0 len02); verdict rep-iff-D-in-recent (saves sym+suffix) new-iff-not (0/50+ new-for-recent)
- Q3 tok/len sanity boundaries: count0 lnc0-RAW-0B (AB24 tok74-len20-noesc cursor-exact; a4-300K blk1/2 lnc0 br0 modes2,2,0,2); disc0-RAW-0B (A22 1+1+1+0=3; A16M); tkn0 never 0/500+ (C8); litc0 never 0/500+ (first>0 S4.1; multi 385-1385); REPEAT-count0 never 0/500+ incl 300-hunt 4sels (empty-always-RAW S3.2.b); count1-REPEAT-1B (A22 41/07/0c match19/21 total22; A64 36 match61/63 total64; AB100 7f/41/01; per16 ff/6-RAW/0f; blk3 lnc1-REPEAT br1; d600+ tok/dist-REPEAT); large->10-REPEAT dist-YES (20/40 0x18/0x10 br=litc+1) tok/len/lit-NONE 0/300-hunt+200+50 (why: tok fc-vs-c0 distinct + len first-vs-rest distinct + lit run-collapse; format-rule-1B-symmetry decoder-untested)
- S3.2.d: symbols-CONFIRMED (1B or 0-iff-count0 cursor-exact; suffixes-independent-not-filled); no-xblock-ref single-block-proof; own-table/mode-reuse NOT-measured (bs-differ-weak e.g. 11824-vs-22711); only-state-xboundary UNRESOLVED
- S3.11: sym-layout CONFIRMED 20+ (d2-0x01 ... d9000-0x57 all v=d+7 sb=floor(log2v)-3 low=v&7); reconstruction CONFIRMED-algebraic+lane (d57/d65/d9000 worked 25+); S3.11.a-TEXT-WRONG (leading-1 transmitted once-per-lane shared, single sb+1, multi sum+1, sb0-0b-implicit); S3.11.b-CONFIRMED (d1-v8-sb0-0x00-0b); S3.11.c-NOT-tested (max9000; 16M-rep-not-new); S3.11.d-NOT-tested (pass/batching unobservable)
- unresolved 7: Huffman-per-substream-lane0+round-robin+suffix-start (lanes-unparsed); batching-16/40 (mechanism-not-bytes); large-REPEAT-tok/len (0/300+ hypothesized-impossible + decoder-untested); sb0-REPEAT-count>1 (hypothesized-impossible + decoder-untested); xblock-persist+save/restore (in-block-confirmed xblock-untraced); max-dist-OF-05 (d9000-max; 16M-rep); reset-per-block-S3.2.e (uncontrolled); counts 500+ blks / REPEAT 15+/6/6/3/1 / lanes 22+6+2+2
