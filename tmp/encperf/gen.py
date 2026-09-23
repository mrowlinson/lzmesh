#!/usr/bin/env python3
"""gen.py — deterministic input generator for encperf. Writes under ./inputs/."""
import os, random, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(ROOT, "inputs")
os.makedirs(IN, exist_ok=True)

def w(name, data: bytes):
    p = os.path.join(IN, name)
    with open(p, "wb") as f:
        f.write(data)
    print(f"{name} {len(data)}B")

PANGRAM = b"The quick brown fox jumps over the lazy dog. "

def text_n(n):
    rep = (PANGRAM * ((n // len(PANGRAM)) + 1))[:n]
    return rep

def rand_n(n, seed=42):
    r = random.Random(seed)
    return bytes(r.randrange(256) for _ in range(n))

def mixed_n(n, seed=1234):
    # deterministic mixed: 3-way interleave text/zeros/rand in 4KB chunks
    # chunk pattern repeats: text, zeros, rand, period16
    r = random.Random(seed)
    randpool = bytes(r.randrange(256) for _ in range(65536))
    out = bytearray()
    i = 0
    while len(out) < n:
        kind = (i // 4096) % 4
        take = min(4096, n - len(out))
        if kind == 0:
            out += text_n(take)
        elif kind == 1:
            out += b"\x00" * take
        elif kind == 2:
            off = (i * 7919) % (len(randpool) - take)
            out += randpool[off:off+take]
        else:
            pat = b"ABCDEFGH12345678"
            out += (pat * ((take // 16) + 1))[:take]
        i += take
    return bytes(out)

def pool_n(n, k, seed=99, wordlen=8):
    # K distinct 8B words repeated round-robin (crowding family)
    r = random.Random(seed)
    words = set()
    while len(words) < k:
        words.add(bytes(r.randrange(256) for _ in range(wordlen)))
    words = sorted(words)
    out = bytearray()
    j = 0
    while len(out) < n:
        out += words[j % k]
        j += 1
    return bytes(out[:n])

def period_n(n, p):
    pat = bytes((65 + (i % 26)) for i in range(p))
    return (pat * ((n // p) + 1))[:n]

def main():
    # 6 standard
    w("std_empty.bin", b"")
    w("std_1B.bin", b"A")
    w("std_100B_text.bin", text_n(100))
    w("std_4K_rand.bin", rand_n(4096, 42))
    w("std_64K_zeros.bin", b"\x00" * 65536)
    w("std_1M_mixed.bin", mixed_n(1 << 20))
    # size sweep mixed 1K..8M
    for kb in [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192]:
        n = kb * 1024
        w(f"sweep_{kb}K_mixed.bin", mixed_n(n))
    # crowding families 256KB: K distinct 8B words
    for k in [1, 2, 4, 8, 16, 64, 256, 1024, 4096]:
        w(f"crowd_K{k}_256K.bin", pool_n(256 * 1024, k))
    w("crowd_rand_256K.bin", rand_n(256 * 1024, 777))
    # periods 256KB
    for p in [1, 2, 4, 8, 16, 64, 256]:
        w(f"period_P{p}_256K.bin", period_n(256 * 1024, p))
    # short-match grid base: 64KB random + planted copy at D with len L (generated in run_grid.py)
    w("grid_base_64K.bin", rand_n(64 * 1024, 2024))
    print("done")

if __name__ == "__main__":
    main()
