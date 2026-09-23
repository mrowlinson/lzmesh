# CKPT-03: walks done, anatomy next
- ALL COMP: tok=1 dist=0 singly 0xC0; lenbytes exact; litc==D; lit_run D-1(first)/D
- MODES: zeros lit=REPEAT bitstream EMPTY; period8/text lit=HUFFMAN; tok=REPEAT; len=RAW(5B:ff+u32); dist=RAW0
- D-SHAPES: 64k:16385,32768,16383; 1m:16385,32768,62448..+tail; mixed: C+3R+C (rand raw-fallback)
- REPRO: period8 394177, zeros1m 491, ab100 51, dup32k +6 raw — all match E00STORE
- PREFIX-CAUSAL: mixed blk0/1 == text64k blk0/1 bytes
- NEXT: roundtrip dec, huff deep-dive, hexdumps, sweep-verify, variants
