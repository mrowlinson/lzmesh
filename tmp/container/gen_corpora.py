#!/usr/bin/env python3
"""gen corpora for container walk — own code"""
import os, random, sys
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
C=f"{D}/corpora"
os.makedirs(C, exist_ok=True)
def w(name, data):
    p=f"{C}/{name}"
    open(p,"wb").write(data)
    print(f"{name}: {len(data)} bytes -> {p}")

# 0: empty
w("c00_empty.bin", b"")
# 1: 1 byte
w("c01_1B.bin", b"A")
# 2: 2 bytes
w("c02_2B.bin", b"AB")
# 3: 64B zeros
w("c03_zeros64.bin", b"\x00"*64)
# 4: 64KB 'A' run
w("c04_run64k.bin", b"A"*65536)
# 5: english-ish text repeated (~100KB)
txt = (b"The quick brown fox jumps over the lazy dog. " * 2500)[:100000]
w("c05_text100k.bin", txt)
# 6: random 100KB (seeded)
rng = random.Random(1234)
w("c06_rand100k.bin", bytes(rng.randrange(256) for _ in range(100000)))
# 7: sequential 0..255 repeated 400x (~102400)
w("c07_seq102k.bin", bytes(i%256 for i in range(102400)))
# 8: mixed 200KB: 50K text + 50K random + 50K zeros + 50K text
rng2 = random.Random(999)
part_rand = bytes(rng2.randrange(256) for _ in range(50000))
mixed = txt[:50000] + part_rand + b"\x00"*50000 + txt[:50000]
w("c08_mixed200k.bin", mixed)
# 9: large 1MB: text repeated
w("c09_text1M.bin", (b"Lorem ipsum dolor sit amet, consectetur adipiscing elit. " * 20000)[:1000000])
# 10: large 2MB mixed: alternate 32K compressible / 32K random x32
rng3 = random.Random(4242)
chunks=[]
for i in range(32):
    chunks.append(b"ABCDEFGH"*4096)  # 32K compressible period-8
    chunks.append(bytes(rng3.randrange(256) for _ in range(32768)))
w("c10_mixed2M.bin", b"".join(chunks))
# 11: binary pattern period 16, 256KB
w("c11_period16_256k.bin", (b"0123456789ABCDEF"*16384)[:262144])
# 12: all-zero 1MB
w("c12_zeros1M.bin", b"\x00"*1000000)
print("done")
