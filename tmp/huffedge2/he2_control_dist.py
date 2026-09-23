#!/usr/bin/env python3
"""control: distances HUFFMAN, 2-sym len1 table (Kraft 1024), expect ACCEPT 70x41."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from he2_craft import *
HERE = os.path.dirname(os.path.abspath(__file__))

main_lengths = [0]*256
main_lengths[0x00] = 1
main_lengths[0x01] = 1
print("kraft10:", kraft10(main_lengths))
gbit = 1 << 0  # group0 symbols 0..7
packed = [main_lengths[0+i] for i in range(8)]
print("packed:", packed)
meta = [0]*11
meta[0]=1; meta[1]=1
print("meta kraft:", kraftM(meta))
symbols = [0x00]
bs, info = build_bitstream(meta, gbit, packed, main_lengths, symbols)
print("bitstream info:", info)
# literals RAW [0x41], tokens RAW [0x3F], lengths RAW [36], distances HUFFMAN
byte_region = bytes([0x41, 0x3F, 36])
flags = 0 | (0<<3) | (0<<6) | (2<<9)  # D HUFFMAN
print("flags=%#x" % flags)
blk, bi = build_block(70, byte_region, bs, flags, 1, 1, 1, 1)
print("block info:", bi)
stream = blk + bytes([0xFF])
ok, wi = walk_clean(stream)
print("walk:", ok, wi)
p = os.path.join(HERE, "vec_control_dist.bin")
open(p, "wb").write(stream)
print("wrote", p, len(stream))
out = run_decoder(p, 256)
print(out)
