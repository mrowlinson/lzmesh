# CHECKPOINT freshfrac2
- harness ff2enc (enc/dec/scratch/walk + dlopen opt) OK. scratch E00/01/05/09: 323468/1372044/1388428/8728460, dec 65536 all.
- parser ff2parse (walk/footer/byteregion/token/dist-sym/lanes) OK. replay ff2replay (RAW/REPEAT+suffix) OK.
- huffman ff2huff + full ff2full (all modes + clamp) 25/25 EXACT (text/a4/run/mix/rand32 x E00/01/05/09 + bigtext/rand200k/a8/period/sparse).
- U1 CLOSED: fresh filter L3<=4095 L4<=65535 L5<=1048575 L6+ open(2M ok) L2 never. grid 29/30 MATCH, only (4096,3) LITERAL. tok 0x21..0x26. dsym d65:18 d128:27 d256:2f d1024:3f d4096:4f.
- U2 RUNNING (u2.py, L3..45 x d1/8/64, TAKE/DEFER).
- TODO: U3 rep minima, U4 d9..40 suffix, U5 gap2+cost, U6 E00/E01 grid, U7 xblock short.
