# GHIDRADEC.md — decoder deep-dive, full Ghidra analysis
- status: LIVE. analyzeHeadless RC=0 both binaries, no hang/prompt.
- verdict: **GHIDRA-DEC NEW-FINDINGS (3)** + per-function notes. Zero byte-level divergences vs r2/otool; zero Ghidra-only code.
- binaries: 27.0 sha 010fdddf (6377472 B, nm 654); 26.5 sha 5b66dd28 (961088 B, nm 621). Both arm64 non-PAC.
- program totals: Ghidra 537 (27.0) / 510 (26.5) funcs.

## decoder inventory (Ghidra body bytes / insns, 27.0)
- _msh_decode_scratch_size 25d29ffa4 8/2
- _msh_decode_buffer 25d29ffac 3612/903 (121 BBs per r2)
- _MshDecoderFetchStream 25d2a0dc8 224/56
- _compression_decode_buffer 25d2e9024 1000/250 (entry path)
- _compression_decode_scratch_buffer_size 25d2e8940 332/83
- 26.5: 8/2, 3584/896 (+28B/+7i delta), 224/56, 940/235, 304/76
- tables: rep_distance 25d30033c, rep_distance4 25d30034c, rep_distance8 25d30035c, maxDistance 25d3003a4
- externals: _HuffmanBufferDecodeIO in-image 25d2a4d74; stubs memcpy 25d377e54, memset 25d377e6c, stkfail 25d377d70, malloc 25d377e3c, memset_s 25d377e90, free 25d377db8 (all otool-annotated)

## oracle agreement
- otool: 2/903/56/250/83 EXACT, 0 addr div, contiguous.
- r2: sizes 8/3612/224/1000/332 EXACT; ops 2/903/56/250/83 uniq same.
- Ghidra-vs-r2 1:1: 0 addr/byte divs; 29 mnemonic-alias only (b.cs=b.hs, b.cc=b.lo).
- rz-ghidra pdg vs headless decomp: constants/calls/structure identical all 5 funcs.

## NEW-FINDINGS
### NEW-1 generational scratch-layout inversion (26.5 vs 27.0)
- 26.5 tables-FIRST: H=A+0xa20 @0001ace0 ace4 (08bd2891/08e97b92), substreams after H, bound total<=0x10000 @0001ae28 (7f4140f1) with NO +reserve, token-end NOT aligned @0001ae1c.
- 27.0 tables-LAST: substreams @A, tables after end, bound (end-S)+0xa10<=0x10000 @25d2a0180/0184 (6b412891/7f4140f1), end aligned @25d2a0164-016c.
- reserve 0xa20=2592 vs 0xa10=2576: 16 B delta. accept sets differ only in ~16-48 B window at 64K ceiling.
- 27.0 `|0x1c` align idiom @25d2a003c (0a097eb2) numerically == align32 (1408/1408): obfuscation, no behavior.
- fetch function IDENTICAL across generations (25/25 const multiset).

### NEW-2 per-token guards are loose, tightness deferred to block end
- x22=token_end @25d2a0910 (7602028b). mid-loop C14/C15/C16 compare vs token_end, NOT own ends: C16 @0940 (02210054), C15 @09bc (221d0054), token/dist exhaustion @0ab0/0ab4 (a2150054/cmp/0ab8 b.cc loop-back).
- speculative dist preload every token @0934 (ldr w8,[x24]) into recent[4] slot; speculative length-byte loads + csel ladders (lit 095c-0970/u32 @0ac0; len 097c-0998/u32 @0ac8).
- tight exact: C17tok @0cd8, C20 @0cec, C18 @0d00, C19->0230 @0d14 (all b.ne->d60 / b.eq-ok). C21 via token-exactness. trunc-cap loose: b.hi @0d2c/0d44 + dist-csel-zero @0dbc (e883881a).
- C13 tight both paths: fast b.ls @0a00 (091b0054), slow b.ls @0b50 (89100054).

### NEW-3 copy-engine microstructure
- MTF via SIMD: ldr q0/stur q0 16 B recent shift @09a8/09ac (0001c03d/0041803c).
- fast/slow split @09dc b.cs->0ae8; fast len>=17 @0a98 b.cs->0bf8; small-dist (d<16 @0a04/b.hi, d<8 @0a30, d<4 @0a44) table-assisted overlap copy.
- 6 table loads resolved by r2, ambiguous in headless (DIVERGENCE-1, naming only): fast rep8 0a0c/0a10->25d30035c, rep 0a18/0a1c->25d30033c, rep4 0a38/0a3c->25d30034c; slow 0b78/0b7c, 0b84/0b88, 0ba4/0ba8 same targets.
- no jump tables: 0 br/blr in span; dispatch via cmp/ccmp/csel/cbz cascades. 5 tbnz#31 mapped: payload-sign @02f4 + 4 fetch-ret checks @0320/0340/0360/0380.

## site verdicts (task d)
- entry-gate CONFIRMED: fffdc orr (680001aa), fffe0 lsr#31 (08fd5fd3), ffe4 cbnz->d18 (a86900b5).
- check order CONFIRMED: C2-signed b.lt @008c (6b640054, BEFORE tag dispatch) -> C1 b.hi @009c -> tag b.ne @00c0 -> C7 b.hi @00d4 -> C4 b.cc @00e0 -> C5 b.hi @00e8 -> C6 b.ls @00f0 -> C8 cbz @00fc -> C9+C12 fused ccmp+b.cc @0104-010c -> C10 @0118 -> C11 @0124 -> scratch b.gt @0188.
- b.gt SIGNED CONFIRMED @0188 (8c5c0054); only 2 signed branches in decode (008c, 0188).
- S-B7 +696 CONFIRMED: csel max(4,index_size) @0264 (8c818f1a); full ceil 0248-0278 ((7ib+12)/8, byte-range 8..0xBF => ib 1..23, region>index b.ls @0278).
- S-11 +2884 CONFIRMED as clamp-seq head: sub @0af0 (c800194b) feeding csel min @0af8/+2892 (02318b1a), memcpy bl @0b10.
- S-SC +456 UNRESOLVED: decode+456=0174 str (no ceil); disp+456=91ec cmp#0xa18; fetch+456 OOR; scratchsize+456 OOR; span+456=016c align-and (weak candidate); zero udiv/sdiv in span; csel census (16 decode + 8 dispatch) in 03-sites-dec.md + listings.
- 0xC0 carrier REFUTED as mask: zero #0xc0 immediates in decode. lit_short = bare lsr#6 @095c (8b7d0653); escape-carrier (>>6==3) ladder @095c-0970.
- level ignored CONFIRMED: x5 clobbered @0020 (e50303aa) unread. dispatch level->w5 @9218, bl msh @9230 (5fdbfe97), w-mask @9234. selector mask 0x223 @9140 (bits 0,1,5,9). scratch-disp bl @8a08 (67ddfe97).
- fetch modes CONFIRMED: 2->0e68 HUFFMAN (nonempty b.ne @0e74, bl @0e98, csetm @0ea0), 1->0e30 REPEAT (memset @0e5c), 0 RAW (memcpy @0e18), 3-7 cbnz->fail @0e78.
- lldb live: x5=0xe05 at dispatch breakpoint; probe dec_scratch=65536 enc=27 dec=4096 match=1.

## per-function notes
- scratch_size: `return 0x10000` both gens, both decompilers. 2 insns.
- decode_buffer: 903i single function, all checks above; fast+slow copy engines; 16 B MTF; suffix pass 16/batch unrolled 8+8 with formula (8<<sb|low3)+8*suffix-7.
- fetch: 56i, mode dispatch + RAW/REPEAT/HUFFMAN; identical across gens; only Msh->Huffman bridge (bl 0x25d2a4d74).
- dispatcher: 250i; normalizes aliases then range+bitmask dispatch; LZMESH bits {0,1,5,9} of 0xE0x; malloc_scratch/memset_s/free epilogue; 32-bit result mask.
- scratch-dispatch: 83i; same 0x223 mask; delegates to msh_decode_scratch_size.

## unresolved
- S-SC +456 mapping (see above + candidates in 03-sites-dec.md).
- program-level func-count deltas outside Msh span (out of scope, noted).
- /tmp redirect slip: 5 r2 JSONs briefly landed /tmp, moved into dec/, /tmp clean.

## transcripts (all under tmp/ghidradec/dec/)
- 00-targets-dec.md, 01-*, 02-status-dec.md, 03-sites-dec.md, 10-import*.log, 11-inv*.txt, 12-list*.txt, 13-decomp*.txt, 20-llvm-oracle27.txt (void), 21-otool-*, 22-r2-*/22-pdf-*.json/22-rdiff-report.txt, 23-rzpdg-*, 30-decode-only.txt, 30-pal-only.txt, 31-disp-only.txt, 32-diff265-decode.txt, 32-decomp-diff.txt, 32-semdiff.txt, 40-probe-native.txt, 40-lldb.txt, probe_dec.c, probe_dec, scripts/Dec*.java, run_timeout.py, oracle.py, rdiff.py, diff265.py, projects27/, projects265/
