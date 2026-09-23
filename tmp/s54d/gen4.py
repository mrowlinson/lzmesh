#!/usr/bin/env python3
"""gen4.py — third length probe: random 4B separators (6 len bytes/token)."""
import os, random
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corp2")
os.makedirs(OUT, exist_ok=True)
random.seed(0x44)
C300 = bytes(random.randrange(256) for _ in range(300))
b = bytearray()
for i in range(6000):
    b += bytes(random.randrange(256) for _ in range(4))
    b += C300
open(os.path.join(OUT, "lencap-r4-300x6k.bin"), 'wb').write(bytes(b))
print("lencap-r4-300x6k.bin:", len(b))
