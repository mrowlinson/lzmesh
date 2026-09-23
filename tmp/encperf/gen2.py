#!/usr/bin/env python3
"""gen2.py — diff-hunt corpus + rand/text sweeps."""
import os, random
ROOT = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(ROOT, "inputs")

def w(name, data: bytes):
    p = os.path.join(IN, name)
    with open(p, "wb") as f:
        f.write(data)
    print(f"{name} {len(data)}B")

WORDS = b"the quick brown fox jumps over lazy dog apple banana cherry delta echo foxtrot golf hotel india juliet kilo lima ".split()
def text_words(n, seed=7):
    r = random.Random(seed)
    out = bytearray()
    while len(out) < n:
        out += r.choice(WORDS) + b" "
    return bytes(out[:n])

CODE = [b"def foo(x):\n    return x*2+1\n", b"for i in range(n):\n    total += a[i]\n",
        b"if x > 0:\n    print('pos')\nelse:\n    print('neg')\n",
        b"class Bar:\n    def __init__(self):\n        self.v = 0\n"]
def code_like(n, seed=11):
    r = random.Random(seed)
    out = bytearray()
    while len(out) < n:
        out += r.choice(CODE)
        if r.random() < 0.2:
            out += f"# c{r.randrange(100000)}\n".encode()
    return bytes(out[:n])

def sparse_matches(n, frac=0.05, seed=13):
    r = random.Random(seed)
    base = bytearray(r.randrange(256) for _ in range(n))
    # plant copies: pick src, dst, len
    nplant = int(n * frac / 32)
    for _ in range(nplant):
        L = r.choice([16, 24, 32, 48, 64])
        D = r.choice([64, 512, 4096, 32768, 131072])
        dst = r.randrange(n - L)
        src = dst - D
        if src < 0:
            continue
        base[dst:dst+L] = base[src:src+L]
    return bytes(base)

def alpha_n(n, a, seed=21):
    r = random.Random(seed)
    return bytes(r.randrange(a) for _ in range(n))

def rand_n(n, seed):
    r = random.Random(seed)
    return bytes(r.randrange(256) for _ in range(n))

def text_n(n):
    pat = b"The quick brown fox jumps over the lazy dog. "
    return (pat * ((n // len(pat)) + 1))[:n]

# diff-hunt: 24 files
w("hunt_textwords_64K.bin", text_words(65536, 7))
w("hunt_textwords_256K.bin", text_words(262144, 8))
w("hunt_code_64K.bin", code_like(65536, 11))
w("hunt_code_256K.bin", code_like(262144, 12))
w("hunt_sparse_256K.bin", sparse_matches(262144, 0.05, 13))
w("hunt_sparse_1M.bin", sparse_matches(1048576, 0.05, 14))
for a in [2, 4, 8, 16, 32, 64, 128, 256]:
    w(f"hunt_alpha{a}_64K.bin", alpha_n(65536, a, 21))
def mixed_seed_n(n, seed):
    r = random.Random(seed)
    randpool = bytes(r.randrange(256) for _ in range(65536))
    out = bytearray()
    i = 0
    while len(out) < n:
        kind = (i // 4096) % 4
        take = min(4096, n - len(out))
        if kind == 0:
            pat = b"The quick brown fox jumps over the lazy dog. "
            out += (pat * ((take // len(pat)) + 1))[:take]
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

for s in [1, 2, 3, 4, 5]:
    w(f"hunt_mixed256K_s{s}.bin", mixed_seed_n(262144, 1000 + s))
# rand/text sweeps 1K..8M
for kb in [1, 4, 16, 64, 256, 1024, 4096, 8192]:
    n = kb * 1024
    w(f"sweepR_{kb}K_rand.bin", rand_n(n, 555))
    w(f"sweepT_{kb}K_text.bin", text_n(n))
print("done")
