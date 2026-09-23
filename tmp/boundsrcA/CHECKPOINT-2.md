# CHECKPOINT-2 — const hunt complete (static)
## (a) Immediate hunt, encoder __TEXT (values 4095/4096/65535/65536/1048575/1048576, hex+dec+lsl forms)
Global: 516 hits / 99121 insns (mostly Brotli/Rav/LZ4/Huffman-shared).
Inside Msh ENCODER functions — 4 total, ZERO bound compares:
- E1 0x25d2a0ebc [_msh_encode_scratch_size] orr w10,w9,#0x100000 — scratch-size math. OUT.
- E2 0x25d2a0fc8 [_msh_encode_buffer] add x9,x9,#0x10,lsl#12 — +65536 carve/align math. OUT.
- E3 0x25d2a1628 [_msh_encode_buffer] tst w11,#0xffff — u32-xor low-16 probe (2B quick-match). OUT.
- E4 0x25d2a23ac [_msh_encode_buffer] tst w11,#0xffff — same idiom, second site. OUT.
No cmp against 0xFFF/0xFFFF/0xFFFFF anywhere in encoder. Bounds NOT immediate-encoded.

## maxDistance table (MshFilterMatchjj.maxDistance @0x25d3003a4, 28B upper → next sym 0x3c0)
Hex: 00*12 | 00 10 00 00 | 00 00 01 00 | 00 00 10 00 | 00 00 00 80
u32le x7: [0, 0, 0, 4096, 65536, 1048576, 0x80000000]
Reading: index by min(len,6) → exclusive upper bound on distance.
d<=4095 ⟺ d<4096; d<=65535 ⟺ d<65536; d<=1048575 ⟺ d<1048576; len>=6 → d<2^31 (unbounded).

## Table use sites (adrp+add #0x3a4 → ldr w,[base,w9,uxtw#2]) — 6, all _msh_encode_buffer
- S1 0x25d2a18b0 (x11) load@0x18b8; sub w21,w28,w10; b → shared cmp 0x25d2a1b60
- S2 0x25d2a1b50 (x10) load@0x1b58; sub w21,w28,w11; cmp w21,w9 @0x1b60; b.hs reject; cbz w8 reject
- S3 0x25d2a2630 (x12) load@0x2638; sub w19,w28,w11; b → shared cmp 0x25d2a28e0
- S4 0x25d2a28d0 (x11) load@0x28d8; sub w19,w28,w12; cmp w19,w9 @0x28e0; b.hs reject; cbz w8 reject
- S5 0x25d2a2af4 (x12) load@0x2afc; sub w10,w27,w11; cmp w10,w12 @0x2b04; b.lo take@0x2bec else skip
- S6 0x25d2a2bd4 (x11) load@0x2bdc; sub w10,w27,w12; cmp w10,w11 @0x2be4; b.hs skip; cbz w21 skip; fall take
Common head (all 6): match-extend (rbit/clz byte count) → w=len →
  cmp w,#0x6; mov #0x6; csel w9/min,lo → ldr w9,[maxD+w9*4] → sub wD,cur,cand → cmp wD,w9
Predicate: TAKE iff d < maxDistance[min(len,6)] (unsigned). Idx0-2 → 0 = always reject.
Context: S1/S2 + S3/S4 sit pre-lazy (cmp #0x27=39 take-long; clz dist-cost; 4x/lsl2, +4/+8
penalties visible); S5/S6 inside +1/+2 chooser (cost cmp lsl2/+4). All 6 match-take-path. Zero OUT.
Decoder refs rep_distance only (6x); decoder never refs maxDistance (encoder-only policy, static).

## (b) Triage TOP-1: _msh_encode_buffer compare/take region (S2 tail @0x1b60). Decompile next.
