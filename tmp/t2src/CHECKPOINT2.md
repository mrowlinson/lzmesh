# T2SRC checkpoint 2 — host 27.0 addrs + own cells

Host (macOS 27, slide 0x4BB6000; file = loaded - slide):
- msh_encode_buffer loaded 0x19630EB40 file 0x191752B40 (size 0x1F5C)
- MshEncoderFlush loaded 0x196310A9C file 0x191754A9C (size 0x9A4)
- MshEncoderAppendStream loaded 0x196310A9C+... file 0x191755440
- dispatcher bl msh at compression_encode_buffer+584 (0x196354C20).

Host sites (loaded / file / bytes):
- L5 loop-back: 0x19631046C/0x19175A46C 11002789 add w9,w28,#9; 470/470 6B0A039F cmp w28,w10; 474/474 7A433122 ccmp w9,w3,#2,lo; 478/478 54FFB789 b.ls->0x19630FB68(+4136); fall 47C -> shared exit.
- shared exit: 0x19631093C/0x19175A93C 6B03013F cmp w9,w3; 940/940 540003A8 b.hi->0x1963109B4(final Flush); fall 944 mid-Flush path.
- cap gate: 958/958 71009D5F cmp w10,#0x27; 95C/95C 5288000B mov w11,#0x4000; 960/960 7A4BC122 ccmp.
- doubling: 0x196311388/0x19175B388 529E7E08 mov w8,#0xf3f0; 38C 940CA69 ldr w9,[x19,#0xc8]; 390 531F7929 lsl; 394 6B08013F cmp; 398 1A883128 csel lo.
- Flush cap cmp 0x196310B84/0x19175AB84 7140117F; emit gate 0x196310BBC/0x19175ABBC 713D011F cmp #0xf40.

27.0 vs 26.5: same idioms, blocks reordered (Flush budget-update at +2280 vs +0x200; L5 loop-back +6444 vs +0xE64; L5 fallthrough direct to shared exit, no 0x1cccc fixup). L0 +9 (host +644 / 26.5 0x1c28c) feeds shared exit, no own cmp.

Own cells (PRNG xorshift seed 0x12345 alph8): 31560->nb2 (b1 last-foot tok5511 len1), 31561->nb3 (b1 mid-foot tok5510 len0, b2 raw9). b0+b1=31552, +9=31561. B1 spend 32769 (+1). maps T2TRIG 31497/31498.

Next: run exp1.lldb (both cells), extract taken/not-taken + regs, write T2SRC.md.
