#!/usr/bin/env python3
"""sanity.py — one valid HUFFMAN block, verify ACCEPT."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmin")
from build_block import *
import subprocess, os

D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmin"
# k=2 valid: syms 0x41,0x42 len1
lengths = [0]*256
lengths[0x41] = 1
lengths[0x42] = 1
print("kraft", kraft_sum_1024(lengths))
lit = bytes([0x41,0x42]*10)  # 20
tok = 0xC7
lens = bytes([16,71])
stream, info = build_block(100, lit, lengths, tok, lens)
print(info)
print("stream len", len(stream), "walk: ds", info["ds"], "bo", info["bo"], "fo", info["fo"])
open(f"{D}/sanity.lz","wb").write(stream)
r = subprocess.run([f"{D}/huffmin_probe", f"{D}/sanity.lz", "1048576"], capture_output=True, text=True)
print(r.stdout); print(r.stderr)
