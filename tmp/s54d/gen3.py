#!/usr/bin/env python3
"""gen3.py — second length-increment probe (1-2 length bytes/token)."""
import os, random, struct
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corp2")
os.makedirs(OUT, exist_ok=True)
random.seed(0x31337)
C100 = bytes(random.randrange(256) for _ in range(100))
b = bytearray()
for i in range(9000):
    b += struct.pack('<Q', i)  # unique 8B separator
    b += C100                  # 100B match -> 1 length byte (extra=91)
open(os.path.join(OUT, "lencap-100x9k.bin"), 'wb').write(bytes(b))
print("lencap-100x9k.bin:", len(b))
