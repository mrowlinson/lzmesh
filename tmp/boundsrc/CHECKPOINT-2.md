## checkpoint 2 static-filter-idiom FOUND (sim27 addrs, unslid)
- table maxDistance @0x25d3003a4 fileoff 398244, 28B = u32[0,0,0,0x1000,0x10000,0x100000,0x80000000]
- idiom x6, all inline _msh_encode_buffer (0x25d2a0edc..0x25d2a2dc0):
  S1 18b0 adrp x11; 18b4 add #0x3a4; 18b8 ldr w9,[x11,w9,uxtw#2]; 18bc sub w21,w28,w10; -> joint cmp 1b60
  S2 1b50 adrp x10; 1b54 add #0x3a4; 1b58 ldr w9,[x10,w9,uxtw#2]; 1b5c sub w21,w28,w11; fall cmp 1b60
  J12 1b60 cmp w21,w9; 1b64 b.hs ->1d2c reject; 1b68 cbz w8 ->1d2c
  S3 2630 adrp x12; 2634 add #0x3a4; 2638 ldr w9,[x12,w9,uxtw#2]; 263c sub w19,w28,w11; -> joint cmp 28e0
  S4 28d0 adrp x11; 28d4 add #0x3a4; 28d8 ldr w9,[x11,w9,uxtw#2]; 28dc sub w19,w28,w12; fall cmp 28e0
  J34 28e0 cmp w19,w9; 28e4 b.hs ->2c58 reject; 28e8 cbz w8 ->2c58
  S5 2af4 adrp x12; 2af8 add #0x3a4; 2afc ldr w12,[x12,w10,uxtw#2]; 2b00 sub w10,w27,w11; 2b04 cmp w10,w12; 2b08 b.lo ->2bec take else ->2c24
  S6 2bd4 adrp x11; 2bd8 add #0x3a4; 2bdc ldr w11,[x11,w10,uxtw#2]; 2be0 sub w10,w27,w12; 2be4 cmp w10,w11; 2be8 b.hs ->2c24 reject; take@2bec cbz w21
- prefix idiom each: cmp wLen,#6; mov wI,#6; csel wI,wLen,wI,lo (idx=min(len,6))
- 7B-prefix paths skip filter (1abc->1b68, 283c->28e8, 2b30->2bec): len>=7 auto-pass
- full-__text #0x3a4 refs = 6 exactly (grep llvm-full.txt). decoder: zero refs.
- blocks: A=S1/S2 main-pos 3-hash filter; B=S3/S4 2nd-site clone; C=S5/S6 +1-lazy filter->cost chooser (2bec: 4xlen+distcost+4 vs cur)
