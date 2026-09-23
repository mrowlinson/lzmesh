# CONSISTENCY_B1b — black-box findings cross-check (8th)

9/9 files present. 0 skipped. Depth max. Terse fragments.
Scratch: /Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/consistencyB1b/
Sources (cleanroom tmp, read-only): fallback/FALLBACK.md, xcodec/XCODEC.md, modesel/MODESEL.md,
term2/TERM.md, padding/PADDING.md, s313/S313.md, hashsize/HASHSIZE.md, distmax/DISTMAX.md, fuzz/FUZZ.md.
No LZMESH-doc search. No writes outside scratch.

## 1. Fallback triggers (flush 1/9: FALLBACK base)

C01 per-block size trigger:
- FALLBACK: C6 fo<ds strict. 4 kept overs fo-ds -1..-4 (over +4..+1). 0/200+ fo>=ds COMP. Flip pair alph170 COMP vs alph180 RAW.
- HASHSIZE: no per-block C6 claim. Mentions per-block RAW+RAW vs single (same-shape, no fo numbers).
- Others: no claim.
Verdict: SINGLE (FALLBACK only numbers). No conflict.

C02 whole-output threshold:
- FALLBACK: collapse iff sum_blocks > inlen strict EXCL ff. Ties kept: single 1500B alph195 enclen1501 sum1500==inlen kept (fo1490); multi 40000B RC sum16390+23610=40000==inlen kept. Collapse on +1B new-symbol mut 12/12 -> single R40006. 0/500+ kept multi sum>inlen. 50k rand pre 3-RAW sum50015>50000 -> single 50006.
- HASHSIZE §4: transition mut L9 last single n35768 out35774, first multi n35769 ds[16385,19384] out35770. Notes multi35770>input35769 kept (vs single35775). Infers compares vs single size (input+6), not vs input.
- Analysis: HASHSIZE out35770 incl ff => sum_blocks=35769==inlen tie. FALLBACK tie-kept predicts KEEP. AGREE on observation (tie kept despite incl-ff over).
- Rule-form CONFLICT (latent, untested window): FALLBACK keep iff sum<=inlen; HASHSIZE-hyp keep iff multi<single <=> sum<=inlen+4. Diverge for sum in [inlen+1,inlen+4] (4B window). No observation in window by either. Magnitude 4B.
Verdict: AGREE on data (tie kept, +6 single). CONFLICT on inferred rule (C02-RULE, 4B window, needs sum=inlen+1..+4 probe).

C03 single-R size:
- FALLBACK: collapsed post single R inlen+6 (40006 for 40000, 50006 for 50000).
- HASHSIZE: single RAW [n] out n+6 (35774 for 35768, 200006 for 200000).
- FUZZ: max enc 65542 (no inlen given, no check).
Verdict: AGREE (2/2: +6 exact).

C04 dst-fit trigger + quirk:
- FALLBACK: EXISTS COMP->RAW on no-fit. Quirk ff not reserved: cap46921->46921 CCC, cap46920->0 FAIL (flipped 46917 would fit +3 spare), cap46919->46917 CCR, cap46918->46917, cap46917->46917, cap46916->0. Non-monotonic 46920 fail vs 46919 ok. Singles: 10k text 79->79/78->0, 1k rand 1006->1006/1005->0, RRC mix 50215->50215/50214->0.
- XCODEC API: encode 0 = dst-too-small/error (APPLE-DOC). Consistent direction (0 on no-fit).
- Others: no cap sweep.
Verdict: AGREE (FALLBACK numbers + XCODEC API direction). Quirk SINGLE (FALLBACK only).

## 2. Cross-codec / forged-size (flush 2/9: XCODEC base)

C05 E05 decodes all levels:
- XCODEC §4: 8/8 self 0xE05 decodes E00/E01/E05/E09 (TEXT4K + TEXT256K), ret==sn ok1.
- PADDING §0: 6/6 subset all decode under E05.
- HASHSIZE §0: 36/36 (9 files x4 sels) decode under 0xE05 byte-identical MATCH_E05=1.
Verdict: AGREE (3/3: 50/50 total decodes ok).

C06 ZLIB false-accept LZMESH:
- XCODEC: 11/16 false-accept. Single small comp ret=en-5 exact (27->22,116->111,49->44,289->284, 2404->2399,107->102). Single large (ds0 low16=0) 0. Single raw 0. Multi comp-first ret=ds0 exact (9536/9916/13379/16139/49075). F1 staged 92794=16385+32768+43641, 100% verbatim matches. LZFSE/LZ4/LZMA 48/48 zero on LZMESH. Reverse foreign->LZMESH 46/46 zero.
- Others: no cross-codec numbers.
Verdict: SINGLE (XCODEC only). No conflict.

C07 forged ds regimes:
- XCODEC: raw first (single+multi) all wrong->0 (7/7 x4 streams). Comp few-token single (tc1-7) wide minus (-1000..-1->forged, +->0). Comp many-token ALPHA single (tc1699) narrow plus [+1,+2] (extra 0f/0f08 det x3), minus->0. Comp multi uniform narrow minus [-2,-1]->sn+delta, +->0. Comp multi MIXED (tc4) narrow plus [+1,+2] (extra 84/f284 det x3), minus->0. Extremes x2/0/MAX/MAXSIZE/BIT31 0 in 65/65. EXACT dst: minus1 same LARGE; plus1 MIXED EXACT ret cap (trunc), LARGE ret sn+1.
- Others: no forged-ds numbers (TERM cuts, not ds forges; PADDING flips lanes, not ds).
Verdict: SINGLE. No conflict.

C08 S4.7 1991 / LZFSE-on-ZLIB:
- XCODEC: 1991 not observed (observed 22/111/44/284/9536/9916/13379/16139/49075/92794/2399/102/111). 1991=one corpus instance of LEN/ds0/en-5 rule. LZFSE-on-ZLIB 0/6 (NOT REPRODUCED).
- Others: no claim.
Verdict: SINGLE.

## 3. Mode boundaries (flush 3/9: MODESEL base)

C09 count<=10 -> RAW, boundary 10/11:
- MODESEL: 0/103 HUFFMAN count<=10. Smallest HUFFMAN lit11/tok24/len30/dis49. RAW<=10 multi n~100+ rows. Pair lit10 RAW vs lit11 HUFFMAN (skew90_50 e05 flags 0x0042 bs21B). Formula 8n<=n+73: 10:80<=83 T->RAW, 11:88<=84 F->Test4.
- PADDING §4/§5: S5.5 count<=10->RAW (causes ib3-6 gap, no small HUFFMAN). No HUFFMAN N<=10 observed. AGREE threshold.
- S313: len5 RAW (payload ff f6 ff ff 00 distinct3 multi, count5<=10 -> RAW). AGREE instance.
Verdict: AGREE (3/3 on threshold + no-HUFFMAN<=10).

C10 count0 -> RAW:
- MODESEL: 81/81 count0 RAW (dis78 len3). No lit0/tok0.
- S313: dis0 RAW c0->0B. AGREE instance.
Verdict: AGREE.

C11 single-distinct -> REPEAT:
- MODESEL: REPEAT lit 1/22/100/500/1000/5000 n18, tok all1 n101, len1/2 n29, dis all1 n29. 0/572 RAW single count>0. Gap 3..21 unobserved.
- S313: lit1 REPEAT (41), tok1 REPEAT (07). Both count1 single->REPEAT. AGREE instances.
Verdict: AGREE (S313 instances fit; gap remains OPEN both).

C12 HUFFMAN minima (apparent conflict):
- MODESEL: smallest observed HUFFMAN lit11, tok24, len30, dis49 (143 blocks, small-input corpus).
- PADDING §5: "min litc HUFFMAN=847 (vec20 blk43131, vec36 blk30826). Min 847." (78 COMP, 42 files 5K-500K).
- Magnitude: 847-11=836 (lit).
- Candidate explanation: corpus minima, not thresholds. PADDING corpus lacks small-count HUFFMAN vectors (smallest HUFFMAN input ~?; MODESEL corpus has bin2_110/per10/skew90_100 small). Both AGREE threshold is >10 (C09) and no HUFFMAN<=10. PADDING min is sampling artifact, not universal floor. No threshold conflict.
Verdict: AGREE on threshold; APPARENT CONFLICT on corpus-min only (C12-MIN, explain sampling).

C13 same-n entropy flips (Test4):
- MODESEL: n11/12/24/31 flips (e.g. n12 lit HUFFMAN vs dis RAW distinct9; n31 tok HUFFMAN vs tok RAW distinct15). Large uniform RAW lit32/50/100/200/256 distinct==count.
- Others: no same-n numbers.
Verdict: SINGLE.

C14 flag decode:
- MODESEL: modes from flags 2:0/5:3/8:6/11:9.
- S313: flags 0x0009 -> 1/1/0/0 REPEAT/REPEAT/RAW/RAW. Matches decode.
- FALLBACK: flags 0x000a L2 T1 N0 (lit2 HUFFMAN tok1 REPEAT) + 0x0000 all-RAW (MIXED §2: footer 0000...). Matches decode.
Verdict: AGREE (3/3 decode consistent).

## 4. Termination returns (flush 4/9: TERM base)

C15 raw missFF (FF amputated) vs comp missFF:
- TERM: raw 1B missFF exact1->1 Y, plus1->0 mlen1; raw 100K missFF exact->100000 Y, plus1->0 mlen100000; craft 3-raw missFF exact->3500 Y. Comp single (1K/100K) missFF all 7 caps->0 mlen0. Comp multi missFF big->0 mlen445176/415665 (all-but-last), half->Y (cap filled first).
- FUZZ truncs: 198/200 zero, 2/200 len-same. Both len-same = raw-only cut L-1 (base1-rand4k, base5-rand255). Same L-1 cut on all 6 comp streams ->0.
Verdict: AGREE (raw L-1 exact->len-same/success; comp L-1->0). Counts: TERM 3 raw Y + 2 comp-zero shapes; FUZZ 2 raw Y + 6 comp-zero.

C16 undersized / truncation ret==cap:
- TERM: full minus1/half all Y (999/500, 99999/50000, 499999/250000...). Trunc cap<=written Y (250000/1750/500/8386/49996/1000/505...). 0 pok=N, 0 ret>cap.
- XCODEC API: decode returns dst_size on truncation (partial, no error), 0 on error (APPLE-DOC compression.h:197-265). EXACT dst plus1 MIXED ret sn (trunc, no error).
Verdict: AGREE (measured + doc same rule).

C17 exact-buffer quirk (trunc + cap==written -> success-looking):
- TERM: FIRES raw all cuts + comp mid-block/mid-footer/multi-missFF/boundary with cap==decodable-prefix (134226/84606/1010/49997/1005/3500/100000/1). NOT firing single-comp missFF nominal-exact (1000->0 mlen0, written==0). Rule: source-out-no-END -> written iff written==capacity else 0. Silent correct prefix always (mlen==written).
- FUZZ chain: raw replay fills capacity exactly no look-ahead, exhausted-source + written==capacity returns capacity; comp fails strict footer/look-ahead ->0. Same rule.
Verdict: AGREE (same formula, both cite raw-vs-comp split).

C18 trailing after END ignored:
- TERM: fullPlus00/fullPlusFF exact+huge ->500000/3500 Y (6 trials).
- Others: no trailing-byte numbers (PADDING 0 trailing 42/42 walks, FUZZ zero-trailing asserts, but no decode-with-trailing trials).
Verdict: SINGLE (TERM only decode verdict). Walk-zero-trailing AGREE (PADDING 42/42, FUZZ 5200 asserts, TERM walks OK).

C19 1B gate for trailing comp block:
- TERM R4: B+1B vs B+8B identical 4/4; M1b0+1B vs +8B identical 4/4. 1 following byte suffices (C7 shape). 16 trials.
- Others: no gate numbers.
Verdict: SINGLE.

## 5. Padding bytes (flush 5/9: PADDING base)

C20 suffix payload + pad-above-leading:
- PADDING: 349/349 suffix pad lanes single-1 (bit k=1, k+1..7=0) or none when FULL (51 FULL, 0 extrabyte). Tiny 4/4: per16 orig02 k1, per64 orig08 k3, match5k 71 02 (9b), incr orig20 k5. Large 345/345 single-1. Multi-flip 19/19 confirms k. 1 anomaly + 2 noncontig resolved to single-1 (false PASS 4/4128 0.1%).
- MODESEL §1/S5.5.b + §3: 9+ suffix-only lanes 5B (payload1+index4). Payload exactly v>>3 (v=d+7). Examples per9 0x02, per17 0x03, per32 0x04, per50 0x07, per100 0x0D, per200 0x19, per500 0x20/0x1F/0x3F. Padding zero above (leading accounted). No stale residue. No non-zero padding (above leading).
- Numeric mapping: PADDING k==sb, pad bit k==MODESEL leading-1, bits k+1..7==MODESEL padding-zero. E.g. sb1 orig02 both (PADDING per16, MODESEL per9). Bytes AGREE.
Verdict: AGREE numeric (payload=v>>3, 1 then zeros). Verdict-word SPLIT: PADDING "S5.6.b REFUTED universal, REFINED suffix 1+zeros" vs MODESEL "S5.6.b HOLDS for suffix when leading accounted". Same bytes, pad-definition differs (PADDING pad incl leading; MODESEL pad excl leading). Terminology CONFLICT only (C20-WORD).

C21 symbol pad zeros + NZ exceptions:
- PADDING: symbols zeros 76/78 when no suffix to lane (dc0: 76 ZERO +23 FULL +13 NZ; dc>0 symbols lanes 2 ZERO +2 NZ). 13 NZ dc0 truly unused (multi-flip 5/5): 7x C0/C1 k1 pad96, 4x k2 varied (4/18/4/32), 2x k7 single-1. Same-offset stale falsified. Speculative explains vec37 blk0 (lc16) 6 lanes, not others (lc5).
- MODESEL: "No stale residue. No non-zero padding." scoped to 9+ suffix-only lanes (payload=v>>3, padding zero). No symbol-lane NZ sweep. S5.5.b UNPROVEN (no residue observed, indistinguishable).
Verdict: AGREE (no clear rollback residue; PADDING 1 possible case vec37, MODESEL none in 9 lanes). PADDING 13 NZ SINGLE (MODESEL did not sweep symbol lanes).

C22 lane len ceil + extrabyte:
- PADDING: extrabyte 0/516. Tiny 1->1/3->1/9->2/5->1 4/4 ceil. Uniform 14424->1803/14352->1794 exact. First bytes 10/10 FULL (FFFFFFFF).
- MODESEL: 143/143 cur==bend exact, encoder minimal exact. 9+ suffix-only 5B minimal (no extra).
Verdict: AGREE (minimal, no extra byte).

C23 suffix-only 5B shape:
- PADDING: tiny H=0 1 distance L0=1-2 L1-7=0, index 01 00 00 08 / 02 00 00 10 (4B). Total pay1-2+idx4.
- MODESEL: suffix-only bitstream 5B payload1+index4.
Verdict: AGREE (1B payload + 4B index).

## 6. Field values (flush 6/9: S313 base)

C24 S3.13 16M bytes 27B:
- S313: BYTES=01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff. sha256 4a6f55... Size 27 (wc/stat/xxd/od agree). 78/78 fields CONFIRM. Det 2/2. Roundtrip 16777216/16777216.
- FALLBACK §0: Run16M bytes = S3.13 exact: 01 00000001 1000 1000 41 07 fff6ffff00 0900 0100 0500 0100 0000 ff. (Spacing differs, bytes identical: 00 00 00 01 / 10 00 / 10 00 / 41 07 ff f6 ff ff 00 / 09 00 01 00 05 00 01 00 00 00 / ff.)
Verdict: AGREE (27/27 bytes identical).

C25 S3.13 fields (bo/fo/flags/counts/token/len/match):
- S313: bo16 fo16 equal, C4 16>=9, C5 16<=16, C6 16<16777216, C7 26<27, region 7B 41 07 ff f6 ff ff 00, bs 0B empty, flags 0x0009, tok1 len5 lit1 dis0, C8-C12 pass, consume 1+1+5+0=7==region, lit 41 tok 07 len ff f6 ff ff 00, token 07=00000111 lit0 new0 rep0 len7 escape, extra ff->u32 f6 ff ff 00=16777206, cursor 1+4=5==lc, match_code 16777213 match_len 16777215, d1 rep0 recent0=1, total 1+0+16777215=16777216==ds, END ff@26, block len 26, walk END==len-1 0 trailing.
- FALLBACK: run10k REPEAT 07 lit0 rep0 len7 escape len9999 (same token 07). Tie/OVER regions start with lit, first COMP lit>=1. C6 fo<ds (same C6).
- MODESEL §0: 'A'x1000 flags 0x0009 tok1 len5 lit1 dis0 empty bs. Same shape as 16M (counts identical, len bytes differ by length).
Verdict: AGREE (3/3: flags/counts/empty-bs/token07/C6 consistent).

C26 run en27 constant:
- S313: 16M run ->27B.
- XCODEC: RUN_A 4096 ->27B, RUN_A 262144 ->27B.
- TERM R1-B1K: 1000B run ->27B 1 comp block.
Verdict: AGREE (4/4 shapes 1K/4K/256K/16M all 27B runs).

C27 degenerate empty/1B/2B:
- HASHSIZE: empty ff, 1B 00 01 00 00 00 41 ff, 2B 00 02 00 00 00 41 42 ff. All sels same.
- DISTMAX: 0B->ff, "A"->00 01 00 00 00 41 ff, "AB"->00 02 00 00 00 41 42 ff. Exact.
- TERM R1-A1: 1B enclen7 00 01 00 00 00 41 ff.
- MODESEL §0: 0B->1B ff, "A"->7B RAW+ff, "AB"->8B RAW+ff. Exact walks.
Verdict: AGREE (4/4 bytes + lens 1/7/8).

C28 framing walk formula:
- FALLBACK: tag00 +5+u32, tag01 +u16(@7)+10, ff end. 12 vectors exact sum ds==inlen ff final trailing0 roundtrip.
- XCODEC: tag00 +5+u32le, 01 +u16le(+7)+10, FF end. Own bwalk.
- TERM: tag00 5+u32le, 01 u16le@7+10, FF END. Walks OK all streams.
- PADDING: tag00 5+u32le, 01 u16le@7+10, FF ends. 42/42 sum==len END final 0 trailing. C1-C7 78/78 C8-C12 78/78.
- MODESEL: tag walk + u32le ds + u16le offsets + 10B footer. 143/143 exact pos==enc sum==input.
- HASHSIZE: 36/36 exact sum==in END final 0 trailing.
- DISTMAX: walk rc0 sum==input END last ALL 40+ incl 268MB/1GB/2GB crafts. C1-C12 all1.
- FUZZ: walk-exact asserts (tags/advances/sums/FF-final/zero-trailing + payload) 5200 cases.
- S313: block len fo+10=26 END@26==len-1 0 trailing sum==input.
Verdict: AGREE (9/9 same formula, all walks exact).

C29 C-constraints + cursor:
- MODESEL: C1/C4/C5/C6/C7 all1, C8-C12 all1, cur==bend 143/143 exact.
- PADDING: C1-C7 78/78, C8-C12 78/78.
- DISTMAX: C1-C12 all1 every dumped comp block. S3.2 cursor_end==bo every no-Huffman 12+ samples.
Verdict: AGREE (3/3 all-pass + cursor exact).

C30 scratch sizes:
- XCODEC: E05 1388428/65536, E00 323468/65536, E01 1372044/65536, E09 8728460/65536.
- TERM: dec65536 enc1388428 (E05).
- PADDING: dec E05/E00/E01/E09=65536, enc E05=1388428.
- S313: dec65536 enc1388428.
- DISTMAX: dec65536 enc1388428.
Verdict: AGREE (5/5 E05 1388428/65536; 2/2 dec65536 all levels; E00/E01/E09 enc SINGLE XCODEC).

C31 host:
- FALLBACK/XCODEC/S313/HASHSIZE/DISTMAX/FUZZ: macOS 27.0 26A428 arm64, clang 21.0.0 (HASHSIZE +Python3.14.6, DISTMAX +34GB).
- TERM: macOS 27.0 26A428 MacBookPro18,4 (same build).
- MODESEL/PADDING: no host line.
Verdict: AGREE (7/7 listing same build).

C32 recent init + first-byte:
- FALLBACK: recent[0]=1 CONFIRMED (run10k rep0 dist1). Slots1-3 OPEN. First-byte to lits CONFIRMED (enc[9]=0x41==input[0], first COMP lit>=1). Parse pos1 OPEN.
- S313: dist rep0 recent[0]=1 d1 CONFIRM*. U2 only recent0==1 proven, slots1-3/MTF/persist/save-restore untested. First-byte literals[0]=41. U8 alternative (token incl first) not ruled out arith alone.
Verdict: AGREE (both: slot0=1 proven, slots1-3 OPEN; first-byte observed, pos/alternative OPEN).

## 7. Hash / prefix (flush 7/9: HASHSIZE base)

C33 minimal multi D0:
- HASHSIZE §1: D0min=16385. All files/levels. No D0<16385. 8 content x4 sels. Examples: F_text e00 16385, e01 28012, e05/e09 31973; F_mut e01/e05/e09 16385; tokenheavy e01 22242 e05 23450 e09 23459 e00 16385; sparsemu e01/e05/e09 17309.
- XCODEC §2/§6: multi ds0=9536 (ALPHA8-256K nb7), 9916 (ALPHA16-256K nb9), 13379 (ALPHA32-256K nb7), 16139 (ALPHA64-256K nb6). All <16385. Walk valid sum==sn selfok1.
- TERM R2/R3: D0=16772 (rand4-500K), 26749 (words-500K). Both >16385 (consistent with HASHSIZE floor, no help).
- Magnitude: max gap 16385-9536=6849; 16385-9916=6469; 16385-13379=3006; 16385-16139=246.
- Candidate explanation: HASHSIZE floor is corpus-limited (N200k F_text/F_mut/tokenheavy/sparsemu), not universal. XCODEC ALPHA corpora (256K high-entropy) trigger smaller first blocks. HASHSIZE "All files/levels. No D0<16385 found" overgeneralizes sample to population. Rule: D0min depends on content/level; 16385 is min for HASHSIZE corpus only.
Verdict: CONFLICT (C33-D0MIN, 4 counterexamples, max 6849B). HASHSIZE universal reading FALSIFIED by XCODEC.

C34 hash_bits steps / clamp:
- HASHSIZE: S5.7.d UNPROVEN evidence against. L9 steps 32767 (19->20) + 65535 (20->21): first COMP identical across (text 11/11 YES fd5350 next-header, outlen 5525/10719 flat; tok smooth +1 dip -12 within bucket; sparse +1). 46/46 non-fallback/tail diff-hash YES. 14 NO all fallback/tail with same-hash controls. 8191/16383 untestable (need N1<thr<N2 both >D0>=16385 impossible). Clamp 18/21 no evidence (e01/e05 all hc18, e09 no divergence 19/20/21).
- Others: no hash-step numbers (S313 U12 hash untouched; DISTMAX/FALLBACK/MODESEL/TERM/PADDING/XCODEC/FUZZ silent).
Verdict: SINGLE (HASHSIZE only). No conflict. Note: C33 conflict reopens U1/U2 testability (if D0<16385 exists, 16383 step may be testable with ALPHA corpus).

C35 prefix-causality S2.9.b:
- HASHSIZE: HOLDS with 2 quals else FALSE. 38/40 same-size YES, 2/40 NO (mut N200k/N100k L50k rand e00 single-vs-multi fallback). 46/46 diff-hash non-edge YES. Quals: (1) whole fallback single-vs-multi (13/34 mut small-n + 2/40 same-size), (2) tail-merge remainder<9 (D0+1 cases, thr 9 two boundaries: text 31974-31981 single vs 31982 [31973,9]; mut 76360-76367 merged vs 76368 [16385,59974,9]).
- Others: no causality matrix (FALLBACK whole fallback consistent direction, no prefix test).
Verdict: SINGLE (numbers). Direction AGREE with FALLBACK whole-fallback existence.

C36 levels E00 largest, E05≈E09:
- HASHSIZE N200k F_text: e00 109141 vs e01 34337 vs e05/e09 32251 (same ds, elens 10572/10571 +16329/16330). F_mut: e00 197227 vs e01 61996 vs e05 59798 vs e09 59759.
- XCODEC TEXT4K: E00 2404 vs E01 107 vs E05/E09 116. TEXT256K: E00 150495 nb6 vs E01/E05/E09 107/116/116 single.
Verdict: AGREE (both: E00 >> others; E05≈E09 within 0-39B).

## 8. Distance maxima (flush 8/9: DISTMAX base)

C37 decoder max = C13 relative, no absolute cap:
- DISTMAX Q2: 6 boundary pairs both sides exact: 4K d4101=dst ACCEPT d4102 REJECT; 33M d33554433=dst ACCEPT +1 REJECT; 67M dst=2^26+1 ACCEPT +1 REJECT; 268M dst ACCEPT +1 REJECT; 1G dst ACCEPT +1 REJECT; 2G d2147483641=MAX-6 ACCEPT+exact, d2147483642=MAX-5 ACCEPT, d2147483643 REJECT. Round caps 2^24/25/26/28/30 all ACCEPT when C13-legal. Max demonstrated 2147483642. Theory ~MAX-2 untested.
- Others: no max-distance boundary numbers.
Verdict: SINGLE. No conflict.

C38 encoder window / L9 horizon:
- DISTMAX Q1: L5 non-monotonic lottery (2^20 HIT3972, 2^22 HIT3649, 8M MISS0, 12M HIT2775 same seed; 2^24-1/2^24/2^24+1 mixed HIT/MISS by seed; 19M/24M/2^25 MISS). L9 finds >=40M (2^24-1 HIT2714, +1 HIT2716 same inputs L5 missed; 2^25 HIT1372 3/3; 36M HIT; 40M HIT D41943040 exact; 44M MISSx3; 48M/2^26/2^28 MISS). Horizon H in (40M,44M] encoder-side. 2^31-1 infeasible D+L>MAX2147483647.
- Others: no window numbers.
Verdict: SINGLE.

C39 suffix formula v=d+7, sb=floor(log2(v))-3, payload v>>3:
- DISTMAX Q3 table: k0 1..8, k8 2041..4088, k9 4089..8184, k20 8388601..16777208, k21 16777209..33554424, k22 33554425..67108856, k23 67108857..134217720, k24 134217721..268435448, k25 268435449..536870904, k26 536870905..1073741816, k27 1073741817..2147483640, k28 2147483641..4294967288, k29 4294967289..8589934584, k30 ..17179869176, k31 ..34359738360. d0 unrepresentable min1. k31 point d17582522368 dst67M REJECT. k<=28 each >=1 C13-legal ACCEPT. k>=29 min 4294967289>MAX>=dst always C13-reject. No k check (all C13-legal k<=28 accept). Gap 2^35-8=34359738360 vs ~2^31 ~16x.
- PADDING: v=d+7 (per2 d2 v9 sb0 0b; per16 d16 sym0F sb1 low7; per64 sym1F sb3; match5k sym4F sb9; incr sym2F sb5; d16/64/5000/256 all %8==0 low3=7). Lane payload=v>>3 checks (tiny 4/4, large lanes).
- MODESEL §3: payload=v>>3 fully (sb+1 bits), 12+ lanes exact (per9 02, per17 03, per32 04, per50 07, per100 0D, per200 19, per500 20/1F/3F for d256/244/500). Distance=(t<<3)+low3-7, t=v>>3.
- Cross-check: d2->v9 log2 3.x floor3-3=0 => k0 (DISTMAX k0 1..8 contains 2). d16->v23 floor4-3=1 => k1 (table gap, interp 9..24 contains 16). d2041->v2048 log2 11-3=8 => k8 min (matches). d64->v71 floor6-3=3 => k3 (interp). All consistent.
Verdict: AGREE (3/3 same v/sb formula + payload).

C40 terminator c0 / tok values:
- FALLBACK: 16 terminator c0=lit3/new0/rep0/len0. Non-term lasts c7/ff/07/cf. Lit3 escape 16/16, small-lit 00/40/80 OPEN 0/100+.
- MODESEL: tok1 payloads FF/c0 (c0 observed as tok). REPEAT constant fill.
- S313: tok 07 (run, not terminator).
Verdict: AGREE (c0 exists as tok; terminator role SINGLE FALLBACK).

## 9. Fuzz / mutation (flush 9/9: FUZZ base)

C41 sweep 5200:
- FUZZ: CASES5200 pass5200 anom0. Empty6. >=1 comp3557. Raw-only nonempty1637. Max blocks3. Max enc65542. Tot orig120928070 enc67016228. Wall341.6s. Asserts walk-exact + roundtrip + det2x.
- Others: no 5200 sweep (TERM 397 trials +9 survey, XCODEC 80+30 cross +72+55 forge +64 sweep +8 levels +..., PADDING 42 files/85 blocks/516 lanes/4128 flips, MODESEL 143 blocks/572 rows, HASHSIZE 650+ encodes/544+40, DISTMAX 40+ streams, FALLBACK 12 vectors +200 blocks +500 mixed, S313 1 vector det2x).
- Walk-exact direction AGREE all (C28). Roundtrip/det AGREE (all report 100% selfok/match where tested).
Verdict: SINGLE numbers. Direction AGREE.

C42 flips 200:
- FUZZ: zero62 len-same21 len-diff117 other0 timeout0 crash0 io-error0. Expect mix zero + len-diff + rare len-same (pad/unused).
- PADDING: 516 lanes x8=4128 flips. Pad bits PASS (unused OK), data FAIL. k low-FAIL contiguous 514/516. False PASS 4/4128 0.1% (text-repeat, resolved combos). Multi-flip 19/19.
- Qualitative: both observe pad/unused flips -> PASS/len-same (no checksum, silent corrupt len-diff common).
Verdict: AGREE qualitative (pad->len-same exists). Quantitative incomparable (whole-stream 200 vs lane-final-byte 4128, different denominators).

C43 truncs 200:
- FUZZ: zero198 len-same2 len-diff0. 2 len-same = raw-only L-1 (base1-rand4k, base5-rand255). 6/6 comp L-1 ->0.
- TERM C15: same split (raw L-1 exact Y, comp L-1 0). Counts TERM 3 raw Y shapes + 2 comp-zero shapes.
Verdict: AGREE (see C15). Combined: raw L-1 Y 5 instances, comp L-1 zero 8+ shapes.

C44 no crash/hang:
- FUZZ: 0 timeout/crash/io-error across 400 mutated + 5200 sweep.
- Others: no crash counts (TERM 0 pok=N 0 ret>cap; XCODEC no garbage except ZLIB stored-copy + LZFSE-on-ZLIB 341 garbage ncorr0).
Verdict: SINGLE (FUZZ only timeout/crash matrix).

## Summary

CLAIMS=44 rows (C01-C44). SHARED=30 (C02,C03,C04,C05,C09,C10,C11,C12,C14,C15,C16,C17,C20,C21,C22,C23,C24,C25,C26,C27,C28,C29,C30,C31,C32,C33,C36,C39,C40,C42,C43). SINGLE=14 (C01,C06,C07,C08,C13,C18,C19,C34,C35,C37,C38,C41,C44 + C04-quirk/C21-NZ parts).
PURE-AGREE=26 shared. SPLIT (agree+conflict)=3 (C02,C12,C20). HARD-CONFLICT=1 (C33).
CONFLICTS=4 ids: C02-RULE 4B window latent; C12-MIN 836 corpus-min apparent; C20-WORD terminology; C33-D0MIN 6849B hard.
SKIPPED=none (9/9 present).

Counts:
- CLAIMS=44
- CONFLICTS=4 (C02-RULE, C12-MIN, C20-WORD, C33-D0MIN). Hard falsify=1 (C33).
- SKIPPED=
- AGREE-component=29/30 shared (26 pure + 3 split). SINGLE=14.

## Unresolved list (needs probe, not verdict)

U1 C02-RULE window sum=inlen+1..+4: FALLBACK predicts collapse, HASHSIZE-hyp predicts keep. Needs crafted multi with sum_blocks in window (mutate tie RC +1..+4B interior, hold C6). Decides rule phrasing.
U2 C33-D0MIN: re-scope HASHSIZE floor to corpus; retest 16383 hash step with ALPHA corpus (D0 9536<16383 enables N1<16383<N2 both multi). May reopen HASHSIZE U2.
U3 C12-MIN: confirm PADDING corpus lacks small HUFFMAN by design (input sizes 5K+); run MODESEL small vectors (bin2_110/skew90_50) through PADDING parser, expect lit11 HUFFMAN lanes.
U4 C20-WORD: unify pad definition (incl vs excl leading-1) across S5.6.b/S3.11. Bytes agreed; spec text must pick one.
U5 Single-source gaps: forged-ds window determinant (XCODEC U1), plus-extra source (U2), minus-tail divergence (U3), 1991 instance (U4), LZFSE-on-ZLIB shape (U5), trailing>1B/valid-after-END (TERM U5), bad-tag mid-stream (TERM U6), empty-ff cap0 (TERM U4), small-lit terminators 00/40/80 (FALLBACK U2), parser save/restore lazy-C (FALLBACK U3), slots1-3 (FALLBACK U4/S313 U2), scratch-cap S5.4.d (FALLBACK U1), ib14-23/ib3-6 (PADDING U4/U5), lanes1-7 order (PADDING U7), codelen start (PADDING U8), symbol NZ C0 cause (PADDING U1/U2), L9 horizon shape (DISTMAX U1), MAX-5..MAX-2 (DISTMAX U2), k>=29 path (DISTMAX U3), second build R3.41 (all).








