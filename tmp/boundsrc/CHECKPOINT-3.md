## checkpoint 3 host-arm64e mapping COMPLETE
- host extract: $B/outhost/libcompression.dylib 6549504B arm64e sha 1eb30353...315fc57, nm 0 (stripped), file magic cffaedfe
- __TEXT fileoff0 vmaddr 0x191747000; table fileoff 0x65c24 (sole 28B-pattern hit) -> vaddr 0x1917acc24 (page 0x1917ac000 disp 0xc24); T1 @0x65bbc (delta 0x68 same as sim) + LZRAVEN copy @0x849f0
- add#0xc24+adrp scan whole file: 6 hits, ALL target 0x1917acc24, zero elsewhere -> exhaustive
- host sites (unslid; runtime = +slide from lldb image list):
  H1 adrp 0x191753064 add 0x191753068 ldr 0x19175306c sub 0x191753070 b->cmp
  H2 adrp 0x191753320 add 0x191753324 ldr 0x191753328 sub 0x19175332c J12cmp 0x191753330 b.hs 0x191753334 cbz 0x191753338
  H3 adrp 0x191753df8 add 0x191753dfc ldr 0x191753e00 sub 0x191753e04 (w26,w28,w10) b->cmp
  H4 adrp 0x1917540b4 add 0x1917540b8 ldr 0x1917540bc sub 0x1917540c0 J34cmp 0x1917540c4 b.hs 0x1917540c8 cbz 0x1917540cc
  H5 adrp 0x1917542e0 add 0x1917542e4 ldr 0x1917542e8 sub 0x1917542ec cmp 0x1917542f0 b.lo 0x1917542f4(take) b 0x1917542f8
  H6 adrp 0x1917543d4 add 0x1917543d8 ldr 0x1917543dc sub 0x1917543e0 cmp 0x1917543e4 b.hs 0x1917543e8 cbz 0x1917543ec
- idiom bytes identical to sim except adrp/add (addr-dependent) + H3/H5/H6 regalloc (w26/w13 vs w19/w10/w11)
- rulings: tst#0xffff x2 = rep 2B-prefix (NOT bounds); add#0x10000 = scratch carve (NOT bounds); lsr#20 = 3rd hash >>20 (NOT bounds); ccmp = loop/lookahead guards (NOT bounds); #0xff = len-escape 255 (NOT bounds)
- decompiler: r2 pdg 1604 lines, 6x maxDistance[idx*4] refs incl `if (d < *(maxDistance+idx*4))` (pdg-encbuf-clean.c)
