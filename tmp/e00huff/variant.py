#!/usr/bin/env python3
"""Patch single bytes of an E00 stream -> variant file. Usage: variant.py <in.e00> <off:hexval>... <out>"""
import sys
data = bytearray(open(sys.argv[1], 'rb').read())
for spec in sys.argv[2:-1]:
    off, val = spec.split(':')
    data[int(off)] = int(val, 16)
open(sys.argv[-1], 'wb').write(data)
print(f'{sys.argv[-1]}: patched {sys.argv[2:-1]}')
