#!/usr/bin/env python3
"""gen_corpus.py — own two-family corpus, no sibling source read.
FamA mirrors IDXHIST categories (degenerate, runs, periodic 3/4/8/16/64,
alpha 2/4/16/256, planted DxL, bigD, sels). FamB = second family
(periods 5/7/12/32, alphas 3/8/32/128, new seeds/sizes).
Out: corpA/ corpB/ dirs + manifestA.txt manifestB.txt (sel_hex path)
+ sel1M_A/ sel1M_B/ (1M planted per sel 0/1/5/9) + manifests.
Deterministic (fixed seeds)."""
import os, random, sys

OUT = os.path.dirname(os.path.abspath(__file__))
CA = os.path.join(OUT, "corpA"); CB = os.path.join(OUT, "corpB")
SA = os.path.join(OUT, "sel1M_A"); SB = os.path.join(OUT, "sel1M_B")
for d in (CA, CB, SA, SB): os.makedirs(d, exist_ok=True)

def w(path, data: bytes):
    open(path, "wb").write(data); return path

def periodic(period: int, n: int, seed=0):
    r = random.Random(seed)
    pat = bytes(r.randrange(256) for _ in range(period))
    return (pat * ((n // period) + 1))[:n]

def alpha(sz: int, n: int, seed=0):
    r = random.Random(seed)
    vals = [r.randrange(256) for _ in range(sz)]
    # ensure distinct when sz<=256
    if sz <= 256: vals = random.Random(1234).sample(range(256), sz)
    return bytes(r.choice(vals) for _ in range(n))

def planted(dist: int, ln: int, total=65536, seed=0):
    r = random.Random(seed)
    base = bytearray(r.randrange(256) for _ in range(total))
    # plant: copy ln bytes from pos p to pos p+dist
    p = 1000
    if p + dist + ln < total:
        base[p+dist:p+dist+ln] = base[p:p+ln]
    return bytes(base)

casesA = []  # (sel, name, bytes)
# degenerate
casesA += [(0xE05, "deg_empty", b""), (0xE05, "deg_1A", b"A"),
  (0xE05, "deg_2AB", b"AB"), (0xE05, "deg_3", b"ABC"),
  (0xE05, "deg_21A", b"A"*21), (0xE05, "deg_22A", b"A"*22)]
# runs
for n in (64, 1000, 16384, 65536):
    casesA.append((0xE05, f"run_A_{n}", b"A"*n))
    casesA.append((0xE05, f"run_00_{n}", b"\x00"*n))
# periodic FamA
for per in (3, 4, 8, 16, 64):
    for n in (1000, 16384):
        casesA.append((0xE05, f"per{per}_{n}", periodic(per, n, seed=per)))
# alpha FamA
for az in (2, 4, 16, 256):
    for n in (4096, 32768):
        casesA.append((0xE05, f"alpha{az}_{n}", alpha(az, n, seed=az)))
# planted DxL grid FamA: 8 dists x 5 lens = 40
for D in (1, 8, 64, 512, 4096, 32768, 131072, 262144):
    for L in (9, 16, 64, 256, 1024):
        casesA.append((0xE05, f"plant_D{D}_L{L}", planted(D, L)))
# bigD
for D in (262144, 1048576, 4194304, 16777216):
    n = min(D + 8192, 16777216 + 8192)
    # cap memory: for 16M plant use 16M+8K (~16MB) ok
    casesA.append((0xE05, f"bigD_{D}", planted(D, 512, total=n, seed=7)))
# sel sweep on same payload
pay = periodic(16, 32768, seed=99)
for sel in (0xE00, 0xE01, 0xE05, 0xE09):
    casesA.append((sel, f"sweep_{sel:X}", pay))

casesB = []
casesB += [(0xE05, "deg_empty", b""), (0xE05, "deg_1Z", b"Z"),
  (0xE05, "deg_5", b"HELLO"), (0xE05, "deg_21B", b"B"*21),
  (0xE05, "deg_23C", b"C"*23)]
for n in (128, 2048, 32768, 131072):
    casesB.append((0xE05, f"run_X_{n}", b"X"*n))
    casesB.append((0xE05, f"run_FF_{n}", b"\xff"*n))
for per in (5, 7, 12, 32):
    for n in (2000, 24576):
        casesB.append((0xE05, f"per{per}_{n}", periodic(per, n, seed=per+100)))
for az in (3, 8, 32, 128):
    for n in (8192, 49152):
        casesB.append((0xE05, f"alpha{az}_{n}", alpha(az, n, seed=az+200)))
for D in (3, 24, 200, 1500, 9000, 50000, 200000, 600000):
    for L in (10, 40, 200, 800, 3000):
        casesB.append((0xE05, f"plant_D{D}_L{L}", planted(D, L, seed=11)))
for D in (131072, 524288, 2097152, 8388608):
    n = min(D + 8192, 9000000)
    casesB.append((0xE05, f"bigD_{D}", planted(D, 700, total=n, seed=13)))
pay2 = periodic(12, 49152, seed=77)
for sel in (0xE00, 0xE01, 0xE05, 0xE09):
    casesB.append((sel, f"sweep_{sel:X}", pay2))

def emit(cases, d, man):
    lines = []
    for sel, name, data in cases:
        p = w(os.path.join(d, name + ".bin"), data)
        lines.append(f"{sel:#x} {p}\n")
    open(man, "w").write("".join(lines))
    return len(lines)

nA = emit(casesA, CA, os.path.join(OUT, "manifestA.txt"))
nB = emit(casesB, CB, os.path.join(OUT, "manifestB.txt"))

# 1M per-selector planted (distinct plants per family)
def sel1M(seed):
    r = random.Random(seed)
    total = 1048576
    base = bytearray(r.randrange(256) for _ in range(total))
    # plant several matches to ensure parser activity
    for p, D, L in ((5000, 8000, 500), (200000, 60000, 1200), (600000, 300000, 2000)):
        base[p+D:p+D+L] = base[p:p+L]
    return bytes(base)

for sel in (0xE00, 0xE01, 0xE05, 0xE09):
    w(os.path.join(SA, f"sel_{sel:X}.bin"), sel1M(sel))
    w(os.path.join(SB, f"sel_{sel:X}.bin"), sel1M(sel+5000))
ma = "".join(f"{s:#x} {os.path.join(SA, f'sel_{s:X}.bin')}\n" for s in (0xE00,0xE01,0xE05,0xE09))
mb = "".join(f"{s:#x} {os.path.join(SB, f'sel_{s:X}.bin')}\n" for s in (0xE00,0xE01,0xE05,0xE09))
open(os.path.join(OUT, "manifest_selA.txt"), "w").write(ma)
open(os.path.join(OUT, "manifest_selB.txt"), "w").write(mb)
print(f"famA={nA} famB={nB} selA=4 selB=4")
