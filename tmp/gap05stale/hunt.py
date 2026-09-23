#!/usr/bin/env python3
"""hunt: (lastL=8,k>=6),(7,4) fill + distc0 level split. Own harness."""
import sys, collections
sys.path.insert(0, '.')
from probe import enc_bytes, dec_bytes, walk, parse_comp, analyze_block, GENS

print("== hunt (8,6/7),(7,4) ==")
found = []
nlane = 0
for corp in ["TEXT", "MIX"]:
    for seed in range(6, 41):
        data = GENS[corp](60000, seed)
        e = enc_bytes(data, 0xE00)
        r, d = dec_bytes(e, 60000, 0xE00)
        if not (r == 60000 and d == data): continue
        blocks, ok, _ = walk(e)
        if not ok: continue
        for bi, b in enumerate(blocks):
            if b["tag"] != 1: continue
            pb = parse_comp(e, b)
            ab = analyze_block(e, pb)
            if ab["decode"] != "ok": continue
            lastL = ab["snaps"]["lastL"]
            for ld in ab["lanes_detail"]:
                if ld["L"] == 0 or ld["k"] == 0: continue
                nlane += 1
                ll, k = lastL[ld["lane"]], ld["k"]
                if (ll == 8 and k >= 6) or (ll == 7 and k == 4):
                    hi = ld["pad"] >> 1
                    found.append((corp, seed, bi, ld["lane"], ll, k, ld["final"],
                                  ld["pad"], "B" if hi else "CLEAN"))
print(f"lanes scanned={nlane} target-cells found={len(found)}")
for f in found: print("  HUNT:", f)

print("== distc=0 level split (micro-style N=2000, periods) ==")
import random
def gen_per(n, seed, period):
    base = bytes([(0x41 + (i % period)) for i in range(n)])
    b = bytearray(base)
    rng = random.Random(seed * 131 + period)
    for _ in range(max(1, n // 997)):
        pos = rng.randrange(n)
        b[pos] = rng.randrange(256)
    return bytes(b)
sp = collections.Counter()
for period in [2, 4, 8, 16]:
    for seed in [1, 2]:
        for alg, lv in [(0xE00, "L00"), (0xE01, "L01"), (0xE05, "L05"), (0xE09, "L09")]:
            data = gen_per(2000, seed, period)
            e = enc_bytes(data, alg)
            if not e: continue
            rr, dd = dec_bytes(e, 2000, alg)
            if not (rr == 2000 and dd == data): continue
            blocks, okk, _ = walk(e)
            if not okk: continue
            for b in blocks:
                if b["tag"] != 1: continue
                pb = parse_comp(e, b)
                ab = analyze_block(e, pb)
                if ab["decode"] != "ok": continue
                for ld in ab["lanes_detail"]:
                    if ld["L"] == 0 or ld["k"] == 0: continue
                    hi = ld["pad"] >> 1
                    sp[(lv, pb["distc"] == 0, hi != 0)] += 1
print("(level,distc0,hiNonzero)->n:", sorted(sp.items()))
