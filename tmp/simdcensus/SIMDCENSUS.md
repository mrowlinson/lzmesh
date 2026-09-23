# SIMDCENSUS.md — Msh SIMD/crypto instruction census (extends TBL.md shuffle census)

Target: tmp/stage0/libcompression-ios270-sim.dylib, 6377472 B, sha256 010fdddf…75ae3 [MEASURED: own
sha? NO — hash cited from TARGETS.md/TBL.md orientation, not recomputed; UNVERIFIED here].
Ref: tmp/stage0/libcompression-ios265-sim.dylib (Pal, structure/delta only, per R3.6).
Method: own `nm -an` + own `objdump -d` + own python census (census.py, this dir). No decompiler.
No dynamic. Addrs 27.0 = cache-slid 0x25d2xxxxxx; 26.5 = file 0xXXXXXX. Disassembly in
*.slice.*.txt (this dir only); below = mnemonic census + addrs + operand shapes (per 03 §8/R3.47).
Tags: MEASURED (own counts/addrs), SYMBOL (nm names/addrs), INFERRED+chain. APPLE-DOC: none
(no Apple published doc consulted for this census).

## 0. Parse sanity + positive controls

- 98934 insns parsed 27.0 = 98844 in __text + 90 in __stubs (0x168/4=90 exact) [MEASURED].
  TBL.md reports 98875: delta 31 (0.03%) vs my in-__text 98844 — U1, zero Msh impact (all 7 Msh
  nins == size/4 dense, every cross-check below matches TBL exactly).
- 92582 parsed 26.5, all in __text (stubs absent from -d? __stubs 0x15c exists; 0 outside —
  U1b minor, Pal slices dense so no impact) [MEASURED].
- Controls firing (matcher works): tbl 73 (== TBL.md 73 exact), clz-gpr 534, rbit-gpr 184,
  cnt-vec 38, udiv 51, sdiv 4, ushl 15, ushll 50, fp16-hreg 34 — all with non-Msh owners
  (msh27.control.txt) [MEASURED]. `_compression_decode_buffer` present x1 in nm (R3.5/R3.17) —
  NOT re-run here; TARGETS.md records it [SYMBOL-cited, UNVERIFIED this pass].

## 1. Per-function table (7 Msh t-symbols, 27.0)

| # | symbol [SYMBOL] | addr [SYMBOL] | size [SYMBOL] | nins [MEASURED] | dense | distinct | vector insns [MEASURED] |
|---|---|---|---|---|---|---|---|
| 1 | _msh_decode_scratch_size | 0x25d29ffa4 | 0x8 (8B) | 2 | 2==8/4 | 2 | 0 |
| 2 | _msh_decode_buffer | 0x25d29ffac | 0xe1c (3612B) | 903 | 903==3612/4 | 43 | 2 (movi.2d x2) + 20 vec-mem |
| 3 | _MshDecoderFetchStream | 0x25d2a0dc8 | 0xe0 (224B) | 56 | 56==224/4 | 17 | 0 |
| 4 | _msh_encode_scratch_size | 0x25d2a0ea8 | 0x34 (52B) | 13 | 13==52/4 | 7 | 0 |
| 5 | _msh_encode_buffer | 0x25d2a0edc | 0x1ee4 (7908B) | 1977 | 1977==7908/4 | 48 | 2 (movi.2d+movi.2s) + 13 vec-mem |
| 6 | _MshEncoderFlush | 0x25d2a2dc0 | 0x928 (2344B) | 586 | 586==2344/4 | 45 | 14 arith (dup3 mul1 add3 sub1 shl2 addv1 movi2 fmov1) + 22 vec-mem |
| 7 | _MshEncoderAppendStream | 0x25d2a36e8 | 0xb8 (184B) | 46 | 46==184/4 | 16 | 0 |

Next-symbols [SYMBOL]: #1→#2, #2→#3, #3→#4, #4→#5, #5→#6, #6→#7, #7→_HuffmanBufferEncodeIO @0x25d2a37a0.
Msh total: 3583 insns, 0 tbl/tbx (reconfirms TBL.md §1) [MEASURED].

## 2. Full mnemonic inventory per function [MEASURED] (count desc; `.` = arrangement)

- dec_scratch(2/2): movx1 retx1
- decode(903/43): addx110 ldrx75 cmpx70 movx66 lsrx56 sturx49 strx48 subx44 lslx39 ldrbx28 b.hix25
  stpx23 andx20 ldurx20 ldrhx19 bicx17 bfxilx17 bx16 cselx15 ldpx14 orrx13 b.lox12 subsx11 adrpx9
  b.hsx9 b.nex9 clzx8 ldurbx8 strbx8 b.lsx7 blx7 b.eqx6 tbnzx5 cbzx4 ubfxx4 cbnzx2 movi.2dx2
  ldurhx2 ccmpx2 b.ltx1 b.gtx1 mvnx1 retx1
- fetch(56/17): movx12 ldrx12 cmpx6 addx5 blx3 bx3 stpx2 b.eqx2 strx2 ldpx2 cbnzx1 b.hix1 b.hsx1
  ldrbx1 b.nex1 retx1 csetmx1
- enc_scratch(13/7): cmpx3 cselx3 movx2 orrx2 movkx1 addx1 retx1
- encode(1977/48): addx300 ldrx278 movx229 cmpx206 subx129 strx119 bx82 b.nex64 ldrbx48 eorx40
  b.eqx37 cselx33 clzx33 lsrx32 b.hsx30 b.hix29 cbzx24 movkx24 rbitx22 mulx21 b.lox20 strbx18
  sturx15 tstx15 lslx14 subsx13 andx12 ldpx12 stpx10 blx8 adrpx7 b.ltx7 orrx6 ldrhx6 b.gex5 ccmpx4
  b.lsx4 mvnx3 csnegx3 bicx3 retx2 b.lex2 cbnzx2 tbzx2 movi.2dx1 movi.2sx1 b.gtx1 tbnzx1
- flush(586/45): ldrx107 addx96 strx63 movx46 subx28 cmpx26 lslx26 stpx15 lsrx14 ldpx12 b.nex10
  clzx10 andx10 bicx10 bx9 blx9 orrx7 subsx6 strbx6 ld1.sx6 sturx5 cselx5 ldurx5 strhx5 ccmpx4
  b.lox4 st1.sx4 adrpx3 b.lsx3 b.eqx3 b.hix3 b.hsx3 dup.4sx3 add.4sx3 cbzx3 ldrbx2 movi.2dx2
  shl.4sx2 sturhx2 retx1 mul.4sx1 sub.4sx1 addv.4sx1 fmovx1 b.lex1
- append(46/16): movx11 ldpx5 addx4 ldrx4 stpx3 cbzx2 blx2 strx2 cmpx2 ccmpx2 b.eqx2 bx2 retx2
  tbnzx1 ldrbx1 strbx1

Cross-check vs TBL.md: decode 903/43, encode 1977/48, flush 586 + dup3/mul1/add3/sub1/shl2/addv1/
ld1.s6/st1.s4, fetch/append/scratch vector-0 — ALL MATCH [MEASURED, independent re-parse].
New here: clz 51, rbit shapes, fmov x1, movi in encode x2, full inv for fetch/append/scratch,
all operand shapes, all full-lib controls.

## 3. Feature verdicts

### 3.1 Crypto/CRC — ZERO in Msh, ZERO library-wide (both builds)

| family | Msh (3583) | lib 27.0 (98934) | lib 26.5 (92582) | verdict |
|---|---|---|---|---|
| crc32* (b/h/w/x + c-variants) | 0 | 0 | 0 | absent everywhere, both builds |
| aes* (e/d/mc/imc) | 0 | 0 | 0 | same |
| sha* (1/256/512) | 0 | 0 | 0 | same |
| sm3*/sm4* | 0 | 0 | 0 | same |
| eor3/bcax/xar/rax1 (SHA3 idioms) | 0 | 0 | 0 | same |
| pmull/pmull2 (clmul) | 0 | 0 | 0 | same |

[MEASURED: exact-base sweep, msh27.control.txt + pal26.control.txt families.]
INFERRED-strong: Msh-zero is toolchain/lib-wide absence, not Msh-specific avoidance — no crypto
extension insn exists anywhere in either libcompression build. (Consistent with 02 S-claims of no
checksum/CRC anywhere — orientation, not proof. No semantic claim from static alone per R3.39.)

### 3.2 SIMD arithmetic

- fmla/fmls: 0 Msh / 0 lib both builds [MEASURED]. No FP-vector MAC anywhere.
- sdot/udot: 0 Msh / 0 lib both builds [MEASURED]. No dotprod anywhere.
- fp16: 0 Msh / 34 lib-27.0 (h-reg: ldr-h x2 lz24, fnmsub-h x2 lzfse_decode_literals,
  saddlv-h x16 RavDecodeBlock, sminv-h x3 + uminv-h x1 lzbitmap_process_block, uaddlv-h x6
  adler32_vec, addv-h x1 lzbitmap_fast_decode, umaxv-h x3 split) [MEASURED]. Msh uses no .4h/.8h
  arrangement, no h-reg, anywhere. INFERRED-strong: Msh is integer-only (sole FP-touch: fmov w8,s0
  scalar lane-extract @0x25d2a3444, shape G32,VEC — moves bits, no FP arithmetic).
- bf16 (bfdot/bfmmla/bfcvt): 0 Msh / 0 lib both builds [MEASURED]. (Decode bfxil x17 is bitfield-
  insert, NOT bf16 — matcher initially conflated prefix `bf`; fixed to exact bases, rerun clean.)
- SVE/SVE2/scalable: 0 REAL in either build [MEASURED + INFERRED-strong]. 6 z/p-reg lines per build
  (27.0: fmopa @0x25d2b1fec lz4_encode_2gb + subr x5 lz4_decode_asm; 26.5: same 5+1 split in same
  functions) are linear-sweep MISDECODES of literal-pool words: raw 04030201 x5 (bytes 01 02 03 04,
  counting/shuffle-identity constant) + 80808081 x1 (mask constant) [MEASURED raw bytes both builds].
  Msh slices contain no z/p/za-reg line and no such island (all-7 dense, all mnemonics valid) [MEASURED].
- clz: Msh 51, ALL GPR (decode 8xG64 @0x25d2a03f8..0x25d2a0548 step 0x30 unrolled x8;
  encode 25xG64+8xG32, addrs §6; flush 10xG32 @0x25d2a3198..0x25d2a34f8) [MEASURED].
  Lib: 534 GPR / 0 vector-27.0; 512 GPR / 0 vector-26.5 [MEASURED]. No `cls`, no vector-clz anywhere.
  Msh encode is the lib's top clz owner (33) [MEASURED]. Purpose OPEN (U3; consistent-with bit-length
  idioms is NOT a claim).
- cnt: 0 Msh / 38 lib-27.0 ALL cnt-vec (lzbitmap x36 + zero_coder_init_luts + HuffmanBufferDecodeIO),
  same 38 in 26.5 [MEASURED]. Popcount exists in lib, Msh uses none.
- rbit: Msh 22, ALL GPR64 (encode @0x25d2a125c,0x1328,0x1674,0x16c0,0x1718,0x1894,0x1af0,0x1b34,
  0x1c30,0x1cd4,0x1d94,0x2088,0x23f8,0x2444,0x249c,0x2614,0x2870,0x28b4,0x29b4,0x2ad8,0x2b6c,0x2bb8 —
  22/22 addrs match TBL.md §1) [MEASURED]. Lib: 184 GPR / 0 vector both builds; Msh top owner (22)
  [MEASURED]. All reg-only, no table, no vector [MEASURED shapes].
- Reductions (context): addv 1 Msh (flush addv.4s s,v @0x25d2a3440 → fmov w8,s0) / 40 lib;
  saddlv/uaddlv/smaxv/sminv/umaxv/uminv 0 Msh (present in Rav/lzbitmap/adler/zlib) [MEASURED].

### 3.3 Saturating / narrowing / shift / division

- Shift-by-register (sshl/ushl/srshl/urshl/sqrshl/uqrshl/sqshl-reg/uqshl-reg): 0 Msh /
  15 lib (ushl: lzbitmap x13 + convert_row x2), 0 in 26.5-Msh-equivalent too [MEASURED].
- Shift-by-immediate vector: Msh shl.4s V,V,IMM(#3) x2 (flush @0x25d2a3068, @0x25d2a342c) [MEASURED];
  lib shl 27 total (lzbitmap/adler/Rav/HuffmanBufferEncodeIO share) [MEASURED]. sshr/sra/sri/sli:
  0 Msh; ushr 0 Msh/32 lib [MEASURED]. Scalar shifts ubiquitous (lsl/lsr in all big-3: decode 39+56,
  encode 14+32, flush 26+14) — GPR only [MEASURED].
- Narrowing (sqshrn/uqshrn/sqxtn/uqxtn/shrn/rshrn/…): 0 Msh / 5 lib (shrn x5, all
  _HuffmanBufferDecodeWithLengths @0x25d2a540c..0x25d2a5650); all qshrn/qxtn forms 0 lib-wide
  [MEASURED].
- Saturating arithmetic (sqadd/uqadd/sqsub/uqsub/sqneg/…): 0 Msh / 9 lib (uqadd x7 + uqsub x2)
  [MEASURED].
- Widening (sshll/ushll/sxtl/saddl/umull/umlal/…): 0 Msh / ~150 lib (ushll 50, ushll2 20, umull 45,
  uaddw/uaddw2 11+11, umlal2 6, rest small; owners adler/zlib/convert/Rav/lzfse/lzbitmap) [MEASURED].
- Division: udiv 0 Msh/51 lib (Brotli/cosmix/lzfse…), sdiv 0/4 (yzip), fdiv 0/8 (Brotli) [MEASURED].
  No slow-path divider in Msh. Adjacent: scalar mul x21 in encode ONLY (mixed w/x 3-reg forms;
  no madd/msub/smaddl; no vector mul outside flush mul.4s) [MEASURED].

### 3.4 Scalar bit-ops context (why "no crypto" still has bit tricks)

- bfxil x17 decode-only (bitfield insert, GPR) [MEASURED]; ubfx x4 + bfi/bfxil lib-wide 243
  (Msh owns 17 of lib's 127 bfxil — decode is top bfxil owner) [MEASURED]. Bit assembly in Msh is
  scalar (bfxil/ubfx/bic/orr/eor), never vector/crypto [INFERRED-medium from operand classes].

## 4. What each feature touches (pointer-shape only) [MEASURED + SYMBOL]

### 4.1 adrp census (own re-derivation): 19 = 15 const + 4 guard — matches TBL.md §3 exactly

decode 9: guard @0x25d29ffcc→0x2618d7af8[OTHER-unrebased-guard,U2] + V1 @0x25d2a0008→0x25d300318
[__TEXT.__const, anonymous head-gap] + SiteA T3/T1/T2 @0x25d2a0a0c→0x35c/@0x25d2a0a18→0x33c/
@0x25d2a0a38→0x34c + SiteB same triple @0x25d2a0b78/0x25d2a0b84/0x25d2a0ba4 + guard @0x25d2a0d6c.
encode 7: V2 @0x25d2a0fe0→0x25d300380 [T3-tail+0x24] + T4 x6 @0x25d2a18b0/0x25d2a1b50/0x25d2a2630/
0x25d2a28d0/0x25d2a2af4/0x25d2a2bd4→0x25d3003a4 [maxDistance+0x0]. flush 3: guard x2
(@0x25d2a2de8,@0x25d2a2f7c→0x2618d7af8) + V3 @0x25d2a303c→0x25d300370 [T3-tail+0x14, page+ldr-off].
fetch/append/scratch: 0. No `adr`, no pc-literal ldr/str in any Msh slice [MEASURED].
Const targets hit exactly {0x318,0x33c,0x34c,0x35c,0x370,0x380,0x3a4} [SYMBOL+MEASURED].

### 4.2 Vector-memory touches: 55 total (decode 20 + encode 13 + flush 22)

- Const-fed 3: V1 ldp-q pair @0x25d2a0010←0x318 (32B), V2 ldp-q pair @0x25d2a0fe8←0x380 (32B),
  V3 ldr-q @0x25d2a3040←0x370 (16B) — each immediately follows its adrp (no bl between; reaching-def
  sound) [MEASURED]. No other vector load touches const; zero vector refs to 0x33c/0x34c/0x35c-head
  (reconfirms TBL.md §2) [MEASURED].
- Spill/fill (SP or FP x29 base) 21: decode 8 (str/ldp/stp), encode 3 (stp), flush 10 (stp x7 + ldp
  restore) [MEASURED shapes MEM[SP+#]/MEM[G+#]-x29].
- Dynamic (arg/state-reg base, computed, never adrp-const at use) 31: decode ldr-q x7 + str-q x7
  copy pairs (bases x8/x26/x11/x10/x12/x0, incl [G+G] x2) + ldp/stp; encode ldr-q x6 (bases x9-shifted
  x3 + x1-bulk x3) + str-q x3 (base x0); flush ldr/str pairs (bases x19-state/x1/x0) + st1.s x4
  (bases x1/x2/x15/x16) + ld1.s x6 (bases x12/x13 lane fills) + ldp-restore x19 [MEASURED].
- Scalar const consumers (shape-only, values = TBL.md): T1/T2/T3 ldrb-GPR x6 sites (decode),
  T4 ldr-w-GPR x6 (encode) [MEASURED addrs in TBL.md §3; adrp addrs re-derived §4.1].

### 4.3 Per-feature touch summary

- rbit-22/clz-51: reg-only (GPR→GPR), touch nothing [MEASURED shapes].
- shl.4s-2/addv.4s/dup/mul/add/sub/fmov: reg-only (V↔V, w→V splat, V→G32 extract) [MEASURED shapes].
- movi-5 (decode #0 x2, encode #0 x1 + #0x40-lsl#8 x1, flush #0 x2): imm→V, touch nothing [MEASURED].
- ld1.s/st1.s: dynamic buffers only (never const) [MEASURED reaching-def].
- ldp-vec const pairs (V1/V2) feed stack spill slots, not arithmetic (adjacent stp-SP) [INFERRED-medium:
  adjacency only, single-producer/single-consumer shape; needs dynamic to prove (U3)].

## 5. 26.5 Pal → 27.0 Msh differential (structure level, R3.6)

| fn | 26.5 range [SYMBOL] | nins | 27.0 range | nins | Δ hunted feats |
|---|---|---|---|---|---|
| dec_scratch | 0x1ac48+0x8 | 2 | +0x8 | 2 | none (mov+ret both) |
| decode | 0x1ac50+0xe00 | 896 | +0xe1c | 903 (+7) | clz 8=8 (G64), movi.2d 2=2; adrp 11 vs 9: Pal refs T3-head FOUR× (@0x1b028/0x1b508/0x1b7a8/0x1b930→0x7b48c) vs Msh TWO× — 27.0 dropped 2 T3 consumers; rest same triple+head-gap(0x7b448=T1-0x24)+2 GOT guards (native GOT 0xd4040 — proves 27.0's OTHER 0x2618d7af8 = same guard slot unrebased, INFERRED-strong, U2) |
| fetch | +0xe0 | 56 | +0xe0 | 56 | identical inv 17/17 counts |
| enc_scratch | 0x1bb30+0x38 | 14 | 0x…+0x34 | 13 | trivial codegen (mov/orr swap) |
| encode | 0x1bb68+0x1edc | 1975 | +0x1ee4 | 1977 (+2) | clz 33=33 (G32 8 + G64 25 BOTH — identical split), rbit 22=22, movi 2=2, adrp 7=7 (V2+T4x6 same shape) |
| flush | 0x1da44+0x888 | 546 | +0x928 | 586 (+40) | REAL DELTA: Pal flush has NO 4s-arithmetic (no dup/mul/add/sub/shl/addv/ld1/st1/fmov; movi.2d x1 only; adrp 2 = guards only, NO @0x370 const). 27.0 gained vector u32 path + V3 const load. clz 10=10 G32 both. |
| append | +0xb8 | 46 | +0xb8 | 46 | identical inv 16/16 counts |
| lib | tbl 72 (no Rav site) | 92582 | tbl 73 (+RavDecodeBlock @0x25d2fe204) | 98934 | crypto/fmla/dot/bf16/pmull/sve-real 0 both; clz 512/534, rbit 169/184 (Msh/Pal share 51/22 identical); cnt-vec 38=38; udiv 50/51; misdecode-words 6=6 same lz4 fns (26.5 raw 80808081 re-verified @0xd6dc) |

## 6. Evidence lines (every count/addr)

E1 decode-clz8 [MEASURED]: 0x25d2a03f8,0x25d2a0428,0x25d2a0458,0x25d2a0488,0x25d2a04b8,0x25d2a04e8,0x25d2a0518,0x25d2a0548 — all `clz G64,G64`.
E2 encode-clz33 [MEASURED]: G64 x25 @0x25d2a1144,0x1260,0x132c,0x1678,0x16c4,0x171c,0x1898,0x1af4,0x1b38,0x1c34,0x1cd8,0x1d08,0x1d98,0x208c,0x23fc,0x2448,0x24a0,0x2618,0x2874,0x28b8,0x29b8,0x2adc,0x2b14,0x2b70,0x2bbc; G32 x8 @0x25d2a1028,0x1458,0x1930,0x1bc0,0x1db0,0x26b0,0x2944,0x2bf8.
E3 flush-clz10 [MEASURED]: 0x25d2a3198,0x31d0,0x3208,0x3240,0x3278,0x32b0,0x32e8,0x3320,0x3394,0x34f8 — all `clz G32,G32`.
E4 encode-rbit22 [MEASURED]: §3.2 list (22/22 == TBL.md) — all `rbit G64,G64`.
E5 flush-vec [MEASURED]: movi.2d#0 @0x25d2a2f10,@0x25d2a33f0; dup.4s-V,w @0x3034,0x3038,0x304c; ldr-q-V3 @0x3040; mul.4s @0x3044; shl.4s-#3 @0x3068,@0x342c; add.4s @0x309c,0x30b8,0x3428; st1.s @0x3084,0x3088,0x30b4,0x30c4; ld1.s @0x3404,0x340c,0x3410,0x3418,0x3420,0x3424; sub.4s @0x3430; addv.4s-s,v @0x3440; fmov-w,s @0x3444.
E6 movi-imm [MEASURED]: decode #0 x2 @0x25d29ffe8,@0x25d2a018c; encode #0 @0x25d2a0f20 + #0x40-lsl#8 (=0x4000/lane) @0x25d2a100c.
E7 adrp-19 [MEASURED+SYMBOL]: §4.1 (15 const {0x318,0x33c,0x34c,0x35c,0x370,0x380,0x3a4} + 4 guard→0x2618d7af8).
E8 zeros [MEASURED]: Msh crc32/aes/sha/sm3-4/eor3-bcax-xar/fmla/sdot-udot/bf16/pmull/sve/tbl/cnt/div/narrow/sat/widen/shift-reg/fp16 — all 0 (families table §3.1 + control file).
E9 lib-zeros [MEASURED]: crc32/aes/sha/sm3-4/eor3-bcax-xar/fmla/sdot-udot/bf16/pmull/clz-vec/rbit-vec/sve-real — 0 in BOTH builds (98934 + 92582 swept).
E10 misdecode-6+6 [MEASURED raw bytes]: 27.0 04030201 x5 + 80808081 x1; 26.5 80808081 re-verified @0xd6dc (same fns).
E11 Pal-parity [MEASURED]: Pal clz 51 (G32-18/G64-33 identical split), rbit 22, cnt 0, div 0, crypto 0.
E12 fetch/append/scratch [MEASURED]: 56/46/2/13 insns, scalar-only, adrp-0, hunted-0.

## 7. Unresolved

- U1: in-__text parse 98844 (mine) vs 98875 (TBL.md): 31-insn (0.03%) delta, unexplained. Theory:
  objdump-flag/parser delta ± data-island counting. Zero Msh impact (all slices dense + reconciled).
- U2: 27.0 guard target 0x2618d7af8 = OTHER (extraction GOT size-0, unrebased). INFERRED-strong it is
  the 26.5-0xd4040 ___stack_chk_guard slot (same shape/sites/counts). Proof needs cache-resolved bytes.
- U3: semantic purpose of clz-51/rbit-22/shl-#3/addv (bit-length/reverse idioms?) needs Stage-3 dynamic
  (R3.28/R3.39). No semantic claim made here.
- U4: 26.5→27.0 structure deltas (flush +vector path; decode T3 4×→2×; Rav +tbl site): bitstream impact
  unknown; 27.0 is truth per R3.6/R3.11.
- U5: TBL.md D1–D5 (dynamic histograms/watchpoints) carry over; not redone.
- U6: no true-positive SVE exists on Apple HW to validate the z/p matcher end-to-end; validated
  negatively (6/6 misdecodes caught + raw-byte excluded) and by sibling h-reg positives (34/34 sane).

## 8. Evidence files (this dir only)

census.py (own parser/matcher), nm-an.txt + nm-an-265.txt (own nm), full.objdump.txt +
full-265.objdump.txt (own objdump; 4.0MB + 3.7MB), otool-l.txt + otool-l-265.txt (own section maps),
msh27.slice.*.txt x7 + pal26.slice.*.txt x7 (per-function slices), msh27.perfunc.json (inv/feats/
adrp/vt machine-readable), msh27.summary.txt + pal26.summary.txt, msh27.control.txt + pal26.control.txt
(full-lib family + per-base controls). SIMDCENSUS.md (this file) = findings, structure-only.
