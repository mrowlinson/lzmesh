# CKPT2 t1src
- init solved: 0x1bc5c movi.2s v0,#0x40,lsl#8 -> lanes 0x4000; 0x1bce4 str d0,[sp,#0x100] -> [0x100]=0x4000 + [0x104]=0x4000 (remaining init). 0x1bcd0 str w12,[0x10c]=0x4000 (stop init).
- slots: [0x104]=remaining (dec/lit/len/dist/tok), [0x10c]=stop=lit+rem, [0x110]=lit_pos, w28=pos, w3=size, [0x98]=tokcnt, [0x88]=lencnt.
- L1 cut site: 0x1c230-0x1c27c (recompute max<0x4000 gate + stop=lit+rem; loop cond pos<stop && pos+9<=size; exit->0x1d900).
- cut/tail head 0x1d900: pos+9>size->FINAL flush(end=size); else end=lit+(rem if rem>39&&caps else 0), flush, loopback 0x1bd80.
- todo: Flush full (doubling? cap? absorb?), L5/L9 sites, lldb host.
