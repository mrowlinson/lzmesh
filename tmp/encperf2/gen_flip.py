#!/usr/bin/env python3
"""gen_flip.py — flip-size bisect + content ladders.
Usage: gen_flip.py
- Flip bisect: fx_a64_40K/48K/56K (prefixes of sz_a64_1M), fx_code_1280/1536/1792 (prefixes of sz_code_1M).
- Ladder L0..L9 (64K = 16x4K chunks, round-robin mixes): lad_L0..L9.
- Rand-fraction ladder (64K zeros + f% random-substituted): lad2_F000..F100 (f=0,1,2,5,10,20,40,60,80,100).
"""
import random, os

HERE = os.path.dirname(os.path.abspath(__file__))
IN = f"{HERE}/inputs"
PANGRAM = b"The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! "
PT = bytes((i * 7 + 3) & 0xFF for i in range(64))
TEXT4 = (PANGRAM * (4096 // len(PANGRAM) + 1))[:4096]
PER4 = PT * 64
ZERO4 = bytes(4096)

def rand4(seed):
    r = random.Random(seed)
    return bytes(r.randrange(256) for _ in range(4096))

def mix4(idx):
    k = idx % 4
    if k == 0: return TEXT4
    if k == 1: return ZERO4
    if k == 2: return rand4(9000 + idx)
    return PER4

# --- flip bisect prefixes ---
a64 = open(f"{IN}/sz_a64_1M.bin", "rb").read()
for tag, n in (("40K", 40960), ("48K", 49152), ("56K", 57344)):
    open(f"{IN}/fx_a64_{tag}.bin", "wb").write(a64[:n])
code = open(f"{IN}/sz_code_1M.bin", "rb").read()
for tag, n in (("1280", 1280), ("1536", 1536), ("1792", 1792)):
    open(f"{IN}/fx_code_{tag}.bin", "wb").write(code[:n])
print("flip bisect written")

# --- ladder L0..L9 ---
def chunks(spec):
    """spec: list of 16 ingredient letters Z/T/P/M/R in round-robin order."""
    out = bytearray()
    ri = 0
    for i, c in enumerate(spec):
        if c == "Z": out += ZERO4
        elif c == "T": out += TEXT4
        elif c == "P": out += PER4
        elif c == "M": out += mix4(i); ri += 1
        elif c == "R": out += rand4(9100 + i)
    return bytes(out)

L = {
    "L0": "Z" * 16,
    "L1": "ZZZT" * 4,
    "L2": "ZT" * 8,
    "L3": "T" * 16,
    "L4": "TP" * 8,
    "L5": "P" * 16,
    "L6": "PM" * 8,
    "L7": "MMMMMMMMMMMMMMMM",
    "L8": "MR" * 8,
    "L9": "R" * 16,
}
for tag, spec in L.items():
    open(f"{IN}/lad_{tag}.bin", "wb").write(chunks(spec))
print("ladder L0..L9 written")

# --- rand-fraction ladder ---
base = bytearray(65536)
for f in (0, 1, 2, 5, 10, 20, 40, 60, 80, 100):
    b = bytearray(base)
    n = 65536 * f // 100
    r = random.Random(9200 + f)
    vals = bytes(r.randrange(256) for _ in range(n))
    # stride positions: spread evenly
    if n:
        step = 65536 / n
        for i in range(n):
            b[int(i * step) % 65536] = vals[i]
    open(f"{IN}/lad2_F{f:03d}.bin", "wb").write(bytes(b))
print("ladder2 fractions written")
