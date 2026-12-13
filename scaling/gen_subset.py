#!/usr/bin/env python3
"""Generate census-subset corpus for plen gate (scaling lane)."""
import os, random, shutil, sys

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
WT = "/Volumes/NVME/lzmesh-cleanroom-ws/lane-scratch/scaling/wt/r"

WORDS = [b"the", b"be", b"to", b"of", b"and", b"a", b"in", b"that", b"have",
         b"it", b"for", b"not", b"on", b"with", b"he", b"as", b"you", b"do",
         b"at", b"lzmesh", b"encode", b"decode", b"buffer", b"window"]

def gen_text(size, seed):
    rng = random.Random(seed)
    out = bytearray()
    while len(out) < size:
        out += rng.choice(WORDS)
        r = rng.random()
        out += b"\n" if r < 0.12 else (b". " if r < 0.16 else b" ")
    return bytes(out[:size])

def gen_mixed(size, seed):
    rng = random.Random(seed)
    out = bytearray()
    while len(out) < size:
        p = rng.random()
        if p < 0.35:
            out += gen_text(rng.randint(16, 512), rng.randint(0, 2**30))
        elif p < 0.55:
            out += bytes([rng.choice([0, 0, 0xFF, 0x41])]) * rng.randint(8, 1024)
        elif p < 0.8:
            b = rng.randint(0, 255)
            out += bytes((b + i * 7) & 0xFF for i in range(rng.randint(16, 256)))
        else:
            out += bytes(rng.getrandbits(8) for _ in range(rng.randint(16, 256)))
    return bytes(out[:size])

def w(name, data):
    with open(os.path.join(OUT, name), "wb") as f:
        f.write(data)
    print(name, len(data))

for name in ["text-256k.bin", "mixed-128k.bin", "zeros-64k.bin"]:
    shutil.copy(os.path.join(WT, "port/bench/corpus", name), os.path.join(OUT, name))
    print("copied", name)

w("text-1k.bin", gen_text(1024, 101))
w("text-64k.bin", gen_text(65536, 102))
w("text-1m.bin", gen_text(1 << 20, 103))
w("mixed-1m.bin", gen_mixed(1 << 20, 104))
w("rand-64k.bin", bytes(random.Random(105).getrandbits(8) for _ in range(65536)))
w("rand-1m.bin", bytes(random.Random(106).getrandbits(8) for _ in range(1 << 20)))
rng = random.Random(107)
w("alpha4-256k.bin", bytes(97 + rng.randrange(4) for _ in range(262144)))
rng = random.Random(108)
blk = bytes(rng.getrandbits(8) for _ in range(251))
w("per251-256k.bin", (blk * (262144 // 251 + 1))[:262144])
rng = random.Random(109)
blk = bytes(rng.getrandbits(8) for _ in range(65521))
w("per65521-256k.bin", (blk * 5)[:262144])
w("zeros-1m.bin", bytes(1 << 20))
rng = random.Random(110)
out = bytearray()
while len(out) < 262144:
    out += bytes([rng.randrange(256)]) * rng.randint(1, 300)
w("runs-256k.bin", bytes(out[:262144]))
w("tiledtext-16m.bin", gen_text(16 << 20, 111))
w("text-55.bin", gen_text(55, 112))
w("text-1.bin", b"x")
