#!/usr/bin/env python3
"""seed-fixed corpora generator. own code, no upstream."""
import random, os, sys
OUT = os.path.dirname(os.path.abspath(__file__)) + "/corp"
os.makedirs(OUT, exist_ok=True)
def w(name, data: bytes):
    p = os.path.join(OUT, name)
    open(p,"wb").write(data)
    print(f"{name} {len(data)}")
SEED=0xE00B
# 1. zeros
w("zeros-64k.bin", b"\x00"*65536)
# 2. text-ish: repeated english sentence
sent = b"The quick brown fox jumps over the lazy dog. "
w("text-64k.bin", (sent*((65536//len(sent))+1))[:65536])
# 3. random-alpha A=4 / A=64 / A=256, seed fixed, 64K each
for A in (4,16,64,256):
    r = random.Random(SEED*1000+A)
    if A==256:
        data = bytes(r.randrange(256) for _ in range(65536))
    else:
        # alphabet = first A bytes of 0..255 mapped? use values 0..A-1 + ord('A') to keep printable-ish
        # document: byte = 65 + randrange(A) mod 256
        data = bytes((65 + r.randrange(A)) % 256 for _ in range(65536))
    w(f"alpha{A}-64k.bin", data)
# 4. main sweep sizes for alpha64 seed-fixed, prefix-nested (each larger extends smaller? NO - independent draws with same seed prefix)
# For size sweep we want prefix-nested so prefix-causality also testable: generate 5M once, slice prefixes.
r = random.Random(SEED)
big = bytes((65 + r.randrange(64)) % 256 for _ in range(5*1000*1000))
for sz in (100_000, 250_000, 500_000, 1_000_000, 2_000_000, 5_000_000):
    w(f"sweepA64-{sz}.bin", big[:sz])
# also alpha16 1M for cross-check
r = random.Random(SEED+1)
big16 = bytes((65 + r.randrange(16)) % 256 for _ in range(1_000_000))
w("sweepA16-1000000.bin", big16)
# alpha4 1M
r = random.Random(SEED+2)
big4 = bytes((65 + r.randrange(4)) % 256 for _ in range(1_000_000))
w("sweepA4-1000000.bin", big4)
# 5. prefix-causality pair: P=200K common prefix (from big), suffixes differ
P = big[:200_000]
rA = random.Random(0xA11CE); sA = bytes((65 + rA.randrange(64)) % 256 for _ in range(200_000))
rB = random.Random(0xB0B); sB = bytes((65 + rB.randrange(64)) % 256 for _ in range(200_000))
w("prefix-PA.bin", P+sA)
w("prefix-PB.bin", P+sB)
# 6. no-fixed-block fine sweep around 64K/128K/256K/1M (alpha64, prefix-nested from big5M? big is 5M so ok)
for base in (65536, 131072, 262144, 1048576):
    for d in (-8192,-4096,-1024,-128,0,128,1024,4096,8192):
        sz = base+d
        w(f"step-{base}-{sz}.bin", big[:sz])
print("done")
