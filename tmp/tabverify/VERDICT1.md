# VERDICT1 — Stage-1 table firming (verify, don't redo)

Target: tables/libcompression-ios270-sim.dylib, sha256 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3 [MEASURED: shasum, matches TARGETS.md Gate7].
Method: own nm-an + sigs.table_sizes + own otool-l clamp. No disassembly. No 26.5 reads. Triple hex: python = xxd = otool -s.

## 1. Re-derive vs sibling — all numeric identical

- 654 nm lines [MEASURED]. Breakdown 450 t + 113 s + 54 T + 5 d + 32 U [MEASURED]. Control _compression_decode_buffer 1 [MEASURED]. size -m __text 396484 __const 486961 __cstring 311 [MEASURED]. All match sibling.
- 118 data syms (113 s + 5 d) [SYMBOL]. data-syms-verify.txt byte-identical to sibling data-syms.txt [MEASURED: diff empty]. CONFIRM.
- 118/118 naive rows byte-identical via sigs.table_sizes [MEASURED: diff empty]. CONFIRM.
- 118/118 clamped numeric identical. Same 5 clamps, same values, totals naive 191243460 clamped 497481 [MEASURED: diff numeric empty]. CONFIRM.
- Clamp rows [SYMBOL+MEASURED]: cosl.lut 188->65, kDefaultCommandCode 119308676->188, _configuration_table 71439448->160, _static_bl_desc 160->32, _zero_coder_lut_write 0->2048. CONFIRM.
- Attribution [MEASURED]: __TEXT.__const 486917/486961 +44 head OK; __TEXT.__cstring 188/311 +123 head OK; __DATA_CONST.__const 4616/4616; __DATA.__data 1152/1152; __DATA.__common 4608/4608. Total 497481/497648. Matches sibling. CONFIRM.
- Msh 11 = 4 s + 7 t, zero remainder [SYMBOL]. mesh trap 0 [MEASURED]. Pal broad 0, Palette 0 [MEASURED]. MshCopyFirst16 x3, MshFilterMatch x1 [SYMBOL]. CONFIRM.
- Head gap 44B @0x25d300310 [MEASURED]: 0102040810204080 + 9x u32 1. Matches sibling. CONFIRM.

### Mismatches adjudicated (3, all cosmetic or own-bug)

- M1: initial own clamp marked 4 zero_coder rows ??OUTSIDE??, total 495433 vs sibling 497481. Winner: sibling. Reason: own otool parser bug (LC_SEGMENT segname overwrote Section segname → __LINKEDIT.__common, __DATA.__got mislabels). Fixed parser → numeric identical. [MEASURED: post-fix diff numeric empty].
- M2: clamped fileoff for __DATA.__common: sibling None vs own 0. Winner: sibling (semantics). Reason: zerofill has no file content; otool reports offset 0, sibling None states that. No size impact (2048 clamp same). Cosmetic.
- M3: header/footer comment text + section order differ. Winner: neither. Cosmetic, zero numeric impact.
- M4 (note): sibling "raven 1 = _RavEncodeBlock" shorthand ambiguous. Strict lowercase 'raven' = 0 [MEASURED]; 'RavEncodeBlock' = 1x t @0x25d2b3700 [SYMBOL]. Both true under different needles; sibling imprecise shorthand, harmless, no table impact. 'Rav' total 26 (14 t + 12 s) [SYMBOL].

## 2. Per-table verdicts — TABLES_MSH=4, all __TEXT.__const

### T1. _ZL14MshCopyFirst16Phj.rep_distance — CONFIRM 16B 16x u8

- Addr 0x25d30033c, fileoff 398140 [SYMBOL+MEASURED]. Naive 16, clamped 16, exact (successor +16, section interior) [SYMBOL].
- Hex 16B [MEASURED, python=xxd=otool]: 001112121414121518121416181a1c1e
- u8 [0,17,18,18,20,20,18,21,24,18,20,22,24,26,28,30] [MEASURED].
- Width 16x u8, count 16 [INFERRED medium-high]. Chain: (a) 16B spacing caps at 16/8/4/2/1 for u8/16/32/64/128; (b) all <32, distinct 10, tail 18,20,22,24,26,28,30 step +2 crosses would-be u16/u32 boundaries; (c) u16 [4352,4626,5140,5394,4632,5652,6680,7708] + u32 [303M,353M,370M,505M] non-round; (d) siblings T2/T3 show byte-identity tails (8..15, 9..15) proving byte granularity; (e) CopyFirst16 name implies 16B vector; (f) byte-identical to Rav rep_distance, exactly 2 hits in __const [MEASURED]. Needs §7 read-width to close.
- Rejected: u16/u32 (non-round, kill tail progression), u64/blob (no substructure gain).

### T2. _ZL14MshCopyFirst16Phj.rep_distance4 — CONFIRM 16B 16x u8

- Addr 0x25d30034c, fileoff 398156 [SYMBOL+MEASURED]. Naive 16, clamped 16, exact [SYMBOL].
- Hex 16B [MEASURED, triple-agree]: 000506060805060708090a0b0c0d0e0f
- u8 [0,5,6,6,8,5,6,7,8,9,10,11,12,13,14,15] [MEASURED].
- Width 16x u8, count 16 [INFERRED medium-high, strongest of three]. Chain: (a) all 0..15 (max 15) = 4-bit shuffle range exactly; (b) bytes 8..15 = 8..15 identity 8/8 exact (+1) — byte passthrough, impossible as u16/u32 identity (0x0908,0x0b0a…); (c) low 8 shuffled / high 8 identity = low-lane shuffle-mask shape; (d) u16/u32 non-round (1280..3854 / 101M..252M); (e) unique in __const, 1 hit [MEASURED]. Needs §7.
- Verdict: sibling 16B + 16x u8 medium CONFIRM, strength raised medium→medium-high on identity-tail evidence.

### T3. _ZL14MshCopyFirst16Phj.rep_distance8 — CORRECT naive 72B; true 16B head + 56B anon [INFERRED medium]

- Addr 0x25d30035c, fileoff 398172 [SYMBOL+MEASURED]. Naive 72, clamped 72, upper bound (successor maxDistance +72, section interior, no clamp) [SYMBOL]. NOT 16B naive.
- Hex 72B [MEASURED, triple-agree]: 00090a090c0a0c0e10090a0b0c0d0e0f [16B head] + 0000000000000000 [8B zero] + 010000000200000003000000 + 9x 01000000 [48B = 12x u32: 1,2,3,1,1,1,1,1,1,1,1,1].
- Head 16B u8 [0,9,10,9,12,10,12,14,16,9,10,11,12,13,14,15] [MEASURED]. Width 16x u8 [INFERRED medium]. Chain: (a) bytes 9..15 = 9..15 identity 7/7 exact; byte8 = 16 anomaly (sole value >15; = second-vector byte0 under 2-vector TBL hypothesis, else off-by-8 vs identity 8); (b) low 8 shuffled, mirrors T2 low shape; (c) max 16, distinct 9, matches T1/T2 distinct band 9..12; (d) unique 1 hit [MEASURED]; (e) T2[8:]=identity / T3[9:]=identity same family, off-by-one at lane 8. Anomaly unexplained → medium, not high. Needs §7.
- Tail 56B = 8B zero + 12x u32 [1,2,3,1×9] [MEASURED]. Anonymous rodata, NOT part of rep_distance8 [INFERRED medium]. Chain: (a) u32-natural (0..3, high halves 0) vs head u8-natural — sharp type discontinuity at byte 16; (b) distinct 9→4, max 16→3 at boundary; u32 252M→0 step; (c) last 36B = nine u32 1s, byte-identical to head-gap last 36B [MEASURED]; 9x1 needle gets 74 overlapping hits in __const (1B-step count, 4B-periodic overlaps — common fragment, not unique table) [MEASURED]; (d) full 56B unique 1 hit + 12x-tail unique 1 hit [MEASURED] — distinctive but anonymous; (e) version-dependent gap [INFERRED medium]: Pal rep8 naive 52B (0x7b48c→0x7b4c0 TARGETS addrs + consecutiveness assumed from 27.0-observed + stated one-for-one mirror; 26.5 binary itself unreadable to this track) vs Msh 72B (+20B) — tail length moves between versions, consistent with unrelated rodata, not stable table; (f) head-gap precedent: 44B anonymous exists in same region [MEASURED]; compiler interleaves anonymous rodata between named statics. 8B zero not alignment padding (0x36c→0x374 stays mod8=4). Needs §7 read-width (16B vs 72B read) to close.
- Not rows of Rav repeat_perm: T1/T2/T3-head match 0/16 rows [MEASURED]. Msh copy strategy differs from Rav (Rav repeat_perm = clean period-d rows 0..15; Msh = shuffled/identity masks).
- Verdict vs sibling: sibling naive 72B + hex CONFIRM; sibling head-16B-weak + tail-OPEN refined → head-16B-medium + tail-anonymous-medium (this verdict). Sibling OPEN correct for Stage 1; firming adds discontinuity + 74x + version-gap chain.

### T4. _ZL14MshFilterMatchjj.maxDistance — CONFIRM 28B 7x u32, scalar REJECTED

- Addr 0x25d3003a4, fileoff 398244 [SYMBOL+MEASURED]. Naive 28, clamped 28, exact bound (successor _kBrotliInsBase +28, ends exactly 0x3c0) [SYMBOL].
- Hex 28B [MEASURED, triple-agree]: 00000000000000000000000000100000000001000000100000000080
- u32le x7 [0,0,0,4096,65536,1048576,2147483648] = [0,0,0,2^12,2^16,2^20,2^31] [MEASURED].
- Width 7x u32, count 7 [INFERRED medium]. Chain: (a) 28 = 7×4 exact; 28%8=4 kills u64 (3.5 elts); (b) u32 clean powers + sentinel vs u8 sparse (distinct 4) vs u16 scattered ([0×6,4096,0,0,1,0,16,0,32768]); (c) s32 last = -2147483648 INT_MIN sentinel; (d) 7x u32 recurs in-binary: lzma repeat_off also 28B/7x u32 (values differ [65536,132097,67438087,66051,1,0,2130692510] [MEASURED] — same shape, house-style precedent for 7-elt tables); (e) fills exactly to Brotli boundary, no padding. Semantic split (3 zeros + 3 limits + sentinel?) OPEN. Needs §7.
- Scalar hypothesis REJECTED [INFERRED strong]: no 2^24 (16777216) present [MEASURED]; 28B >> scalar 4/8B; three zeros + three powers + sentinel not a scalar. Name singular but body table/struct. Confirms sibling OPEN→rejected.
- No 2^24 anywhere in 28B [MEASURED] — naive window-scalar reading dead.

## 3. Msh rep_distance vs Rav copy — IDENTICAL [MEASURED]

- Rav _ZL18RavCopyMatchUnsafePhS_j.rep_distance @0x25d31f180, 16B, fileoff 524672 [SYMBOL].
- Hex: 001112121414121518121416181a1c1e [MEASURED, triple-agree]. Byte-equal to T1 (memcmp 0, MSH_R0==RAV True) [MEASURED]. CONFIRM sibling.
- Exactly 2 hits of this 16B pattern in __const: 0x25d30033c + 0x25d31f180, no others [MEASURED]. Shared design, structural not incidental (per 03 §5).
- Rav has NO rep_distance4/8 equivalents; Msh has NO repeat_perm equivalent (Rav repeat_perm 256B @0x25d31f080 = 16 period-d rows [MEASURED]; Msh tables match 0 rows). Sharing = base 16B only. Rav data syms 12 s-type [SYMBOL].
- Comparison strictly in-binary (Rav* syms same dylib). No outside sources. [MEASURED].

## 4. CR-005 settlement

- CR005=CORRECT 72B-naive. Naive "each rep_distance* 16B" falsified at SYMBOL level on 27.0: T3 naive 72B [SYMBOL]. Pal T3 naive 52B (26.5) [INFERRED medium, chain §2-T3(e)]. T1+T2 naive 16B CONFIRM.
- True-size note: T3 true = 16B head + 56B anonymous [INFERRED medium, chain §2-T3]. If CR-005 reads at true level, true-16B CONFIRMs at medium (head), pending §7 read-width to close.

## 5. Unresolved (needs §6/§7, not Stage-1 blockers)

- U1: T3 tail owner/semantics (which rodata? why 1,2,3 prefix?). Needs §7 + maybe §6 bucket scan at w=4 over gap.
- U2: T3 lane-8 anomaly (16 vs identity 8). 2-vector TBL vs distinct lane semantic. Needs §7 read-width + NEON sighting.
- U3: T4 semantic split + relation to ≥16MiB window (no 2^24; which entry bounds what? sentinel role?). Needs §7 dynamic + black-box differential.
- U4: all widths/counts INFERRED-medium (static only). R3.28-class: need §7 cursor/scratch confirmation before 02 clauses.
- U5: shuffle/TBL hypothesis (1-vector vs 2-vector, TBL vs pshufb-style) unconfirmed statically. Needs §7 inner-loop loads.

## Evidence files (this dir only)

- nm-270-verify.txt (654), data-syms-verify.txt (118), table-inventory-verify-naive.txt, table-inventory-verify-clamped.txt, msh-dumps-verify.txt, otool-l.txt, size-m.txt, otool-const.txt, verify_inv.py, dump_verify.py, struct_probe.py, pattern_search.py.
