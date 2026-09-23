# STATIC findings (own disasm, 27.0-sim, _msh_encode_buffer @0x25d2a0edc)
All inline in one function. w5=level. w28=pos w3=len x20=in-base.
## dispatch
- +0x22c cmp w5,#4 b.gt L5/L9; L0:cbz->+0x718 literal-only; L1:cmp#1 b.ne fail ->L1loop; L5:b.eq->L5loop; L9:b.ne fail ->L9loop
## L1 loop @0x1210 (E01)
- rep0: 0x121c ldrh+0x1220 ldrh 0x1224 cmp 0x1228 b.ne->hash; take w19=2 (0x1230). MIN2, rep0-only.
- fresh: 0x12d4 tst x11,#0xffffffffffff (48b=6B) 0x12d8 b.eq->match w19=6 (0x12fc). MIN6. no filter. no lazy.
## L5 loop @0x1610 (E05)
- rep0: 0x161c/0x1620 ldr4B 0x1624 eor 0x1628 tst w11,#0xffff (2B) 0x162c b.eq->take w22=2 (0x1690) w21=0. MIN2.
- rep1: 0x1638 ldr 0x163c cmp4B 0x1640 b.ne->rep2; take w22=4 (0x1648) w21=-1. MIN4.
- rep2: 0x16dc ldr 0x16e0 cmp4B 0x16e4 b.ne->hash; take w22=4 (0x16ec) w21=-2. MIN4.
- rep3: NO CHECK anywhere in loop. never.
- rep-take immediate @0x172c cbz/+0x85c, no lazy.
- H1: 0x1840 eor 0x1844 tst x13,#0xffffffffffffff (56b=7B) 0x1848 b.eq->w8=7 (0x1ac4), NO filter.
- H2: 0x184c eor 0x1850 tst x12,#0xffffffffff (40b=5B) 0x1854 b.eq->w8=5 (0x1b08)->filter.
- H3: 0x1858 eorw 0x185c tst x8,#0xffffff (24b=3B) 0x1860 b.ne->NOMATCH; else w8=3 (0x1868)->filter.
- filter: 0x18a4 cmp w8,#6; min(w8,6); 0x18b8 ldr w9,[maxDistance+w9*4]; 0x1b60 cmp w21(dist),w9; 0x1b64 b.hs->NOMATCH(0x1d2c).
- maxDistance @0x25d3003a4: [0,0,0,0x1000,0x10000,0x100000,0x80000000] (7xu32, fileoff 398244).
- => fresh take needs: L3:dist<4096; L4:dist<64K; L5:dist<1M; L6+:always. L2: impossible (no 2B hash; maxD[2]=0).
- lazy: backext 0x1b68; len>39 take 0x1ba8; cost; +1rep0 2B-ldrh 0x1be0; +1hash 7B-tst 0x1c70; +2rep0 3B-tst 0x1c8c; final 0x1d28 cbnz w8->TAKE (no length reject => NO gain gate).
## L9 loop @0x2394: mirrors L5 exactly
- rep0 2B 0x23ac; rep1 4B 0x23c0; rep2 4B 0x2464; H1 7B 0x25c4; H2 5B 0x25d0; H3 3B 0x25dc; filter 0x2624/0x28c4/0x2ae8/0x2bc8; take 0x2c54. +1 = full 3-hash search (0x2a80/2a8c/2a98).
## loop guard (all levels): pos+9<=len to enter match-find (0x10fc/0x15e0/0x1d40/0x2c6c). last <9B: literals only. => min-9 folklore = tail rule, not match rule.
## bytes: gate_bytes.txt (57 words). tables: maxDistance hex above; rep_distance* context-only.
