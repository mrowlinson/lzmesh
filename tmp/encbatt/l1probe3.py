#!/usr/bin/env python3
"""R3: L1 probe-identity hunt - h1/h3 alias-status matrix vs oracle take."""
import math, os, random, subprocess

PR = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo"
C1 = 0x995D97CB4C1DB100; C3 = 0x3779B100
M64 = (1 << 64) - 1

def hb(nn, cap=18): return min(cap, math.floor(math.log2(nn + 1)) + 5)
def load(s, o, L): return int.from_bytes(s[o:o + L], "little")
def h1(w, h): return ((w * C1) & M64) >> (64 - h)
def h3(w): return ((w * C3) & 0xFFFFFFFF) >> 20

def period_le8(s):
    for p in range(2, 9):
        if len(s) >= p + 2 and all(s[i] == s[i-p] for i in range(p, len(s))):
            return p
    return 0

def period_9_56(s):
    for p in range(9, 57):
        if len(s) >= p + 2 and all(s[i] == s[i-p] for i in range(p, len(s))):
            return p
    return 0

def rep2(s, q):
    n = len(s)
    if q == 0 or q + 2 > n: return 0
    return s[q] == s[q-1] and s[q+1] == s[q]

def h1_dirty(s, p):
    n = len(s)
    for nn in (n, n - p):
        h = hb(nn); S = h1(load(s, p, 7), h)
        for i in range(p):
            if i + 7 > n: continue
            if i != 0 and h1(load(s, i, 7), h) == S: return True
    return False

def h3_dirty(s, p):
    S = h3(load(s, p, 3) & 0xFFFFFFFF)
    for i in range(p):
        if i + 3 > len(s): continue
        if i != 0 and h3(load(s, i, 3) & 0xFFFFFFFF) == S: return True
    return False

def oracle_l1(data):
    r = subprocess.run([os.path.join(PR, "oracle_probe"), "enc", "e01"],
                       input=data, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, timeout=60)
    return r.stdout

def parse(o):
    if not o or o[0] != 1 or len(o) < 9: return "RAW/other"
    ds = int.from_bytes(o[1:5], "little"); bo = int.from_bytes(o[5:7], "little")
    fo = int.from_bytes(o[7:9], "little")
    if len(o) < fo + 10: return "COMP-short bo=%d fo=%d" % (bo, fo)
    f = o[fo:fo+10]
    modes = int.from_bytes(f[0:2], "little")
    tc = int.from_bytes(f[2:4], "little"); lc = int.from_bytes(f[4:6], "little")
    litc = int.from_bytes(f[6:8], "little"); dc = int.from_bytes(f[8:10], "little")
    return ("COMP bo=%d fo=%d modes=0x%03x tc=%d lc=%d litc=%d dc=%d"
            % (bo, fo, modes, tc, lc, litc, dc))

def main():
    want = {"clean/clean": 2, "dirty/clean": 2, "clean/dirty": 4, "dirty/dirty": 4}
    got = {k: [] for k in want}
    rng = random.Random(1234)
    tried = 0
    while any(len(got[k]) < want[k] for k in want) and tried < 8000:
        tried += 1
        unit = bytes(rng.randrange(256) for _ in range(16))
        s = (unit * 3)[:45]
        if period_le8(s) or period_9_56(s) != 16: continue
        if rep2(s, 16) or rep2(s, 17) or rep2(s, 18): continue
        key = ("dirty" if h1_dirty(s, 16) else "clean") + "/" + \
              ("dirty" if h3_dirty(s, 16) else "clean")
        if len(got[key]) >= want[key]: continue
        o = oracle_l1(s)
        got[key].append((unit.hex(), parse(o)))
    print("tried=%d" % tried)
    for k in ("clean/clean", "dirty/clean", "clean/dirty", "dirty/dirty"):
        print("=== h1/h3 = %s" % k)
        for u, p in got[k]:
            print("  unit=%s\n    oracle: %s" % (u, p))

if __name__ == "__main__":
    main()
