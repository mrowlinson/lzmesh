# rep3src CHECKPOINT 3 — decoder static + Flush (msh270)
Style: terse fragments.

## Decoder 4-slot support (task c, static part) — PROVEN
- _msh_decode_buffer 0x25d29ffac +0xe1c. frame sub sp,#0x1a0.
- recent base: 0x25d2a0394 add x17,sp,#0x90 (8 u32: aux[0..3]@0x90-0x9f, recent[0..3]@0xa0-0xac)
- init: 0x25d2a0010 ldp q0,q1,[0x25d300318]; 0x25d2a0014 stp [sp,#0x90] (32B = 8x u32 1) — const UNATTRIBUTED (no data sym; nearest below cold.1/cold.2 @0x25d300268)
- token: 0x25d2a0930 ldrb w12,[x19],#1
- new_dist flag: 0x25d2a0944 and x9,x12,#0x20
- rep_index: 0x25d2a0948 ubfx w8,w12,#3,#2 (FULL 0-3, no clamp)
- sel: 0x25d2a0950 csel w8,w8,w3,eq (rep→index, new→w3; w3=4 set 0x25d2a0398 mov w3,#4 — liveness to use assumed, decoder works)
- NO compare on sel between 0x25d2a0948 and use (only cmps: w9 flag, 2x #0xff escapes)
- use: 0x25d2a09a0 add x8,x17,w8,uxtw#2; 0x25d2a09a4 ldr w23,[x8,#0x10] (=x17[sel+4]; sel3→rep3@0xac READ);
  0x25d2a09a8 ldr q0,[x8]; 0x25d2a09ac stur q0,[x8,#4] (16B MTF shift incl rep3 slot); 0x25d2a09b0 str w23,[sp,#0xa0] (rep0:=d)
- sel3 path valid: reads x17[7], shifts [3..6]→[4..7], rep0:=old rep3. Uniform with sel0-2. Decoder = 4-slot, no special-casing.
- decoder also refs rep tables: 0x25d2a0a0c-0x25d2a0a40 (ldrb from 0x25d30035c/33c/34c indexed by w23=distance, small-d fast path) — not rep3-related.

## Flush (cross-check)
- _MshEncoderFlush 0x25d2a2dc0 +0x928. ctx = sp+0x38 (caller: 0x25d2a2ca8 add x0,sp,#0x38; x19=x0 in Flush).
- Flush touches ctx+0x90 (=caller rep0) ONLY: 0x25d2a2e08 ldr w9,[x19,#0x90]; 0x25d2a2e14 str w9,[x19,#0x90]. NO refs to +0x94/0x98/0x9c (rep1/2/3). No ubfx rep_index. → Flush never reads slot3 either.
- [x19,#0xd4] refs (0x25d2a2ea8, 0x25d2a35e4 AppendStream) = ctx-struct fields, unrelated to sp-relative encoder array.
- OPEN (not my verdict): Flush save/restore granularity on raw fallback (only rep0 slot?) vs S3.12c full-restore claim. Flag to parent.

## Raw bytes captured
- ev-enc-rep.txt: E1-E5 (all rep checks L1/L5/L9 with opcodes)
- update block bytes (L5 0x25d2a1738-1758): 710002bf 52800088 5a95c51a b900dbf5 11001348 b86858c8 8b3a48c9 3dc00120 3c804120
- decoder evidence bytes: PENDING (capture 0944-0950 + 099c-09b0 + 0394-0398 windows next)
