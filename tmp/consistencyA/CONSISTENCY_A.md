# CONSISTENCY_A — half-A static/dynamic/docs cross-check (16 files)
Style: terse fragments. Numbers first. AGREE/CONFLICT per shared claim.
Files: VERDICT1[V1] VERDICT2[V2] VERDICT3[V3] LENGTHS[LN] DIFF[DF] VERDICT5B[5B]
 DOCFACTS[DC] TBL[TB] POISON2[P2] CODEDIFF[CD] HUFFCALL[HC] SIMDYN[SD]
 SCRATCHMAP[SM] TARGETS[TG] BUILDS[BD] CENSUS[CE]
LZMESH docs read (allowed windows only): KICKOFF full; 03 full; 02 L1-1001; 10 L133-298.

## C01 27.0-sim sha — AGREE
- V1 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3
- V2 010fdddf…75ae3 (prefix match) | DF same full | 5B 010fdddf…ae3 | TB same full
- TG same full | V3 same boot (slide addrs match, no re-sha) — AGREE, 0 diff.

## C02 27.0-sim size 6377472 — AGREE
- V2 6377472 | DF 6377472 | 5B 6377472 (LINKEDIT bloat noted) | TG 6377472
- TB 6377472 — AGREE.

## C03 26.5-sim sha/size — AGREE
- DF 5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e / 961088
- TG same / same | BD #3 same / same — AGREE.

## C04 nm 654 = 450t+113s+54T+5d+32U (27.0 sim) — AGREE
- V1 654 (450+113+54+5+32), control 1, size -m 396484/486961/311
- DF 654 same split | 5B SIM27 remeasured same | TG 654 same split | TB nm-270 654
- 450+113+54+5+32=654 exact — AGREE.

## C05 nm 621 = 431t+101s+54T+4d+31U (26.5 sim) — AGREE
- DF 621 same split (431+101+54+4+31=621) | TG same | BD #3 t431 s101 T54 d4
- AGREE.

## C06 a64e 729 = 500t+118s+54T+5d+52U, sha 2067ae85…0d62e, size 1033296 — AGREE (single-source, internal exact)
- 5B only claimant. 500+118+54+5+52=729 exact. PAC 423. No contradictor — AGREE.

## C07 sim27 sections __text 396484 __const 486961 __cstring 311 DC.const 4616 D.data 1152 common 4608 — AGREE
- V1 396484/486961/311 + attribution 486917/486961+44, 188/311+123, 4616/4616, 1152/1152, 4608/4608, total 497481/497648
- V2 396484/486961@398096 base 0x25d300310 /311/4616@888832/1152@897024/4608
- DF 396484/486961/311 | 5B same | TG same — AGREE.

## C08 26.5 sections 371132/485569/311 — AGREE
- DF 371132/485569/311 | TG same | BD #3 371132/485569/311 — AGREE.

## C09 Msh table addrs 0x25d30033c/34c/35c/3a4 — AGREE
- V1 33c/34c/35c/3a4 + fileoffs 398140/398156/398172/398244
- DF same | TG same | BD #1 same | TB same | HC const refs same (0x318/33c/34c/35c/370/380/3a4)
- 5B sim same names (a64e addrs differ expected: 0x655bc/5cc/5dc/610) — AGREE.

## C10 naive sizes 16/16/72/28, totals naive 191243460 clamped 497481 — AGREE
- V1 naive 191243460 clamped 497481, 118/118 rows identical, 5 clamps (cosl 188→65, kDefault 119308676→188, _configuration_table 71439448→160, _static_bl_desc 160→32, _zero_coder 0→2048)
- DF rep8 52(Pal)/72(Msh) max 72/28 upper — consistent | CD gaps same 52v72/72v28
- AGREE.

## C11 T1 hex 001112121414121518121416181a1c1e — AGREE
- V1 triple-agree python=xxd=otool, u8 [0,17,18,18,20,20,18,21,24,18,20,22,24,26,28,30]
- DF 00 11 12 12 14 14 12 15 18 12 14 16 18 1a 1c 1e same | 5B same — AGREE.

## C12 T2 hex 000506060805060708090a0b0c0d0e0f — AGREE
- V1 u8 [0,5,6,6,8,5,6,7,8,9,10,11,12,13,14,15] | DF same | 5B same — AGREE.

## C13 T3 head 00090a090c0a0c0e10090a0b0c0d0e0f + tail 56B — AGREE
- V1 head u8 [0,9,10,9,12,10,12,14,16,9,10,11,12,13,14,15] + 8B zero + 12x u32 [1,2,3,1x9]
- DF core same + tail56 00x8 +01/02/03 +01x9, u32 [0,0,1,2,3,1x9] (8B zero = 2x u32 0) same
- 5B core 16B same | TB head+tail split same — AGREE.

## C14 T4 u32 [0,0,0,4096,65536,1048576,2147483648] 28B — AGREE
- V1 hex 00000000000000000000000000100000000001000000100000000080, s32 last INT_MIN
- V2 same set, deltas [0,0,4096,61440,983040,2146435072], one delta pow2 note
- DF same incl 0x1000/0x10000/0x100000/0x80000000 | 5B same | TB same, clamp 0..6 — AGREE.
- No 2^24 anywhere: V1 + V2 (tops max 229372 legit) + TB — AGREE.

## C15 head gap 44B @0x25d300310 — AGREE
- V1 44B 0102040810204080 + 9x u32 1 | V2 44B 01 02 04 08 10 20 40 80 + u32 1x9 byte-exact
- DF 270 44B = 8 + 36 nine-1s; 265 8B powers only; +36 head delta — AGREE.

## C16 Rav rep_distance @0x25d31f180 identical T1, exactly 2 hits — AGREE
- V1 Rav @0x25d31f180 16B fileoff 524672 memcmp 0, 2 hits 0x25d30033c+0x25d31f180
- DF Rav @0x25d31f180 fo 0x80180 identical, 270x2 265x1 (no 2nd copy 26.5) — AGREE.
- Rav repeat_perm 256B @0x25d31f080 16 period-d rows (V1); Msh match 0 rows — single, no contradictor.

## C17 Pal addrs 0x7b46c/47c/48c/4c0 sizes 16/16/52/72 — AGREE
- DF 7b46c16/47c16/48c52upper/4c072upper | TG same + 0x10 spacing | CD gaps same | BD #3 same addrs — AGREE.

## C18 rename 11→11 zero remnants — AGREE
- DF RENAMED_1TO1 11→11 (7t+4s both), Pal/Msh 0 cross | TG Pal-11→Msh-11 mirror
- 5B Msh 11 both | BD Msh 11/11 Pal 11/11 | CE Msh 11 in-cache — AGREE.

## C19 code sizes sim decode 3612 Fetch 224 encode 7908 Flush 2344 Append 184 — AGREE (sim); host differs expected
- V2 3612/224/7908/2344/184 stubs 8+52 | TB decode +0xe1c/encode +0x1ee4/flush +0x928 same
- CD 0xE1C/3612, 0xE0/224, 0x1EE4/7908, 0x928/2344, 0xB8/184 same
- V3 host 0xE48/3656 (+44), 0x1F5C/8028 (+120), 0x9A4/2468 (+124): different binary (host arm64e 0x19175… vs sim 0x25d29…), PAC/threading — explained, not conflict.
- CD 265→270 deltas +28/+8/+160/0/0, t +19 Rav net — single, consistent w/ DF __text +25352.

## C19b SIMDYN absolute offsets +2412/+6024 vs V3 +42016 — CONFLICT (base difference)
- SD msh_decode __TEXT.__text +2412, Fetch +6024 (delta 3612 = decode size exact)
- V3 host msh __text+42016. Magnitude ~40K. Candidate: different base (__TEXT start sim-cache vs __text start host) + different builds; delta AGREE. Needs base-notation settle.

## C20 adrp 19 = 15 const + 4 stack-guard — AGREE
- V2 15+4 (corrected 16+3→15+4, 4 off-image GOT 0x2618d7af8) | TB 15+4 CONFIRM, targets {0x318,33c,34c,35c,370,380,3a4}
- CD decode 9 + encode 7 + flush 3 = 19 same — AGREE. U5 resolved.

## C21 TBL census Msh 0 / full __text tbl 73 — AGREE (single-source)
- TB decode 903ins tbl0, encode 1977ins tbl0 (rbit x22 GPR only), flush 586ins tbl0, Msh total 0
- Full __text tbl 73 (tbl.8b x18, tbl.16b x55) all non-Msh (incl RavDecodeBlock x1 @0x25d2fe204). V1-U5 shuffle hypothesis dead in Msh. No contradictor — AGREE.

## C22 T2 effective 8B vs V1 16x u8 — CONFLICT (interpretation refinement)
- V1 16x u8 medium-high, identity tail 8..15, strongest of three
- TB EFFECTIVE 8B (bytes 0..7 live, 8..15 dead, guard #7 both sites, no other T2 refs). Magnitude 8B.
- Candidate: TB adds consumer-guard evidence V1 lacked (static-only); bytes AGREE, count CONFLICT. Needs D2 dynamic (x23<=7 always) to close.

## C23a T3-tail 56B bytes/split — AGREE
- V1 56B = 8B zero + 12x u32 [1,2,3,1x9], anonymous-medium, 74x nine-1s, version-gap chain
- TB 48B read (0x370 16B flush u32 [0,1,2,3] + 0x380 32B encode 8x u32 1) + 8B dead (0x36c 4B + 0x3a0 4B)
- DF same bytes. Bytes AGREE; read-attribution refines V1 OPEN.

## C23b @0x370 owner encode (V2) vs flush (TB) — CONFLICT (1 site)
- V2 Extras: encode ldr-u32 x6 @0x3a4 + ldp @0x380 + ldr q @0x370 (implies encode)
- TB: @0x370 flush @0x25d2a3040 (mul.4s consumer), encode 7/7 = @0x380 x1 + @0x3a4 x6, no @0x370 in encode. Magnitude 1 site.
- Candidate: V2 adrp attribution slip; TB slice-correct. Winner TB pending D3 watchpoint.

## C24 dispatch 0xE05→msh — AGREE except ret +524/+528 CONFLICT (4B)
- V3 0xE05→msh_decode file 0x191751BE0=__text+42016, +520 bl ret +524, x5 0x05, mask 0x223 bits 0,1,5,9 (E00,E01,E05,E09)
- P2 x5 0xE05 public, frame1 +524, slide 0x4BBC000, file 0x19174D5A4 — AGREE w/ V3
- SD x5 0xE05 public → 0x5 msh, called from +528 (vs +524). Magnitude 4B = 1 insn.
- Candidate: host vs sim dispatch layout shift, or call-vs-return accounting. x5 mapping AGREE all.
- HC dispatcher→msh x1 @0x25d2e9230/@0x25d2e8e88, w5 level&0xff — AGREE shape.

## C25 copy loops V3 9sites/10PCs vs SD 5PCs — CONFLICT (disjoint sets, explained)
- V3 2448/3108/3144/3152/3336/2696/2884 + memmove+80/+92/+452, 12/12 w-vs-x counts match
- SD 2392/3288/3232/2796/2624 all inline msh→+528→main, no helper frames
- Magnitude: 0 overlap. Candidates: different inputs (A64k/alpha4/pat4k/rand64k vs A1k/rand16) + different builds (host +44B decode shift) + sampling (SD off1 miss, completeness open; V3 logs-only audit). Not value error; inventory method differs.

## C26 cursor FORWARD — AGREE
- V3 legs 1-4 FORWARD (wp1 msh+188/+216 before wp2 Huffman+1108 x7; n=520 inc=509 eq=10 dec=0 viol 0; 58 neg memops all frame; x8-scratch 0x340C=13324)
- SD WP1→WP3→WP2 low-before-high same-phase Huffman+876/+912 FORWARD, no decrement anywhere
- AGREE. ANS decrement absent both.

## C27 HEAD [0..11]/[0..27] untouched vs written — CONFLICT (12B + values)
- V3 [0..11] untouched, u32 head 6,7,23,28,15,18,31,11
- P2 HEAD [0..11] W12 written (U0 W12), u32 15,13,25,19,7,14,6,39 — values differ all 8
- LN [0..27] untouched all 4 (notes sibling [0..11]) — 16B wider than V3
- SD rand16 first 0 (touched), A1k (0,0xFF)(1,0xF6)(2,0x03)(3,0x00)(4,0x00) touched
- Magnitude 12B + 8/8 u32 differ. Candidates: corpus-diff layout (enc 19909 vs 19879 vs 19853) vs stop-timing (1st vs 2nd +2448 hit; V3 notes post after 2nd stop). Needs store-trace or sibling-corpus rerun. OPEN.

## C28 gap 1040B length AGREE, coords shift +20 CONFLICT (explained)
- V3 [17452..18491] 1040 | P2 [17472..18511] 1040 (+20, len identical) | SD [17472..18511] 1040 same as P2
- LN (alpha4,alpha16) 1040B (last @17531/@17499); (alpha2,text) 1552B (different corpora, not conflict)
- Length AGREE 4/4; coords CONFLICT +20 corpus-shift (block end 17451 vs 17471). Mechanism holds.

## C29 tail 512B lengths+ramps AGREE (coords shift)
- V3 [18492..19003] 512 = lengths256 + ramps + 0..23 perm @18812 + 80..87 + 88..255 ramp
- P2 [18512..19023] 512 all W (+20) | SD [18512..19023] 512 same | LN tail grammar x4 ending exactly at extent end (48..255 or 88..255)
- Length AGREE; coords +20. P2 OPEN-4 perm @18812 not relocated at +20 (@18832 86,7,8..) — search not run, unresolved not conflict.

## C30 static Kraft !=1 + maxes — AGREE
- V2 Kraft 28565/2^30, 4223/32768, 675/65536 all !=1; rep8-full72 352931/65536 !=1; maxes 30/15/16; 2347 runs 6 degenerate; LUT 0/243480 u16
- V1 T1 max 30 / T2 max 15 / T3-head max 16 — maxes AGREE exactly. No other Kraft recompute — AGREE.

## C31 dynamic Kraft =1 FIRES — AGREE (conclusion); counts vary per corpus (expected)
- V3 @18492 86-nonzero max9 hist {0:170,5:6,6:37,7:21,8:14,9:8} Kraft 1 unique 256+248
- LN alpha4 @18572 86 max9 hist {0:170,5:4,6:41,7:22,8:13,9:6} Kraft 1 unique (same summary, diff offset/content; enc 19853 vs 19909)
- LN alpha2 56 max8 @18540 / alpha16 73 max9 @18540 / text 30 max5 @2700, all Kraft 1 unique
- SD @18512 76 max9 Kraft 1 + perm 0..255 sorted (len5:22/6:11/7:6/8:11/9:26 =76 exact)
- SM 8/8 Kraft 1: 54/8, 14/5, 38/7, 25/5, 74/9, 89/9, 81/8, 67/9 + 2 overlay
- Verdict AGREE: Kraft=1 fires everywhere dynamic; nonzero/max/offset/content vary (last-built substream, content-dependent). NOT literals (span<88 vs input 0x40+/0x20+).

## C32 buckets — AGREE (w/ noted algo-diffs)
- V2 __const: w4 14 vs sigs 13 (nondecr+reseed sub-runs @616012/616128/616216), w2 4=4, w1 78 vs 86 (mod-wrap 255→0 x11); 9 named Brotli/LZFSE/zlib tables bit-identical; no Msh bucket; tops max 229372 legit (no 2^24)
- V3 scratch-post STRICT: w4:0 w2:0 w1:4 (0x4944/0x4954/0x4981/0x4994, 88..255 ramp 168B) vs sibling w1:3 (predicate lacks nondecr) — different domain (scratch vs __const), verdict same (unit-step, not LZ base). AGREE.

## C33 Huffman call sites — AGREE
- HC D1 0x25d2a0e98 →DecodeIO, E1 0x25d2a3718 →EncodeIO; Fetch x4 @031c/033c/035c/037c; Flush x2 @2cbc/2ce4; Append x4 @30e8/3100/311c/3134; blr 0 in Msh (enumeration complete)
- V2 call graph 29bl (memcpy11 Fetch4 Append4 Flush2 bzero2…), DecodeIO via Fetch @0x25d2a0e98 EncodeIO via Append @0x25d2a3718 — addrs exact match HC
- CD decode Fetch x4 / encode Flush x2 / flush Append x4 same counts; Fetch/Append SAME-rename — AGREE.

## C34 scratch sizes 65536/1388428 + ws 2576 — AGREE
- V3/LN/P2/SD/SM all dec 65536 enc 1388428, match 1 | HC w0: 0→0x4EF8C/323468, 1→1372044, 2..8→1388428, ≥9→8728460 (w0=5 documented)
- CD decode_scratch mov 0x10000 both; encode 4 consts same (0x800000/0x100000/0x4000/0x4ef8c)
- HC ws 0xa10=2576 bound 0x10000; CD D1 +0xa10 (270) vs +0xa2f (265) Δ48B (2576 vs 2624 aligned) — AGREE.

## C35 HUFFMAN_SCRATCH 2576 = LUT 2064 + fixed 512 — AGREE
- SM [S,S+2576) 8/8 exact, [S,S+2064) LUT + [S+2064,S+2576) lengths256+symbols256; footprints 128/256/512/1024 (maxlen 6/7/8/9); capacity 2064=2048+16 (maxlen-10 LUT +16 slack); maxlen 10 unproduced
- HC ws [x0,+0x810) table area, +0x810/+0x910 256B regions, total 0xa10. 0x810=2064 exact match SM LUT. AGREE.
- 02 S4.2.e (allowed L726-730) same order/rounding/2576/formula — SM PROVEN matches 02.

## C36 carve deltas — AGREE (single-source each, mutually consistent)
- CD D1 decode bias +0xa2f→align 0xa40/2624 vs +0xa10/2576 Δ48B | D2 encode 4 partitions +0x20 each (P1/P3/P5/P6), P2/P4 same
- HC carve base (scratch+0x1f)|0x1c, bound (end-scratch)+0xa10 ≤0x10000 — 0xa10 ties CD. AGREE.

## C37 doc quotes Q1-Q13 — AGREE
- DC 13/13 byte-verbatim, 59 fetches (17+7+10+10+15), 16/16 byte counts match sibling-figures (18250/18585/18577/18687/136272/39576/6744/3280/5013/2851/3127/2403/1481/15658)
- KICKOFF L69-74 vs Q8: LZ77+Huffman+lazy / blocks+EOS / raw+compressed+single-byte / footer+reserved / 64KB / buffer-only — verbatim AGREE
- 02 S2.5.a (allowed L217-218) footer quote matches Q8 | SM/SD APPLE-DOC 64KB + length-limited Huffman consistent — AGREE.
- D2 HOUSESTYLE 404/9B contradicted by 302/257B x8 obs (NOTES+verify agree) — single, no contradictor.

## C38 holds-on-both H1-H10/D1-D5 (5B) — AGREE (cross-checked)
- H1 7 entries x1: DF/TG/BD/CE 11/11 — AGREE | H2 4 tables: same — AGREE
- H3 rep bytes identical: V1/DF — AGREE | H4 max 28B: V1/DF/TB (R3.21 upper-bound caveat shared) — AGREE
- H5 T54 identical: DF diff empty / TG 54 / CE 54 externals — AGREE | H6 d5 same: DF/TG — AGREE
- H7 Pal/mesh/lzmesh 0 + control 1: DF/TG/BD/CE — AGREE | H8 RavEncodeBlock x1: V1 1x t @0x25d2b3700 / 5B 1x @0x2aeb0 (count AGREE, addr arch-diff)
- H9 1152+4608: V1/V2/DF — AGREE | H10 LD 27037.1 src 212.0.1 minos 27.0: TG vtool same, BD 212.0.1 both (platform IOS vs IOSSIMULATOR expected) — AGREE
- D1 sizes differ (+16712/+96/+437): not contradicted (DF compares 26.5v27sim, different axis) | D2/D3/D4/D5 platform diffs (56+2 syms, pthread vs typed-alloc, AUTH 4704 present/absent, PAC 423/0) — no contradictor. AGREE.
- Note: 5B a64e rep8 naive implied 52B (0x655dc→0x65610 =0x34) matches Pal 52 not sim 72; true-16B core identical — naive-varies/true-stable pattern (DF layout-artifact), not conflict.

## C39 census counts — 2 minor CONFLICTs + doc CONFLICT
- C39a host in-cache 733 (CE DYSYMTAB 627+54+52, Msh 11 addrs exact) vs BD #1b 735 lines — CONFLICT +2. Candidate: ipsw --symbols raw vs cleaned/header lines. Msh addrs 11/11 exact match both (0x191751bd8…0x1917acc24) — AGREE.
- C39b sim in-cache 656 (BD #1) vs extraction 654 (TG) — CONFLICT +2, same +2 pattern as C39a. Candidate: in-cache vs extraction accounting (header lines or vec_table/cold). AGREE on Msh 11 addrs.
- CE 82 entries = 1+79+.map+.atlas, 72 plain+7 suffixed; pattern-nit 81 vs 79 — AGREE w/ TG F3 (82, 79, 7, same nit).
- CE 4088 images/79 subcaches/entry 188 v212.0.1 — AGREE w/ BD #1b same.
- CE control @0x19174d5a4 — AGREE w/ V3/P2 file 0x19174D5A4 exact.
- C39c 03 §4.2 __TEXT size 886880 vs CE measured 0xdd860=907360 — CONFLICT +20480 (0x5000). Addrs match (0x191747000→0x191824860); size figure wrong. Candidate: 03 arithmetic error. Flagged.
- C39d __text host 414668 (CE) vs a64e-ramdisk 413196 (5B) +1472; __const 487057 both AGREE; __cstring 748 both AGREE; AUTH 4704 both AGREE (BD device 26.5.1 4696 -8, OS-diff expected). Builds differ (macOS-host vs iOS-ramdisk) — explained.

## C40 insn counts 98551/98875/99121 — CONFLICT (tool delta)
- V2 otool -tv 98551 | TB objdump 98875 parsed (+324) | HC otool -tvV 99121 (+570 vs V2).
- Magnitude 0.3-0.6%. Candidate: tool/flags (otool vs objdump, -tv vs -tvV), header/cold lines, parse-vs-insn. Same binary. Needs single-tool recount to close.

## C41 baselines enc sizes — AGREE except pat4k CONFLICT
- A64k enc 27: V3 27 / P2 27 — AGREE | rand64k 65542: V3/P2 — AGREE
- pre md5 ee85d8ca0adf99e8be5ce2ce681908de (64K x A5): V3/LN/P2/SD — AGREE
- first-output stop msh+2448: V3/LN (4/4)/P2 (3/3) — AGREE (host). SD S1 msh+2392 — CONFLICT -56B (see C42).
- alpha4 enc 19909 (V3) vs 19879 (P2, -30) vs 19853 (LN, -56): independent corpora, explicitly noted different bytes — class AGREE ~19.8K, not conflict.
- C41b pat4k 36 (V3) vs 32 (P2 ABCDx4K) — CONFLICT -4B. Candidate: different pat4k pattern definitions. Same class.
- C42 first-byte site +2448 (V3/LN/P2 host) vs +2392 (SD sim) — CONFLICT -56B. Candidate: host vs sim layout (+44B decode-size shift accounts most) + input diff. Needs same-input same-build rerun.
- C43 echo values 0x41/0x07 AGREE, offsets CONFLICT: V3 [44]=0x41 [76]=0x07 vs SD A1k (32,0x41)(64,0x07). Values AGREE; offsets differ (A64k vs A1k inputs / host vs sim).

## C44 misc singletons cross-tied — AGREE
- 9x1 74 hits: V1 74 overlapping / DF 74 each — AGREE | movk 0x3779B100: V2 (x3 sites) / CD hoisting same value — AGREE
- cosmix/cosl 21 syms: V2 21 / BD #3 21 — AGREE | Msh footprint 176B @0x310-0x3BF: V2 176 sha 12859508ac85bc86 / V1 addrs imply 0x3c0-0x310=176 — AGREE
- stubs: CD 265 29 @0x5affc / 270 30 @0x25d377d70 +memcmp; HC addrs d70/d7c/e48/e54/e60/e6c match CD — AGREE; U +memcmp only: DF/TG/CD — AGREE
- _rav_cost_lut 1024B __DATA +1024: DF/5B/TG — AGREE | vec_table present all: TG (265 1, 270 3 w/ cold) / 5B a64e (499+vec) — AGREE
- Flush/Fetch spans: HC Fetch [0x25d2a0dc8,0x25d2a0ea8) / Flush [0x25d2a2dc0,0x25d2a36e8) vs CD addrs+sizes end exactly — AGREE
- footer order: HC F-sites +6/+2/+4/+8 (lit/tok/len/dist) vs 02 S2.5 +0/+2/+4/+6/+8 (flags/tok/len/lit/dist) — decode order lit→tok→len→dist AGREE
- threshold 73 / maxlens 10/5: HC 8n≤n+73 max 10/5 vs 02 S5.5.a 8n≤n+73 / S3.7.a 10 / S3.8 3-bit meta — AGREE
- HUFFCALL modepack ret→mode 0/1/2 ≈ RAW/REPEAT/HUFFMAN INFERRED-medium; SM S5.4.d mirror noted untested — consistent OPENs.

## Summary counts
- CLAIMS=44 (C01-C44 incl C19b/C23b/C39a-d/C41b/C42/C43 splits counted above)
- CONFLICTS=14: C19b, C22, C23b, C24-ret, C25, C27, C28-coords, C39a, C39b, C39c, C40, C41b, C42, C43-offsets
- All other claims AGREE (values identical or differences explained by build/corpus/domain with magnitude + candidate).

## Unresolved (cannot settle by consistency alone; needs dynamic/second-measure)
- U-T3-lane8 why-16 (V1-U2, TB D4: value 16 live scalar, semantic OPEN)
- U-T4 split/sentinel vs ≥16MiB window (V1-U3; no 2^24 anywhere firm)
- U-widths INFERRED-medium→strong need §7 logging (V1-U4; TB D1/D2/D3 addrs listed)
- U-lengths substream identity (V3-O1, LN-U1, SM covers single-block only)
- U-gap/ramp pairing mechanism (LN-U2; (alpha2,text)1552 vs (alpha4,alpha16)1040)
- U-HEAD cause +20 shift proof (P2-O1/O2/O3; C27/C28/C42 same root; needs store-trace or same-corpus rerun)
- U-tail perm relocation (P2-O4; search not run)
- U-lit0 0B-vs-32B, maxlen-10, 16B slack, symbols order, S5.4.d encoder mirror (SM OPEN-1..5)
- U-IPSW sha 46cbd33a…/12314674355B unreverified WEB:none (5B-O3)
- U-S9-CR clause mapping beyond L1004 (5B-O4; wall limit)
- U-C-site loop-carried values, A1-x3 dominance detail, EncodeIO RAW/HUFFMAN ret exact, ws+0x810/0x910 roles (HC U2/U3/U5/U6; dynamic)
- U-PAC re-run before Stage 6, arm64e second-build scope, dict extra166, FSE#0+56 etc true-vs-pad (DF OPENs)
- U-A1k off1 miss + beyond-probed completeness (SD); EVIDENCE §7.7 sim-offset map unaudited (V3-O4)


