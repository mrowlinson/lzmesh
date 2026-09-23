# CEIL9SRC-B checkpoint 3 — Pal static census complete (26.5 arm64, sha 5b66dd28)

Target: iOS 26.5 sim libcompression.dylib, arm64, 961088 B, nm 621 (431 t/101 s/54 T).
__text 371132 @0x640, __const 485569. Pal family 11 syms, zero noise.
27.0 sim runtime has NO libcompression (uses host). Host = dyld cache (lldb next).

Encoder ranges: scratch_size 1bb30-68; encode_buffer 1bb68-1da44; Flush 1da44-1e2cc; Append 1e2cc-384.
2581 insns sliced. Files: pal-enc-range.txt, census9.txt (255), census2.txt (276),
plus9-windows.txt, test2-tail.txt, flush.txt, append.txt, enc-head.txt.

## +9 census (THE hunt) — 6 add sites + 3 level-cmps + 1 shift
- 1bd80 [encode_buffer] add w8,w28,#9 (88 27 00 11); cmp w8,w3; b.hi 1d960. Block-head TEST2.
- 1c26c [encode_buffer] add w9,w28,#9 (89 27 00 11); cmp w28,w10; ccmp w9,w3,#2,lo; b.ls loop. Per-token TEST2.
- 1c28c [encode_buffer] add w9,w28,#9; b 1d900. L0 TEST2 (w28=rem+litpos).
- 1c9cc [encode_buffer] add w9,w28,#9; cmp/ccmp; b.ls 1c29c / b 1cccc. Skip-ahead TEST2.
- 1d8f0 [encode_buffer] add w9,w28,#9; cmp/ccmp; b.ls 1d020 / fall 1d900. L9-path TEST2.
- 1d900 [encode_buffer] cmp w9,w3 (3f 01 03 6b); b.hi 1d960 absorb else split. THE TEST2 pad.
- 1db68 [Flush] add w10,w22,#9 (ca 26 00 11); header reserve (outlen+9 vs cap; then tag+size writes).
- level cmps (NOT split +9): 1bb38 cmp w0,#9 (scratch), 1bc6c/1bdb0 cmp w5,#9 (level==9 hashbits).
- 1e038 orr lsl #9 = flags assembly (mode_dist<<9). NOT value 9.

## 257/258: ABSENT as immediates (sweep hex+dec over 2581 insns)
- lc=1 iff R<=257 emergent: 1dce0 subs w8,R,#3 + 1e250/1e278 cmp w8,#0xff.
  R-3<=254 <=> R<=257 -> 1 byte; else 0xff + u32 (5 B). Sites: 1e24c-1e2a4.
- 255 census: 14 cmp #0xff + 6 mov #0xff (length paths, all levels). 256: once (1dbf0 cmp, DEAD: ctx+0x30=0x2156c const).
- 39 census: 1c834,1d5b4 (lazy take-if->39), 1d91c (split rem<=39 cap branch = U4 site).
- Levels {0,1,5,9} enforced 1bd8c-1dbc0; else ret 0. L0->1c280, L1->1be94, L5->1c294, L9->1d020.
- b0 stop-init quirk 0x4000 confirmed (1bcd0). Budget double+cap 0xf3f0 (1dc4c-58). MAX_SIZE guard (1bb68).
- C6 (1e200-208), FOOTER +10 (1e1e8), step-4 whole-RAW E+5/E+6 (1d984-1da08), END 0xff (1da00-04).
- ctx map: +0x18 outlen +0x1c outcap +0x30 const2156c +0x38/40 lit +0x48/50 len +0x58/60 tok
  +0x68/70 dist +0x80 recent +0xa4/c4 saved +0xc8 budget +0xcc rem +0xd0 blkstart +0xd4 stop +0xd8 lpos.
- Terminator: R==0 tok 0x00; R==1 lit+tok 0x40; R==2 tok 0x80; R>=3 escape+tok 0xc0. All rep0-L2.

## Open for host (Msh 27.0) + lldb
- Same 6+1 +9 shape? Same TEST2 pad? Dead #0x100 still there? ctx same?
- TRUE +9 verdict pending lldb: loop-guard (look-ahead 9B: 8B hash at +1) vs header-9 economics.
  Flush +9 = COMP_HEADER (proven by tag/size writes). Loop +9 feeds TEST2 only.
- U3 edge: L0 n=258 (R=257 lc1) vs n=259 (R=258 lc5). T1: 16393 absorb / 16394 split.
