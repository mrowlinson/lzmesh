# T2SRC checkpoint 1 — static IDs (26.5 Pal build, vmaddrs=fileoffs)

Targets:
- 26.5 sim: libcompression-ios265-sim.dylib, arm64, 621 syms (431t/101s/54T), sha 5b66dd28..., __text 371132. Pal enc fns: pal_encode_buffer 0x1bb68+0x1edc, PalEncoderFlush 0x1da44+0x888, PalEncoderAppendStream 0x1e2cc+0xb8.
- host extract: MALFORMED (LC_SEGMENT offgruppo past EOF; nm/size fail). lldb-live or ipsw-dsc-disass for 27.0 addrs.

Budget machine (CONFIRMED, no 0x8000 imm anywhere in Pal TEXT; whole-TEXT 0x8000 census=32 hits, 0 in Pal):
- init (encode_buffer): v0=[0x4000,0x4000] 0x1bc5c; str d0,[sp,#0x100]=struct+0xc8 0x1bce4 -> [0xc8]=[0xcc]=0x4000; str w12,[sp,#0x10c]=[0xd4] 0x1bcd0 -> cut=0x4000; [0xd8]=0 0x1bbbc.
- double/clamp (Flush, post-emit 0x1dc44-0x1dc78): ldr w8,[0xc8] 0x1dc48; lsl #1 0x1dc4c; mov w9,#0xf3f0 0x1dc50; cmp 0x1dc54; csel lo 0x1dc58; reset counts; stp w8,w8,[0xc8] 0x1dc6c; [0xd0]=[0xd8]=pos, [0xd4]=budget+pos 0x1dc70-78.
- chain: B0 0x4000 -> B1 0x8000 (computed) -> B2+ 0xF3F0 (clamp). matches T2TRIG spends 16390/32768/62451.
- accumulator: struct+0xcc remaining, decremented per token (Flush lit paths; parser match paths).
- cut pos: [0xd4]=[0xd8]+remaining, or +0 if tok/len cap: Flush 0x1db14-1db2c (cmp #0x4000 0x1db20).

Cut branches (L5):
- L5 loop-back 0x1c9cc add w9,w28,#0x9; 0x1c9d0 cmp w28,w10(cut); 0x1c9d4 ccmp w9,w3,#0x2,lo; 0x1c9dc b.ls 0x1c29c. NOT-taken = cut reached OR tail<9.
- shared exit 0x1d8f0 add w9,w28,#0x9 (L9 fallthrough; L5 exits via 0x1cccc->?); 0x1d900 cmp w9,w3; 0x1d904 b.hi 0x1d960 (final Flush, absorb); else mid Flush 0x1d940 (new block), tbz back 0x1bd80.
- outer gate 0x1bd80 add w8,w28,#0x9; 0x1bd84 cmp; 0x1bd88 b.hi 0x1d960 (len<10 tiny-input path).
- 9-rule = ccmp/add-#9 operands at 0x1c9cc/0x1c9d4 (L5), 0x1d900 (shared), 0x1bd80 (outer), L1 0x1c26c/0x1c28c, L9 0x1d8f0.
- distinguished non-sites: cmp w5,#0x9 level/hash sel 0x1bc6c + 0x1bdb0; cmp w9,#0x8 pack-loop skip (Flush 0x1dda4); tok-cap cmps 0x1c24c/0x1c724/0x1d4a4 (S5.4.c, never fires per U1); emit-gate cmp #0xf40 (Flush 0x1db58, spend>>4<=3904 else -1).

Footer (Flush 0x1e20c-30): 5xu16 modes,tok([0x60]),len([0x50]),lit([0x40]),dist([0x70]). modes=orr(AppendStream rets, shifts 0/3/6/9).

Next: host-27.0 addrs (otool-tolerance or lldb-live dump + 0xf3f0 anchor); own harness + adjacent-pair scan; lldb taken/not-taken at cut + 9 sites.
