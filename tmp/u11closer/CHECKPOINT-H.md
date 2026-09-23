# CHECKPOINT-H — static + host-dynamic cells (2026-09-17 ~00:35 UTC)

## S-cells (Pal26.5 file work/pal26.dylib) — ALL HOLD

- S1 anchors (logs/S/S1-anchors.log): size 961088B; sha
  5b66dd288f0b1e03206ae5cb5c2b76401c0cf38c6dbaff8b1893df8f25f7d54e;
  nm=621 (431 t / 101 s / 54 T); __text 371132 __const 485569 __cstring 311;
  pos-control 1; pal_encode_buffer @0x1bb68; rep@0x7b46c rep4@0x7b47c
  rep8@0x7b48c maxD@0x7b4c0.
- S2 consts (work/pal_enc.dis 1979 lines, logs/S/S2-*): x7=C1
  (mov 0xb100 + movk 0x4c1d<<16,0x97cb<<32,0x995d<<48; 4 sites +476/+780/
  +4408/+5252); x30=C2 (mov 0xb1000000 + movk 0x4c1d<<32,0x97cb<<48; 3 sites);
  w24=C3 (mov 0xb100 + movk 0x3779<<16; multi-site). Hash idiom @+2256:
  mul x10,x8,x7; lsr x13,x10,x25; mul x10,x8,x30; lsr x14,x10,x25;
  mul w10,w8,w24; lsr w15,w10,#20; heads ldr; insert loop +2312..2364.
  x25 never written in func (callee-saved, live-in shift=64-hb).
- S3 rep bytes (logs/S/S3-repbytes.log): rep 00 11 12 12 14 14 12 15
  18 12 14 16 18 1a 1c 1e; rep4 00 05 06 06 08 05 06 07 08 09 0a 0b 0c 0d
  0e 0f; rep8 00 09 0a 09 0c 0a 0c 0e 10 09 0a 0b 0c 0d 0e 0f.
  rep8+16 = 01 00 00 00 ×4 (9x-u32-1 flank @0x7b49c, matches Q1F5 note).
  maxD@0x7b4c0: 16B mostly-0 + u32@+12 = 0x1000; +16 row 00 00 01 00 …
  (recorded, not U11).

## H-cells (host 27.0, __text base 0x1963037c0 — same slide as Q1F5)

- H0 (logs/H/H0*.log): x5=0xe05 at encode entry; encode entry text+45952 =
  0x19630eb40 (+0: MAX_SIZE bit31 gate); hash site +1072 = 0x19630ef70, idiom
  mul x10,x8,x7; lsr x13; mul x10,x8,x30; lsr x14; mul w10,w8,w1 (h3 const in
  w1 — reg alloc differs from Pal w24); lsr w15,#20; heads; insert loop.
  lldb resolves `msh_encode_buffer` name in-process.
- H3 consts: host +1072 idiom uses x7/x30 = C1/C2 (same regs as Pal). Immediate
  load sites: TO-CAPTURE (dis around encode setup; 1 quick session).
- H1 (logs/H/H1b-capture.log): 690 hits; 24/24 fresh words EXACT (x28=pos,
  x13=h1, x14=h2); x25=49 constant = 64-15 ✓ (N=2000 hb=15).
- H2: visit order 690/690 EXACT vs step=1+((p-1)>>8) (first gap 257→259;
  deck's two hand candidates were post-increment misreads — MD formula exact).
- Method note: pre-launch absolute `breakpoint set -a` never plants (H1/H2 zero
  hits); post-launch plants (resolved=1). Recorded for lane reuse.

## Open before B-cells

- H3 immediate bytes on host (1 session) + C3-site (w1 loads) — then sim legs.
