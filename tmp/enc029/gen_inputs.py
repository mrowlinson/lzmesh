#!/usr/bin/env python3
# gen_inputs.py — deterministic input corpus for enc029. Writes into $OUTDIR (tmp/enc029/inputs/).
import os, random, sys
out = sys.argv[1] if len(sys.argv) > 1 else "inputs"
os.makedirs(out, exist_ok=True)
def w(name, data: bytes):
    p = os.path.join(out, name)
    open(p, "wb").write(data)
    print(f"{name}: {len(data)}B")
# 1B
w("in_1B_A.bin", b"A")
# 100B text: repeated sentence truncated
s = (b"The quick brown fox jumps over the lazy dog. " * 4)[:100]
assert len(s) == 100
w("in_100B_text.bin", s)
# 4KB random seeded
r = random.Random(0x029)
w("in_4KB_rand.bin", r.randbytes(4096))
# 64KB zeros
w("in_64KB_zeros.bin", bytes(65536))
# 300KB mixed: 100KB text + 100KB zeros + 100KB seeded random
r2 = random.Random(0x300)
text100k = (b"Lorem ipsum dolor sit amet, consectetur adipiscing elit. " * 2000)[:100000]
assert len(text100k) == 100000
mixed = text100k + bytes(100000) + r2.randbytes(100000)
assert len(mixed) == 300000
w("in_300KB_mixed.bin", mixed)
# empty handled as @empty, no file
print("empty: @empty (0B, no file)")
