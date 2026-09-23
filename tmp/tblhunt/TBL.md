# TBL.md — NEON shuffle-idiom hunt (Msh rep_distance consumers)

Target: tmp/stage0/libcompression-ios270-sim.dylib, 6377472 B, sha256 010fdddf09ee96d7fe28434cfbb60dec412cc03db428e13968617f579ab75ae3 [MEASURED].
Method: objdump full __text (98875 insns parsed) sliced by nm addrs/sizes [SYMBOL]; adrp pairing + load census in own slices only. No decompiler. No dynamic. Part A = UNPROVEN (all INFERRED below need Stage-3 lldb logging at listed addrs).

## 1. TBL/TBX/permuting census — ZERO in all Msh

- decode (0x25d29ffac+0xe1c, 903 ins): tbl 0, tbx 0, dup/zip/uzp/trn/ext/rev/ins/smov/umov 0 [MEASURED: 43-mnemonic inventory]. Only SIMD: movi.2d x2 (zeroing).
- encode (0x25d2a0edc+0x1ee4, 1977 ins): tbl 0, tbx 0, all byte-shuffle 0 [MEASURED: 48-mnemonic inventory]. Only bit-permute: rbit x22 (GPR 64-bit reverse, reg-only, no table) @0x125c,0x1328,0x1674,0x16c0,0x1718,0x1894,0x1af0,0x1b34,0x1c30,0x1cd4,0x1d94,0x2088,0x23f8,0x2444,0x249c,0x2614,0x2870,0x28b4,0x29b4,0x2ad8,0x2b6c,0x2bb8 (addrs 0x25d2aXXXX).
- flush (0x25d2a2dc0+0x928, 586 ins): tbl 0, tbx 0, shuffle 0 [MEASURED]. Vector is 4s arithmetic only: dup.4s x3, mul.4s x1, add.4s x3, sub.4s x1, shl.4s x2, addv.4s x1, ld1.s x6, st1.s x4.
- fetch/append/scratch-stubs: vector 0, adrp 0 [MEASURED].
- Msh total (7 t-symbols): tbl/tbx 0 [MEASURED].
- Full __text control: tbl 73 (tbl.8b x18, tbl.16b x55), tbx 0 [MEASURED]. Owners all non-Msh: zero_coder x2, lzfse_decode_lmd x2, lzbitmap_* x60+, convert_row_* x8, lz4_decode_asm x3, RavDecodeBlock x1 (@0x25d2fe204), lzma1_chunk_decode x1. Nearest-nm attribution [SYMBOL+MEASURED]. VERDICT1-U5 shuffle hypothesis does NOT fire in Msh; fires only outside (incl 1 Rav site sharing T1's table value — orientation only, not attributed here).

## 2. Vector loads with addrs — 3 const, rest dynamic (no TBL feed)

Const vector loads (all via adrp, no adr, no pc-literal in Msh [MEASURED]):
- V1 decode @0x25d2a0010: ldp-q pair, 32B from 0x25d300318 (adrp @0x25d2a0008 + add #0x318) [SYMBOL+MEASURED]. Bytes 8x u32 1 [MEASURED].
- V2 encode @0x25d2a0fe8: ldp-q pair, 32B from 0x25d300380 (adrp @0x25d2a0fe0 + add #0x380) [SYMBOL+MEASURED]. Bytes 8x u32 1 [MEASURED].
- V3 flush @0x25d2a3040: ldr-q, 16B from 0x25d300370 (adrp @0x25d2a303c page-only + [base,#0x370]) [SYMBOL+MEASURED]. Bytes u32 [0,1,2,3] [MEASURED]. Consumer is mul.4s (u32 arithmetic), not shuffle [MEASURED].
- VERDICT2 "@0x370" location corrected: flush, not encode_buffer (encode_buffer has no @0x370 adrp; 7/7 encode adrp = @0x380 x1 + @0x3a4 x6) [MEASURED].

Dynamic vector loads (bases computed from args/stack/heap, not const; all copy/shift idioms) [MEASURED addrs, INFERRED-medium dynamic]:
- decode x7 ldr-q: @0x25d2a09a8 ([x8]+stur+4 shift), @0x25d2a09e4, @0x25d2a0a90, @0x25d2a0ad4, @0x25d2a0c08, @0x25d2a0c20, @0x25d2a0c7c (16B match/bulk copies).
- encode x6 ldr-q: @0x25d2a1398/@0x25d2a1754/@0x25d2a24d4 ([x9]+stur+4 shift-by-4), @0x25d2a1414/@0x25d2a18ec/@0x25d2a266c ([x1]+16 bulk copies).
- flush x5 + ld1.s x6: @0x25d2a2e0c/@0x25d2a2f38/@0x25d2a2f3c/@0x25d2a2fd8/@0x25d2a36b8 (x19-state/x1/x0 dynamic), ld1.s @0x25d2a3404-0x25d2a3424 (lane fills from dynamic).
- Zero vector loads reference 0x33c/0x34c/0x35c (T1/T2/T3-head) [MEASURED: no adrp target, no base alias].

## 3. Scalar consumers — T1/T2/T3 ldrb (decode), T4 indexed-u32 (encode)

- 19 Msh adrp total = 15 const + 4 stack-guard [MEASURED]. Const targets {0x318,0x33c,0x34c,0x35c,0x370,0x380,0x3a4} all confirm [SYMBOL+MEASURED]. Stack-guard x4 (decode prologue @0x25d29ffcc + epilogue @0x25d2a0d6c, flush prologue @0x25d2a2de8 + early-exit @0x25d2a2f7c), all (adrp;ldr#0xaf8;ldr) to 0x2618d7af8 [MEASURED]. Matches VERDICT2 15+4 (not 16+3). CONFIRM.
- T1/T2/T3 triple x2 in decode (inlined MshCopyFirst16 idiom, two copy paths) [INFERRED-medium: twin structure, same guards]:
  - Site A: T3 @0x25d2a0a14 (base adrp @0x25d2a0a0c + #0x35c), T1 @0x25d2a0a20 (adrp @0x25d2a0a18 + #0x33c), T2 @0x25d2a0a40 (adrp @0x25d2a0a38 + #0x34c). All ldrb 1B, index x23 unscaled [MEASURED].
  - Site B: T3 @0x25d2a0b80 (adrp @0x25d2a0b78), T1 @0x25d2a0b8c (adrp @0x25d2a0b84), T2 @0x25d2a0bac (adrp @0x25d2a0ba4). Same [MEASURED].
  - Index bounds (guard immediates at site): T1/T3 index 0..15 (guard #15 above triple, index unmodified before loads); T2 index 0..7 (guard #7 gates T2 load); bytewise path 0..3 (guard #3) [MEASURED immediates + INFERRED-strong unreachability: T2[8..15] statically unread, T1/T3 fully reachable].
  - Use: loaded bytes feed address subtrahends + index update (scalar remap), never vector regs [INFERRED-medium from operand classes; no instruction dump here].
- T4 x6 in encode, ldr w + uxtw#2 (4B u32), index clamped min(w,6) (guard #6 + csel) [MEASURED]: @0x25d2a18b8 (adrp @0x25d2a18b0), @0x25d2a1b58 (@0x25d2a1b50), @0x25d2a2638 (@0x25d2a2630), @0x25d2a28d8 (@0x25d2a28d0), @0x25d2a2afc (@0x25d2a2af4), @0x25d2a2bdc (@0x25d2a2bd4). All 7 entries 0..6 reachable incl sentinel [INFERRED-strong]. Values u32 [0,0,0,4096,65536,1048576,2147483648] [MEASURED, matches VERDICT1]. No 2^24 [MEASURED].

## 4. Read-width verdicts per table (static; all INFERRED until Stage-3 logging — stated)

- T1 rep_distance @0x33c: 16B, 16x u8 [INFERRED-strong]. Chain: 1B ldrb x2 sites + index 0..15 guard + values <32 + Rav-identical 2 hits (VERDICT1) + no vector/u16/u32 access anywhere in Msh.
- T2 rep_distance4 @0x34c: 16B naive; EFFECTIVE 8B (bytes 0..7), bytes 8..15 statically dead [INFERRED-strong]. Chain: T2 load gated to index <=7 at both sites; no other T2 refs in Msh; high-8 identity tail (8..15) consistent with dead/pad. Refines VERDICT1 16x-u8-medium-high (low-8 CONFIRM, high-8 dead).
- T3 rep_distance8 naive 72B @0x35c: head-16B + tail-56B-anonymous CONFIRM, sharpened [INFERRED-strong]. Chain: head read as 1B ldrb (same triple/guard as T1, index 0..15) in decode; tail read as u32 vectors (flush 4x u32 @0x370, encode 8x u32 @0x380) in other functions; access-width + function split at 0x36c exactly; no 72B/16B-vector/16x-u8 read of whole naive range exists (max contiguous: 32B @0x380) [MEASURED]. 72B-read REJECTED.
- T3-tail 56B @0x36c: 48B read as u32 + 8B dead [INFERRED-strong]. Read: 0x370-0x380 (16B, u32 [0,1,2,3], flush) + 0x380-0x3a0 (32B, 8x u32 1, encode). Dead: 0x36c-0x370 (4B zero, before 16B-aligned vector base) + 0x3a0-0x3a4 (4B one, 9th one past 32B pair max) — no adrp/offset covers them [MEASURED addrs + INFERRED-strong].
- T4 maxDistance @0x3a4: 28B, 7x u32 [INFERRED-strong]. Chain: 4B indexed loads x6 + clamp 0..6 + clean powers+sentinel + exact fill to 0x3c0 (VERDICT1) + lzma-7x-precedent (VERDICT1). Scalar hypothesis stays REJECTED.
- Head-gap ones @0x318: 36B = 32B read (8x u32 1, decode ldp) + 4B dead (@0x338-0x33c, 9th one) [INFERRED-strong]. Symmetric with tail 9th-one dead (@0x3a0-0x3a4).

## 5. 1-vector vs 2-vector TBL + lane-8 verdicts

- 2-vector TBL REJECTED (static) [INFERRED-strong]. Chain: zero tbl/tbx in Msh (73-0 census with positive control firing outside); zero vector refs to T1/T2/T3-head; no second 16B table referenced alongside any T3-head load; no index-bias arithmetic at consumer sites (index x23 unscaled/unbiased [base,x23]; T4 scaled #2 only for u32 width, clamped not biased) [MEASURED].
- 1-vector TBL REJECTED (static) [INFERRED-strong]. Same chain: T1/T2/T3-head consumers are scalar ldrb only.
- Lane-8 anomaly (T3[8]=16): CONSUMED as scalar, value 16 live [INFERRED-strong]. Chain: index 8 passes 0..15 guard; 1B load at both sites; byte used as distance subtrahend (high-8B copy source = base+8-16). No vector lane, no second vector, no +16 bias insn. WHY-16 (vs identity 8) stays OPEN semantic (byte-equivalent to 8 given preceding low-8B copy — noted, not proven).

## 6. Unresolved (need Stage 3, not static blockers)

- D1: dynamic index histograms at T1/T2/T3 ldrb (log x23 at 6 addrs §3) + T4 (log w9/w10 at 6 addrs §3). Settles reachability empirically.
- D2: T2[8..15] dead confirm (expect x23<=7 at both T2 sites always) + T3[8] live confirm (expect x23=8 hits with value 16).
- D3: dead-4B trio (@0x338, @0x36c, @0x3a0) read-watchpoints (expect zero hits).
- D4: why-16 semantic (S-level: equivalent-copy theory needs oracle differential, out of static scope).
- D5: Rav @0x25d2fe204 tbl.16b vs shared T1 value — Rav-side question, untouched here (orientation: Rav HAS the TBL Msh lacks).

## Evidence files (this dir only)

full.objdump.txt (98875 parsed), decode/encode/fetch/flush/append/decscratch/encscratch.slice.txt, nm-270.txt (654), otool-l.txt. TBL.md is orientation (functions/addrs/targets/widths/values) — no disassembly pasted, no control flow transcribed, per 03 §8/R3.47.
