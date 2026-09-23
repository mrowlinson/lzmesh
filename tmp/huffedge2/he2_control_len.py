#!/usr/bin/env python3
"""control: lengths HUFFMAN, 2-sym len1 table (Kraft 1024), expect ACCEPT 70x41."""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from he2_craft import *

HERE = os.path.dirname(os.path.abspath(__file__))

# main table: symbols 60,61 len1; rest 0
main_lengths = [0]*256
main_lengths[60] = 1
main_lengths[61] = 1
print("kraft10:", kraft10(main_lengths))
# group7 (56..63) only
gbit = 1 << 7
packed = [main_lengths[56+i] for i in range(8)]
print("packed:", packed)
used = 8*bin(gbit).count("1")
assert used == len(packed) == 8
# meta: symbols 0,1 len1
meta = [0]*11
meta[0] = 1; meta[1] = 1
print("meta kraft:", kraftM(meta))
symbols = [60]
bs, info = build_bitstream(meta, gbit, packed, main_lengths, symbols)
print("bitstream info:", info)
byte_region = bytes([0x41, 0x07])  # literals RAW, tokens RAW
flags = 0 | (0<<3) | (2<<6) | (0<<9)
blk, bi = build_block(70, byte_region, bs, flags, 1, 1, 1, 0)
print("block info:", bi, "flags=%#x" % flags)
stream = blk + bytes([0xFF])
ok, wi = walk_clean(stream)
print("walk:", ok, wi)
p = os.path.join(HERE, "vec_control_len.bin")
open(p, "wb").write(stream)
print("wrote", p, len(stream), "bytes")
print("hex:", stream[:40].hex(" "))
out = run_decoder(p, 256)
print(out)
