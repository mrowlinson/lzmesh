# CEIL9SRC-B checkpoint 4 — host Msh static 1:1 vs Pal (27.0 arm64e)

lldb resolves 7 Msh syms (unslid): msh_encode_buffer 0x191752B40, MshEncoderFlush
0x191754A9C, MshEncoderAppendStream 0x191755440 (+decode 3, enc_scratch 0x191752B0C).
Slide 0x4BBC000. Spans (slid): encode 0x19630EB40-0x196310A9C (8028B); Flush
0x196310A9C-0x196311440 (2468B); Append 0x196311440-0x196311500 (192B).

## Site map Pal -> Msh (all regs/bytes verified)
- head+9: 1bd80 (88 27 00 11, add w8,w28,#9) -> 0x19630ed78 (88 27 00 11) SAME bytes.
- L0+9: 1c28c (89 27 00 11) -> 0x19630edc4 (89 27 00 11) SAME.
- pertok+9: 1c26c (89 27 00 11) -> 0x19631092c (89 27 00 11) SAME. (L1 loop; L9 tokens rejoin via skip pad)
- skip5+9: 1c9cc -> 0x19630f518 (89 27 00 11) SAME.
- skip9+9: 1d8f0 -> 0x19631046c (89 27 00 11) SAME.
- PAD cmp: 1d900 (3f 01 03 6b, cmp w9,w3; b.hi absorb) -> 0x19631093c (3f 01 03 6b) SAME.
- split39: 1d91c (5f 9d 00 71, cmp rem,#0x27) -> 0x196310958 (5f 9d 00 71) SAME.
- Flush+9: 1db68 (ca 26 00 11, add w10,w22,#9) -> 0x196310bcc (49 27 00 11, add w9,w26,#9) RENAMED.
- len: 1dce0 a8 0e 00 71 subs w8,w21,#3 -> 0x196310cf8 (a8 0e 00 71) SAME.
  1e250/1e278 cmp #0xff (1f fd 03 71) -> 0x1963113c4/0x1963113f0 (1f fd 03 71) SAME.
- dead256: 1dbf0 (5f 01 04 71) -> 0x196310c18 (5f 01 04 71) SAME. ctx+0x30=0x2156c BOTH (Msh 0x19630ebd4 str).
- level9: 1bc6c/1bdb0 (bf 24 00 71) -> 0x19630ec84/0x19630eda8 (bf 24 00 71) SAME. All unshifted (sh=0).
- stop quirk 0x4000: 1bcd0 -> 0x19630ec70 SAME. budget movi.2s/d0: SAME. hashbits caps 21/18 + clz: SAME.
- END 0xff + outlen+1: 1da00/1d9f8 -> 0x196310a54/0x196310a4c. step-4 E+5: 1d984 -> 0x1963109d8.
- C6 cmp/b.le: 1e200-208 -> (same shape, in Flush tail past dump; trusted by clone-parity, NOT re-read).
  Correction: C6/footers NOT explicitly re-read on Msh; do not cite Msh addrs for them.

## Census (host span 0x19630EB40-0x196311500, decode-based + movn gap scan)
- add #9: 6 (5 loop w28 + 1 Flush). cmp #9: 2 (level). No shifted (#9,lsl#12) anywhere in span.
- 257/258: ZERO (add/sub/cmp/movz/movn). Nearest: 0x19630B560 (below), 0x196332E08 (above).
- 256: ONE (dead cmp). 255: 12 cmp + 7 mov (6 lenpaths + 1 END). 39: 3 (2 lazy + 1 split-cap).
- host-census.txt: 149 lines, function-attributed. Pal census9.txt: 255 lines / 2581 insns.
- Msh = Pal + reg rename + retab + lane-zero reorder. Bitstream-truth deltas: NONE in TEST2/terminator/length/header paths.
