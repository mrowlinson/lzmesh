# CONSISTENCY_B2d — black-box findings last slice (clean-room)

Scope: 6 sibling finding files only. Numbers-first, terse fragments.
Wall: LZMESH docs L-ranges only; no search on LZMESH docs; sibling read-only; scratch only here.

## 1. LENBOUND.md — PRESENT
- dec_scratch 65536, enc_scratch 1388428
- walk: 14 Apple streams PASS, sum ds==N, END final, trailing0, slack0
- threshold stored/compressed 21/22 (N21 RAW27B vs N22 COMP23B)
- base A N100 23B: ds100 bso12 fso12 flags0x0049 tok1 len1 lit1 dist0; tok0x07 lit0 new0 rep0 len-esc; len0x5a=90 cons1; match_code97 match_len99 total100; ret100 ACCEPT
- base B N1000 27B: ds1000 bso16 fso16 flags0x0009 tok1 len5 lit1 dist0; len_pay ff de030000 u32 990 cons5; ret1000 ACCEPT
- base C abc30 25B: ds30 bso14 fso14 flags0x0208 tok1 len0 lit3 dist1; tok0xb9 lit2 new1 len25; dist sym0x02 sb0 low3_2 d3; ret30 ACCEPT
- 255-redundancy: N264 len fe (254,1B) vs N265 len fffff000000 (255,5B); value255→5B
- escape-tail boundary: has0 reject, has1 accept (exact)
- 255-limb: has0..3 reject, has4 accept (exact 3/4)
- C20: leftover1+2 reject at cons0,1,5; exact accept all three; == not <=
- count0+escape reject (A0,B0); count0 no-escape accept (C0)
- verdicts: S3.10.a CONFIRMED; C16 CONFIRMED; C20== CONFIRMED (INFERRED via framing-PASS elimination; decoder 0 no reason)

## 2. REPEATDIST.md — PRESENT
- dec_scratch 65536, enc_scratch 1388428
- degenerate: empty 1B ff; "A" 7B 00 01...41 ff; "AB" 8B; A*21 RAW26+1=27B; A*22 COMP23B; threshold n<=21 stored, n>=22 compressed
- A*16M 27B byte-identical S3.13 vector: 01 00000001 1000 1000 41 07 ff f6ffff00 0900 0100 0500 0100 0000 ff; flags0x0009 t1 l5 lit1 d0 modes1,1,0,0 br7 bs0
- cursor rule: RAW count, REPEAT 1B if count>0 else 0, HUFFMAN 0; order lit,tok,len,dist; pred==br on 500+ blocks
- Q1a sb0 count1: AB100 d2 sym0x01; per3 d3 0x02; per4 d4 0x03; per8 d8 0x07; bs0; 1B x1 exact, 0 suffix bits
- Q1b sb>0 count1 single lane t=v>>3 (sb+1 bits LE LSB-first, zero pad): per9 d9 0x08 pay02; per16 d16 0x0f pay02; per25 d25 0x10 pay04; d600 0x37 pay4b=75; d1000 0x37 pay7d=125; d2000 0x3f payfa=250; d5000 0x4f pay0271=625; d9000 0x57 pay0465=1125; 8 cases sb1,2,6,7,9,10
- Q1c count2..8 same sym 0x18 independent suffixes 1/lane: sm2 disc2 pay08 09 d57,65; sm3 +0a d73; sm4 +0b d81; sm5 +0c d89; sm6 +0d d97; sm8 disc8 pay08..0f d57..113 all planted order; 1B x count exact
- Q1d count20/40 REPEAT dist 1B: cyc8_20 disc20 br314 bs45; cyc8_40 disc40 br414 bs59; cyc5_20 disc20; cyc4_20 disc20 sym0x10
- Q1e packing: k/lane used=sum(sb_i)+1 (k suffixes LSB-first + single leading 1 top), len=ceil(used/8), pad0; L9 lane0 0x40 (000+000+1); L10 lane1 0x49 (001+001+1); c5n9 lane0 0x58 (000+011+1); c4n9 lane0 0x10 sb2 (00+00+1); mixed lane0 6+0+1=7b len1 vs lane1 6+6+1=13b len2; sb0 lanes len0 (evict1 lane4=0, evict2 lane4=0); 22 single +6 double +2 mixed +2 sb0-len0
- S3.11 text "suffix_bits-bit value" WRONG; should be sum(sb)+1 per lane; formula distance=(8<<sb)+low+8*suffix-7 HOLDS; encoder inverse omits leading-1 packing
- Q2 rep vs new: same sym diff suffix → repeated-new (fc new len28, disc==N); same D → rep after first (fc + c7x + c0, disc==1); new d1 after eviction 0x00; terminator c0 rep0 len2; 0/50+ new for D in recent
- Q3 tok/len sanity: count0 RAW 0B (lnc0 AB24, multiblock blk1/2 lnc0 br0, disc0 A22/A16M, tkn0 never 0/500+, litc0 never 0/500+, REPEAT0 never 0/500+ incl 300-trial hunt); count1 REPEAT 1B exact (A22 41 07 0c → 1+21=22; A64 0x36=54 → 1+63=64; AB100; per16; blk3 lnc1; d600/d1000); large REPEAT dist YES 20/40, tok/len/lit NONE 0/300+ hunt +200 random +50 selector
- verdicts: S3.2.d symbols CONFIRMED, no-prev-block CONFIRMED single-block, own-table/mode-reuse PARTIAL/UNRESOLVED, cross-boundary state UNRESOLVED; S3.11 layout CONFIRMED 20+ D, formula CONFIRMED, S3.11.a TEXT WRONG (leading 1 transmitted), S3.11.b CONFIRMED, S3.11.c/d UNRESOLVED

## 3. UCLOSER.md — PRESENT
- dec_scratch 65536, enc_scratch 1388428
- walk 17/17 MATCH (14 single 0B..1000B + periods + rand + text; 3 multi 8/6/1blk 500KB); C+py agree; threshold 21 RAW / 22 COMP
- TERM U4 empty-ff cap0: 27 trials ff cap0/1/2/10/1028 ret0 mlen0; empty-src cap0/1/2 0/0; bad/00/01 cap0/1 0/0; ff+trail cap0/5 0/0; A1 cap0 0/0 cap1 1/1 cap2 1/1; ret0 all caps, 0-success vs 0-fail indistinguishable; CLOSED behavior, NARROWED impossible-distinguish
- TERM U5 trails: 104 trials (4 bases x13 trails x exact+huge) all ret==exact; trails 1..1024 incl valid raw+FF + full stream + trunc headers ignored; first END stops; CLOSED
- TERM U6 bad-tag: 566 trials 253 tags 02-FE +FF pos0 cap0/1 0/0 all (506); bad alone 0/0; prefix+bad+FF truncation rule (written iff written==cap else 0; raw byte-granular, cmp block-atomic + C7-passing complete contribute; undersized cap→cap Y); quirks cap1→1Y raw1+bad, cap100→100Y craft3 bad1, cap300→300Y bad2, cap16573→16573Y M8 bad1; raw payload all 256 values decode; C7 1 following byte lets complete cmp contribute; CLOSED
- TIEBREAK U1 len3-D672: 93 inputs (36 unique det x3) +50 det iters 0 len3 taken 0/93; thresh D8/12/40/200 L7 (L5,6 NOT tok3 dis0, L7,8 TAKEN tok4 dis1 sym07/0B/17/27) 16/16, D300/400/600 L8 (L7 NOT L8 TAKEN sym2B/2F/37) 6/6, D800 L10 (L7/8/9 NOT L10/12 TAKEN), D1000 L10 (L5-9 NOT L10/12/16/20 TAKEN sym37); rand D1000L6 5 seeds + hunt 50 seeds 0/55; distance-dependent 7 ≤200, 8 at 300-600, 10 at 800-1000, refines R-TB3 flat-7; len3 artifact; CLOSED
- TIEBREAK U2 suffix width: single-dist s1 D12 02 (2b), s2 D40 05 (3b), sb4 D200 19 (5b), sb6 D600 4B (7b), bit sb=1 always; multi 35x sym18 sb3 D57/65/73/81/89 cycle n2581 tok REPEAT 35xEE dis REPEAT 35x18 len HUFFMAN lit RAW 2021 lanes[13,5,5,4,4,4,5,4] idx4 roundtrip Y det3/3; brute-force width3 hits 8/8 (offs 83,18,18,15,15,15,21,17), width4 hits 0/8; encoder writes sb bits not sb+1; single 02/05/19/4B = s + stale bit 1<<sb (rollback S5.5.b); decoder reads s; S3.11.a CORRECT; CLOSED — DIRECT CONFLICT vs REPEATDIST Q1e sum(sb)+1
- TERM U1 fail order: 22 trials header/footer invalid 11/11 0/0 fast no writes; Tok1000 0 + silent full 2581; Len1000 0/0; order C8-C12 → look-ahead → replay (C16 after writes); validation fails lack quirk; NARROWED (needs 21-constraint matrix + 8B-vs-C7 + Kraft)
- TERM U2 RC-splice: RC raw100+R1K+FF cap1100/5000 0 mlen100 cap100 100Y cap50 50Y; CR R1K+raw10+FF 1010Y; RC rejects CR decodes asymmetric; INFERRED first-byte S4.1 → C18+C17 → 0; NARROWED needs lit0-splice control
- TERM U3 single build host only 27.0 26A428; NARROWED needs 2nd build R3.41
- TIEBREAK U3 rep ties: 36 files /155 toks new50 rep0 105 rep1/2/3 0; no ties; NARROWED needs proof
- TIEBREAK U4 hash length: D12L7 TAKEN P1==P2 5051..56 8th differ → hash ≤7B or multi; 7B vs 4B+min7 same; NARROWED needs static
- TIEBREAK U5 min9 vs min7: 24 trials D12 L5-10 all MATCH; 0xE00 all NOT tok1 dis0 encl79-82 literals-only; 0xE01/05/09 threshold 7 (L5,6 NOT tok3 dis0 L7-10 TAKEN tok4 dis1 encl53/54/55/55/55/55 identical); min7 at 1/5/9 none at 0 min9 at none; S3.9.c min9 contradiction stands; CLOSED
- totals ~920 trials; CLOSED TERM U4/U5/U6 TIEBREAK U1/U2/U5; NARROWED TERM U1/U2/U3 TIEBREAK U3/U4; 0 pok≠1

## 4. E00BUDGET.md — PRESENT
- walk 30/30 walk_ok=1 (tag 00→+5+u32, 01→+u16(off7)+10, FF final, trailing0, Σds==N, RAW byte-identical, C1-C7 hold); roundtrip 30/30 same-selector, 21/21 E00/E01 decode under 0xE05 byte-identical (one decoder)
- degenerates E00+E01: 0B→ff 1B; 1B→RAW+END 7B; 2B→8B same as E05
- RAW fallback E00/E01: n≤193→RAW n+6, n≥194→COMP on alpha64 prefix (threshold 193/194 enc199/195); alpha256-64K single RAW all 3 levels enc65542
- E00 exact content-independent: 100K 3blk 16385,32768,50847; 250K 6blk 16385,32768,62448,62448,62448,13503; 500K 10blk 16385,32768,62448x7,13711; 1M 18blk 16385,32768,62448x15,14127; 2M 34blk ...62448x31,14959; 5M 82blk ...62448x79,17455; warm-up 2blk; steady exactly 62448 zero variance 130+ blocks; same ds 1M 5/5 corpora incl tail14127 length-only
- every E00 block 200+: tok1 lenc5 lit=ds dist0; flags0x000a lit-HUFFMAN except zeros 0x0009 lit-REPEAT; boff15/16; dist0 200+/200+; enc 75182/187852/375576/751032/1501944/3754680 ratio→0.7509
- E01 same skeleton + rare matches: 100K/250K BIT-IDENTICAL E00 enc75182/187852; 500K enc375586 +10 b5 ds62444 tok2/lenc10/lit62442/dist0 b6 ds62443 tok3/lenc11/lit62435/dist1 rest identical first-div byte177666=b5 ds; 1M/2M/5M same counts 18/34/82 ~75% E00-identical rest tok2-3 dist0/1 ds62440..62448; b5/b6 zero 7/8-mer ≤1 6-mer ~15 5-mers → matches ≤6B no 9B min at E01; warm-up match-rich alpha4-1M 17182,34615 steady avg65945 ±0.13%, alpha16-1M 16344,32618 steady avg61861
- many-blocks quantified 1M: zeros E00=18 vs E01=1 vs E05=1 enc469/27/27; text 18 vs 1 vs 1 enc564992/78/79 ratio0.565; alpha4 18 vs 17 vs 15 enc250870/296565/293558 E00 SMALLEST; alpha16 18 vs 18 vs 28 enc500951/507461/596513 E00 smallest; alpha64 2M/5M E00=E01=34/82 vs E05=35/84; E00 count=ceil-by-budget(length) always
- budget fit B=[16384,32768,62448cap] spend=tok+lenc+lit+5dist: E00 non-last spend-B=+6 exact (b0 +7) ds-B=0 (b0 +1) 200+/200+ var0; E01 match-free identical +6/+7 100+; match blocks still +6 (b5 2+10+62442-62448=+6; b6 3+11+62435+5-62448=+6; PA-b6 3+15+62436-62448=+6); E01 alpha4 steady 14blk spend-B 0..+5 tok≈10407≈62448/6=10408 each new-dist costs 1+5=6 weight5 DECISIVE (w4→12490 w6→8921 obs10405-10409 140K+ samples); dist1 block resid vs B+6 w1:-4 w2:-3 w3:-2 w4:-1 w5:0 w6:+1 w8:+3; E05 control spend-B -36..+6 loose; start/cap b0 ds16385=B0+1 first-byte preload b1 32768=B1 b2 62448 cap binds; INFERRED +6=terminator (tok1+lenc5) after budget, parse==B footer=B+6; hard caps max tok10409 lenc1019 lit62448 dist10409 all <0x4000; scratch spend/16>0xf40 ⟺ spend≥62465 max obs spend62454 margin11 never triggers; C8-C12 + flags15:12=0 + modes≤2 on ~650 blocks
- prefix-causality: 200K shared/400K total common prefix 133228B BOTH E00/E01; b0-b3 ends130771 identical, b4 span174049-236497 straddles 200000 diverges +2457; E01-PB==E00-PB 300463, E01-PA 300473 +10 suffix-A match; no-fixed-block slope 0.750/B across 64K/128K/256K ±128B (+96/+128), 1M +113/+128 crossing ≤17B over trend, only wiggle E00 budget boundary input1048321 +37B not 1048576
- aux: determinism Y; single-block 1M ds no cap below 1M last-block spend«B (E01-text b0 spend57 vs B0); monotonicity E00<E01<E05 FAILS random alpha4/alpha16, holds text/runs

## 5. LEFTOVER.md — PRESENT
- dec_scratch 65536, enc_scratch 1388428
- walk 15 cases all walk_ok=1 sum==n END final 0 trailing; 0B→1B ff; 1B→7B raw; 2B→8B raw; 21B raw 22B comp threshold 21/22; A100 23B ds100; A1000/A10k/A100k 27B; AB1000 29B ABC1000 30B; period16-10k bs5B 0 HUFFMAN (dist suffix 1b); rand8-10k 2 comps ds9547+453=10000; rand256-10k raw; A16M 27B byte-identical S3.13; roundtrip all dec==n
- C18 lit +1→reject: A100 e23 ds100 bso12 fo12 fl0x0049 tc1 lc1 litc1 dc0 bytes 01 64000000 0c00 0c00 41 07 5a ...; replay 1+99=100; exact litc1 cap100→100 cap1000→100 acc; litc1→2 REPEAT leave1 cap100→0 cap1000→0 rej; litc1→0 rej C15; litc+2/+10 rej; litc+1 cap50→50 pre skip-when-trunc; RAW ins A50B50 lit2→3 cap1000→0 cap50→50 pre mode-independent; C11 2<=100 passes → C18; HOLDS
- C19 dist +1→reject: clean base ABAB+CDCD e29 ds200 bso18 fo18 fl0x0200 tc2 lc2 litc4 dc1 br 41 42 43 44 7f 87 41 59 01 dist0x01→d2 suffix0; replay 1+99+100=200; exact dc1 cap1000→200 acc; dc1→2 REPEAT C12 2<=2 passes leave1 cap1000→0 rej; dc1→2 cap100→100 pre cap199→199 pre skip; dc1→3 C12 3<=2 FAILS cap100 trunc→0 upfront C12 always vs C19 skip; AB10k tc1 dc1→2 C12 2>1 confounded; dc1→0 rej C14; HOLDS with C12 caveat
- C20 len +1→reject: A100 lc1 REPEAT [5a] cons1; exact lc1 cap1000→100 acc; lc1→2 leave1 cap100→0 cap1000→0 rej; lc1→0 rej C16; lc+2 rej; lc+1 cap50→50 pre skip; A50B50 lc2→3 leave1 cap1000→0 multi-token; C10 2<=100 passes → C20; HOLDS
- C21 tok remain→reject dedicated: naive tc1→2 REPEAT 0x07 esc lc1 cap100→0 cap1000→0 C16 fires first; tc2 lc2 1+99+99=199 vs ds100 cap1000→0 cap100→0 buffer d99=41 d100=cc d101=cc d198=cc 99B NOT written stop-early; dedicated 0x00 ins A50B50 e25 ds100 fl0x0040 tc2 lc2 litc2 dc0 br 41 42 07 47 28 replay A+49+(B+49)=100; forge ins 0x00 lit0 rep0 len0→len2 zero-data after tok2 tc2→3 bso/fo14→15 ne26 bytes 01 6400...0f00 0f00 41 42 07 47 00 28...; cap1000→0 dec0..99 correct dec100=cc dec101=cc dec102=cc 0 extra; cap100 exact→0 same; cap50 trunc→50 pre skip; needs-zero + rej + 0 extra → stop-after-fill dedicated C21; C21 cross-token vs C17 final-equality distinct; HOLDS dedicated
- C17 ds exact == after within-token clamp asymmetric: A100 ds100 cap1000→100; ds100→101 cap1000→0 cap101→0 rej; ds100→102 cap1000→0 rej; ds100→99 cap1000→99 pre cap99→99 clamp-acc; ds100→98 cap1000→98; AB10k ds10000→10001 cap20000→0 →9999 cap20000→9999 pre d9999=cc; C3/C6/C9-C11 pass ±1/±2 → C17/clamp; ds101 cap100 100<101 trunc→100 pre cap50→50 pre skip-when-trunc ds101 cap1000→0; E00 A10k e27 ds10000 fl0x0009 tc1 lc5 litc10000 dc0 tok0xc0 lit-esc→9999+len2 1+9999+2=10002 nominal 2 over cap10000→10000 cap20000→10000 cap10002→10000 clamp-accept never 10002/0; single-token 2-over clamp-acc vs multi-token 2-over after fill rej; trunc drop-END A100 e23 cap1000/cap100 trunc22/21/20/12/11→0 both caps even 100==ds → missing-END/C7/S4.8 not C17; trunc-drop-END cap100 written==cap→0 vs S4.8.a predicts 100 S4.8.a/b inaccurate single-block; HOLDS == after clamp
- boundaries table exact/+1/+2/-1/trunc all above
- unresolved: S4.8.a/b vs drop-END multi-block cap==first-ds OPEN; HUFFMAN leftover +1 OPEN (INFERRED same post-replay mode-agnostic); C19 suffix>0 (d16 1b) OPEN confound S3.4.b; no SYMBOL by design

## 6. TAGREJECT.md — PRESENT
- dec_scratch 65536, enc_scratch 1388428, algo 0xE05
- walk 14 corpora all walk_rc0 sum==input trail0 rt_match1: empty 0→1 0blk; A1 1→7 1blk; AB2 2→8; A21 21→27 1blk; A22 22→23 1blk; A100 100→23 1blk; AB500 1000→29 1blk; period16-4K 4096→49 1blk; alpha64-200K 200000→97 1blk; alpha4-300K 300000→89617 6blk 01x6 FF; alpha16-300K →177366 10blk 01x10 FF; alpha64-300K →226827 7blk 01x7 FF; alpha256-300K →300006 1blk 00 FF whole-input fallback; text1M 1000000→22080 3blk; degenerate empty ff, A1 00 01...41 ff, threshold A21 raw / A22 comp
- controls: raw-A ret1 d0=41; end-only ret0 d0=cc; end-only-cap0 ret0; enc-A100 enclen23 tag01 ret100 match1; raw16 ret16; pos2-valid ret2 4142; pos3-valid ret3 414243; compr-only ret100
- TAG1 pos1 253 tags 02-FE body 01 00000041 +FF: tested253 accepted0 rejected253; all ret0 dst cc cc cc untouched no partial write
- TAG1B alt body raw16 subset 02/03/10/7F/80/FE 6/6 ret0 body-independent tag-driven
- TAG2X pos2 exhaustive 253 prefix rawA + TT/raw1B +END: tested253 accepted0 ret0_with_A-prefix253; all ret0 d0=41 d1=cc (prefix decoded, invalid 0B, return 0 not 1)
- TAG2 pos3 sampled 02/7F/FE ret0 d0=41 d1=42 d2=cc d3=cc (2B prefix); TAG2C after-compr (enc A100 minus END + TT/raw1B +END) 02/7F/FE enclen23 tot29 ret0 d0=41 d1=41 d99=41 d100=cc (100B prefix); position-independent REJECT, dst exact valid prefix, 0 not partial-count
- FF mid-stream: rawA+END ret1 41; rawA+END+rawB+END ret1 41 cc trailing-valid ignored; rawA+END+garbage ret1; rawA+END+END ret1; rawAB+END+rawC+END ret2 41 42; END+rawA+END ret0 cc; compr100+rawB+END ret100; compr100+DEADBEEF ret100; cap1 variants ret1; FFTI trailing-invalid-after-FF 02/03/7F/80/FE 5/5 ret1 ignored; TRUNC 02/7F/FE ret0 cc ambiguous; first FF hard stop, trailing never read, ret=prefix len
- verdicts V1 pos1 253/253 ret0 S2.1.b CONFIRMED; V2 pos2 253/253 ret0; V3 pos3+after-compr ret0; V4 sequential abort prefix-remains ret0 callers MUST treat 0 as fail; V5 FF hard stop trailing ignored encoder MUST 1xFF trail0 decoder MUST NOT reject trailing; V6 FF-first ret0 untouched empty-success vs error indistinguishable
- unresolved U1 cap<prefix+badtag later (cap1 rawA+rawB+BAD) unprobed; U2 02-FE interior N/A; U3 single build only; U4 NULL scratch only explicit-scratch assumed identical

## 7. Shared numeric claims — verdicts (26 claims, 1 conflict)

C01 dec_scratch: LENBOUND 65536; REPEATDIST 65536; UCLOSER 65536; LEFTOVER 65536; TAGREJECT 65536; E00BUDGET — (absent, not measured). Verdict AGREE 5/5 present.

C02 enc_scratch: LENBOUND 1388428; REPEATDIST 1388428; UCLOSER 1388428; LEFTOVER 1388428; TAGREJECT 1388428; E00BUDGET —. Verdict AGREE 5/5.

C03 degenerates empty/A1/AB2: REPEATDIST 0→1 ff, 1→7 00 01...41 ff, 2→8; E00BUDGET E00+E01 same 1/7/8 (0B ff, 1B RAW+END 7B, 2B 8B); LEFTOVER 0→1 ff, 1→7 raw, 2→8 raw; TAGREJECT empty 0→1 0blk, A1 1→7 1blk, AB2 2→8; UCLOSER A1 cap1→1Y cap2→1Y (consistent len1) + ff ret0; LENBOUND — (starts N16+). Verdict AGREE 4/4 full + UCLOSER partial consistent.

C04 E05 pure-run threshold 21/22: LENBOUND N21 RAW27B vs N22 COMP23B 21/22; REPEATDIST A*21 RAW enc27 vs A*22 COMP enc23 n<=21 stored n>=22; UCLOSER 21 RAW/22 COMP; LEFTOVER 21B raw 22B comp 21/22; TAGREJECT A21 raw / A22 comp; E00BUDGET E00/E01 193/194 alpha64 (different levels/corpus, not E05 pure-run). Verdict AGREE 5/5 on E05 pure-run; E00BUDGET different scope, no conflict.

C05 A100 23B ds100: LENBOUND 23B 01 64000000 0c00 0c00 41 07 5a 4900 0100 0100 0100 0000 ff ds100 bso12 fso12 fl0x0049 t1 l1 lit1 d0 tok07 lit0 new0 rep0 len-esc90 cons1 1+99=100 ret100; LEFTOVER e23 ds100 bso12 fo12 fl0x0049 tc1 lc1 litc1 dc0 same bytes replay 1+99=100; TAGREJECT A100 100→23 1blk enc-A100 enclen23 tag01 ret100 match1; REPEATDIST/UCLOSER/E00BUDGET — (no A100 bytes). Verdict AGREE 3/3 (2 full-byte-identical + 1 len/ret consistent).

C06 A1000 27B ds1000: LENBOUND 27B 01 e803...1000 1000 ... fl0x0009 t1 l5 lit1 d0 len_pay ff de030000 u32 990 cons5 ret1000; LEFTOVER A1000/A10k/A100k→27B comp (implies ds1000 sum==n); others —. Verdict AGREE 2/2 (enc27 + ds1000 consistent; full footer single-source LENBOUND).

C07 A16M 27B S3.13: REPEATDIST 27B 01 00000001 1000 1000 41 07 ff f6ffff00 0900 0100 0500 0100 0000 ff fl0x0009 t1 l5 lit1 d0 br7 bs0 byte-identical S3.13; LEFTOVER same 27B 01 00000001 1000 1000 41 07 ff f6ffff00 ... byte-identical S3.13; others —. Verdict AGREE 2/2 byte-identical.

C08 walk rule: LENBOUND 14 streams PASS sum==N END final trail0 slack0 C1,C4-C12 true; REPEATDIST 500+ blocks pred==br walk OK total_dec==N trail0; UCLOSER 17/17 MATCH C+py agree; E00BUDGET 30/30 walk_ok sum==N trail0 C1-C7 + 30/30 roundtrip + 21/21 E00/E01 decode under E05; LEFTOVER 15 cases walk_ok sum==n END final 0 trail roundtrip; TAGREJECT 14 corpora walk_rc0 sum==input trail0 rt_match1. Rule 00→+5+u32 01→+u16(off7)+10 FF end else reject all. Verdict AGREE 6/6 (N differs, rule identical).

C09 REPEAT cursor 1B/0 + order: REPEATDIST RAW count, REPEAT 1B if count>0 else 0, HUFFMAN 0, order lit,tok,len,dist, pred==br 500+; LENBOUND A2rep REPEAT count2 bso12 total23 same bso (1B for 2), B6/B7 counts match bso (1B REPEAT / count RAW); LEFTOVER litc1→2 REPEAT leave1, lc1→2 REPEAT leave1, dc1→2 REPEAT leave1 (all 1B REPEAT); UCLOSER 35x tok REPEAT 35xEE dis REPEAT 35x18 (single values); E00BUDGET/TAGREJECT — (no REPEAT cursor forge). Verdict AGREE 4/4.

C10 REPEAT0 never / empty RAW: REPEATDIST 0/500+ REPEAT0 incl 300-trial hunt, empty always RAW per S3.2.b; UCLOSER — (no empty-mode hunt, but 35x counts>0); LENBOUND used RAW for empty per S5.5 (REPEAT+0 untested); LEFTOVER —; E00BUDGET —; TAGREJECT —. Shared REPEATDIST + LENBOUND expectation (LENBOUND assumes RAW for empty, REPEATDIST measures 0/500+). Verdict AGREE 2/2 (measured + assumed consistent; direct forge still open).

C11 C20 == (leftover reject, exact accept): LENBOUND cons1 exact1 acc ret100, +1 (count2) rej x3 modes/values, +2 (count3) rej; cons5 exact5 acc ret1000, +1 (count6) rej x2, +2 (count7) rej; cons0 exact0 acc ret30, +1 (count1) rej x2; == not <=; LEFTOVER lc1 exact acc cap1000→100, lc1→2 leave1 rej cap100→0 cap1000→0, lc+2 rej, lc2→3 (A50B50) leave1 rej cap1000→0, lc+1 cap50→50 pre skip-when-trunc; others —. Verdict AGREE 2/2 (leftover1+2 reject, exact accept; LEFTOVER adds trunc-skip extension, no conflict).

C12 C16 count0+escape / cursor-exhausted reject: LENBOUND A0 count0 needs1 ret0, B0 count0 needs5 ret0, B1-B4 has0..3 ret0, has0 reject has1 accept, has3 reject has4 accept; LEFTOVER lc1→0 cap1000→0 rej C16, C18/C19 analogues litc1→0 C15 dc1→0 C14; UCLOSER TERM U1 Tok1000 C8-C12 pass replay C16 (0 + silent full 2581); others —. Verdict AGREE 3/3 (exhaustion rejects; boundaries has0/1 + has3/4 single-source LENBOUND, consistent with LEFTOVER/UCLOSER direction).

C13 distance formula (8<<sb)+low+8*suffix-7 + sym sb=>>3 low=&7: REPEATDIST 20+ D d2 0x01 d3 0x02 d4 0x03 d8 0x07 d9 0x08 d16 0x0f d25 0x10 d57 0x18 d600 0x37 d1000 0x37 d2000 0x3f d5000 0x4f d9000 0x57 d1 0x00 all v=d+7 sb=floor(log2 v)-3 low=v&7 formula holds; LENBOUND C abc30 dist sym0x02 sb0 low2 d=8+2-7=3; LEFTOVER C19 base dist0x01→d2 suffix0 + AB10k d?; UCLOSER thresh sym07/0B/17/27/2B/2F/37 (layout consistent, formula not re-derived); E00BUDGET/TAGREJECT — (E00 dist0). Verdict AGREE 3/3 measured + UCLOSER consistent (sb0 d2/d3 identical).

C14 suffix total bits per lane [CONFLICT]: REPEATDIST sum(sb_i)+1 per lane (single sb+1 bits = t=v>>3 LE LSB-first pad0; 8 singles sb1,2,6,7,9,10 pay==v>>3; 6 doubles e.g. L9 lane0 0x40 000+000+1 7b, L10 lane1 0x49 001+001+1, c5n9 0x58 000+011+1, c4n9 0x10 00+00+1 5b; mixed 6+0+1=7b len1 vs 6+6+1=13b len2; 22 single +6 double +2 mixed); UCLOSER sb bits per occurrence (single s1 D12 02 2b? s2 D40 05 3b sb4 D200 19 5b sb6 D600 4B 7b bit sb=1 always = s + stale 1<<sb rollback S5.5.b; multi 35x sb3 brute-force width3 hits 8/8 offs 83,18,18,15,15,15,21,17 width4 hits 0/8; decoder reads s; S3.11.a CORRECT); LEFTOVER period16-10k bs5B 0 HUFFMAN (dist suffix 1b) = suffix sb=1 (agrees both on suffix, ambiguous on total). Verdict CONFLICT magnitude 1 bit/lane (sb vs sb+1; e.g. D600 6b vs 7b, D57 3b vs 4b). Candidate: same payload bit sb=1 read as intentional shared leading-1 (REPEATDIST, zero-pad above, predicts len1 vs len2 incl mixed 6+0 vs 6+6) vs stale rollback byte (UCLOSER, multi width3 8/8 vs width4 0/8); needs forged-lane decoder probe (flip bit sb, check accept/misalign) to separate; both agree suffix=low sb bits + formula holds.

C15 sb0 0 bits / bs0 / lane len0: REPEATDIST Q1a AB100 d2 / per3 d3 / per4 d4 / per8 d8 bs0 0 suffix bits empty bitstream; evict1 lane4=0 evict2 lane4=0 sb0 len0; UCLOSER — (no sb0 lane-len, but D? thresh sym? all sb>0); LENBOUND C abc30 dist d3 sb0 bs0 (bso14 fso14 bs0); LEFTOVER C19 base d2 sb0 no lanes; E00BUDGET/TAGREJECT —. Verdict AGREE 3/3 (sb0 → 0 bits, bs0 when only sb0, len0).

C16 bad-tag pos1 253/253 ret0 untouched: UCLOSER 253 tags 02-FE +FF pos0 cap0/1 →0/0 all 506; TAGREJECT TAG1 253 tags body 01 00000041+FF tested253 accepted0 rejected253 all ret0 dst cc cc cc untouched + TAG1B raw16 subset 6/6 ret0 body-independent; others —. Verdict AGREE 2/2 (253/253 ret0, 0 accepts, untouched).

C17 bad-tag pos2/pos3/after-compr ret0 prefix-remains (not partial-count): TAGREJECT TAG2X pos2 253/253 ret0 d0=41 d1=cc (1B prefix, invalid 0B, return 0 not 1) + pos3 sampled 02/7F/FE ret0 41 42 cc + after-compr 02/7F/FE ret0 100x41 d100=cc; UCLOSER prefix+bad+FF raw1+bad cap2/huge→0 mlen1, craft3 bad1 cap350/2000→0 mlen100, bad2 cap350/2000→0 mlen300, M8 bad1 cap500k/2M→0 mlen16573, raw payload all 256 values decode, All256+bad cap2000→0 mlen256; E00BUDGET/others —. Verdict AGREE 2/2 (huge-cap ret0 + exact prefix remains; UCLOSER adds cap==prefix→Y quirk, TAGREJECT U1 leaves cap<prefix unprobed, no conflict).

C18 FF first-stop trailing ignored: UCLOSER TERM U5 104 trials 4 bases x13 trails x exact+huge all ret==exact trails 1..1024 incl valid raw+FF + full stream + trunc headers ignored; TAGREJECT rawA+END+rawB+END ret1, +garbage ret1, +END ret1, rawAB+END+rawC+END ret2, compr100+rawB+END ret100, compr100+DEADBEEF ret100, FFTI trailing-invalid 02/03/7F/80/FE 5/5 ret1 ignored; LEFTOVER/E00BUDGET — (walk trail0 Apple emits 0 trail, consistent). Verdict AGREE 2/2 (first END stops, trailing never validated; UCLOSER broader 104 vs TAGREJECT ~15, same direction).

C19 empty-ff ret0 indistinguishable: UCLOSER TERM U4 ff cap0/1/2/10/1028 ret0 mlen0, empty-src cap0/1/2 0/0, ff+trail cap0/5 0/0, A1 cap0 0/0 cap1 1/1; TAGREJECT end-only ret0 cc, end-only-cap0 ret0, END+rawA+END ret0 cc, V6 empty-success vs error indistinguishable; REPEATDIST enc empty 1B ff dec_match1 (encoder side, consistent); E00BUDGET degenerates 0B→ff (consistent). Verdict AGREE 4/4 (ret0 all caps, 0-success vs 0-fail indistinguishable by ret/mlen/writes).

C20 E00 literals-only tok1 dist0: E00BUDGET every E00 block 200+ tok1 lenc5 lit=ds dist0 fl0x000a HUFFMAN / zeros 0x0009 REPEAT dist0 200+/200+; UCLOSER TIEBREAK U5 0xE00 all NOT tok1 dis0 encl79-82 literals-only (vs 0xE01/05/09 threshold7 tok4 dis1); LEFTOVER E00 A10k e27 ds10000 fl0x0009 tc1 lc5 litc10000 dc0 tok0xc0; REPEATDIST/LENBOUND/TAGREJECT — (E05 only). Verdict AGREE 3/3 (E00 tok1 dist0, no matches; E01+ differ, see C26).

C21 terminator len2 rep0: REPEATDIST sm/samedist last tok c0 lit3/new0/rep0/len0→match2 + evict/samedist c0 term rep0; LEFTOVER dedicated 0x00 lit0/new0/rep0/len0→len2 zero-data + E00 0xc0 lit-esc→9999+len2 + S5.3.a structural terminator; UCLOSER — (no terminator bytes, but rep0 105/155 consistent); E00BUDGET INFERRED +6=terminator tok1+lenc5 after budget (same shape, lit-esc5); LENBOUND/TAGREJECT —. Verdict AGREE 3/3 (len2 rep0 terminator; lit 0 vs 3 vs esc5 varies by remaining lits, same len2/rep0 core).

C22 rep0 dominant + new-vs-rep: REPEATDIST same sym diff suffix → repeated-new fc new len28 disc==N (sm2..sm8 disc2..8,20,40), same D → rep fc+c7x+c0 disc==1 (samedist N4/N8), new d1 after eviction 0x00, 0/50+ new for D in recent; UCLOSER 36 files/155 toks new50 rep0 105 rep1/2/3 0 no rep ties; LEFTOVER A50B50 replay rep0? (A+49+(B+49) rep? consistent); others —. Verdict AGREE 2/2 (rep0 common 105/155 + c7/c0, rep1-3 0/155 + 0 observed, new iff D not in recent).

C23 determinism: REPEATDIST L9/L10 seeds1..3 identical bs + samedist/cyc stable; E00BUDGET re-encode byte-identical E00-100K E01-500K; UCLOSER det 10 iters 5/5 cases + 35-dist det3/3 sha343a2d... + 93 inputs x3; LEFTOVER/TAGREJECT/LENBOUND — (no re-encode, but roundtrip match). Verdict AGREE 3/3 (byte-identical re-encodes where tested).

C24 single-build only R3.41 open: LENBOUND single-build macOS 27.0 26A428 R3.41 unsatisfied; UCLOSER TERM U3 host only 27.0 26A428 needs 2nd build; TAGREJECT U3 single host build; REPEATDIST/E00BUDGET/LEFTOVER host same 27.0 26A428 (implicit single, no 2nd build claimed). Verdict AGREE 6/6 (all host-only, 0 second-build validations).

C25 C7 following-byte + truncation rule (written iff written==cap else 0, C7-passing contribute): UCLOSER truncation rule raw byte-granular cmp block-atomic + C7-passing complete contribute + quirks cap1→1Y raw1+bad cap100→100Y craft3 bad1 cap300→300Y bad2 cap16573→16573Y M8 bad1 + C7 1 following byte (even bad) lets complete cmp contribute; LEFTOVER drop-END trunc22/21/20/12/11→0 both caps even 100==ds (missing-END/C7/S4.8 not C17) + ds101 cap100→100 pre skip-when-trunc + S4.8.a predicts 100 observed 0 single-block; TAGREJECT pos2 huge-cap ret0 d0=41 (written1≠cap→0 consistent) + U1 cap<prefix unprobed; E00BUDGET/others —. Verdict AGREE 3/3 (C7 requires following byte; drop-END 0 because C7-failing block contributes 0 → written0≠cap100 →0, explains LEFTOVER S4.8.a mismatch under UCLOSER refined rule; multi-block cap==first-ds still open).

C26 fresh min-match (min9 refuted, min7 + ≤6B bound): UCLOSER U5 D12 L5-10 0xE00 all NOT 0xE01/05/09 L5,6 NOT tok3 dis0 L7-10 TAKEN tok4 dis1 min7 at 1/5/9 none at 0 min9 at none S3.9.c contradiction stands + U1 distance-dependent 7 ≤200 8 at 300-600 10 at 800-1000 (D8/12/40/200 L7 16/16, D300/400/600 L8 6/6, D800/D1000 L10); E00BUDGET b5/b6 zero 7/8-mer ≤1 6-mer ~15 5-mers → ≤6B INFERRED (k-mer census, exact len/dist unknown per unresolved #2) + E01 2B-selectivity ~970 doubled/B ~1 taken filter unknown + no 9B min at E01; REPEATDIST cites min9 (S3.9.c encoder min-useful 9 avoids) as INFERRED explanation for large-REPEAT-tok impossibility, not measured; LENBOUND/LEFTOVER/TAGREJECT —. Verdict AGREE 2/2 measured (both refute min9; E00BUDGET ≤6B is INFERRED upper bound likely 2B rep0 fast-path S5.7.c, distinct from UCLOSER fresh-threshold min7; 1B gap 6 vs 7 explained by rep0 vs fresh mechanisms, needs token decode to close).

Single-source notes (no cross-check, not counted): E00 budget full B=[16384,32768,62448] spend-B=+6 (b0+7) ds-B=0 (b0+1) weight5 DECISIVE 140K+ (E00BUDGET only); 255-redundancy value255→5B N264 fe vs N265 ffff000000 (LENBOUND only); C17 ds+1 rej ds-1 clamp-acc + E00 2-over clamp vs C21 cross-token rej (LEFTOVER only); C18/C19 leftover1 rej + C12-upfront vs C19-skip distinction (LEFTOVER only); C21 naive vs dedicated 0x00 zero-data (LEFTOVER only); Huffman header/batch/BCJ/max-dist OF-05 (all unresolved everywhere).

## 8. Evidence + unresolved

CLAIMS=26, CONFLICTS=1 (C14 suffix total bits sb vs sb+1, 1 bit/lane), SKIPPED=none (6/6 present).
AGREE 25/26. CONFLICT C14: REPEATDIST sum(sb)+1 (22 single +6 double +2 mixed, e.g. D600 7b pay4B, L9 0x40, mixed 6+0 vs 6+6 len1 vs len2) vs UCLOSER sb (35x width3 8/8 width4 0/8, singles 02/05/19/4B = s + stale 1<<sb). Both agree suffix=low sb bits + formula + sb0 0b. Needs forged-lane decoder probe (flip bit sb, test accept/misalign + len1 vs len2 boundary).

Unresolved (consistency-relevant, from siblings):
- LENBOUND: lit-esc direct, HUFFMAN lengths, dual-escape needs2 / multi-token a30b30, REPEAT+0 framing, 2nd build, C14/C15/C17-C19 + dist/lit cursors.
- REPEATDIST: Huffman header/round-robin/suffix-pass start, batching 40/16 (i mod 8 confirmed i<10), large REPEAT tok/len/lit forge, sb0 REPEAT count>1 forge, recent persist/save-restore, max-dist OF-05 (max new d9000), lane/table/cursor reset.
- UCLOSER: 21-constraint matrix + 8B-vs-C7 + Kraft (TERM U1), lit0-splice control (TERM U2), 2nd build (TERM U3), rep-tie proof (U3), hash-length static (U4).
- E00BUDGET: E01 2B filter, b6 exact len/dist, dist-ramp cause, scratch spend≥62465 margin11 unreachable, E00==E01 boundary data-dependent, cap62448 vs scratch62464 16-apart.
- LEFTOVER: S4.8 multi-block cap==first-ds, HUFFMAN leftover +1, C19 suffix>0 (d16 1b) vs S3.4.b.
- TAGREJECT: cap<prefix+bad (cap1 rawA+rawB+BAD), interior tags N/A, 2nd build, explicit-scratch.
- B2d-open: C14 forged-lane probe; C26 token decode b5/b6 (fresh vs rep0 2B); C25 multi-block drop-END cap==first-ds; full E00 budget 2nd-corpus cross-check; HUFFMAN leftover/mode-agnostic proof.
