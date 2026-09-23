#!/usr/bin/env python3
"""Generate diverse inputs for meta-edge probing. Own file, deterministic."""
import os, random

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inputs")
os.makedirs(OUT, exist_ok=True)

def w(name, data: bytes):
    p = os.path.join(OUT, name)
    open(p, "wb").write(data)
    print(f"{name} {len(data)}")

# 1. uniform full alphabet 0..255 repeated
w("uniform256_51200.bin", bytes(list(range(256)) * 200))
# 2. uniform 8 symbols 0..7 repeated
w("uniform8_51200.bin", bytes([i % 8 for i in range(51200)]))
# 3. uniform 2 symbols
w("uniform2_51200.bin", bytes([i % 2 for i in range(51200)]))
# 4. uniform 16
w("uniform16_51200.bin", bytes([i % 16 for i in range(51200)]))
# 5. random alphabets deterministic
for a in [2, 4, 8, 16, 32, 64, 128, 256]:
    rng = random.Random(0x1234 + a)
    w(f"rand{a}_50000.bin", bytes(rng.randrange(a) for _ in range(50000)))
# 6. text-like
txt = (b"The quick brown fox jumps over the lazy dog. " * 1200)[:50000]
w("text_50000.bin", txt)
# 7. periodic
for p in [3, 4, 8, 16, 64]:
    pat = bytes([(i * 37 + 11) % 256 for i in range(p)])
    w(f"period{p}_50000.bin", (pat * (50000 // p + 1))[:50000])
# 8. runs
w("runA_50000.bin", b"A" * 50000)
w("runAB_50000.bin", b"AB" * 25000)
w("runABC_50000.bin", b"ABC" * 16667 + b"A")
# 9. increasing
w("incr_51200.bin", bytes([i % 256 for i in range(51200)]))
# 10. skewed: 90% 'X', 10% random
rng = random.Random(99)
w("skew90_50000.bin", bytes(0x58 if rng.random() < 0.9 else rng.randrange(256) for _ in range(50000)))
# 11. two-value uniform large (candidate degenerate meta)
w("two_Aa_40000.bin", (b"Aa" * 20000))
# 12. single-symbol plus one outlier (near-single)
w("single_plus1_20000.bin", b"Z" * 19999 + b"Q")
# 13. small sizes for header count
for n in [100, 500, 2000, 10000]:
    rng = random.Random(n)
    w(f"rand256_{n}.bin", bytes(rng.randrange(256) for _ in range(n)))
print("done")
