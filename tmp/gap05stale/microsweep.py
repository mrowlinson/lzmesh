#!/usr/bin/env python3
"""micro-sweep: small-N period inputs -> small distc boundary + B samples."""
import sys, json, collections
sys.path.insert(0, '.')
from probe import enc_bytes, dec_bytes, walk, parse_comp, analyze_block
import random

def gen_per(n, seed, period):
    base = bytes([(0x41 + (i % period)) for i in range(n)])
    b = bytearray(base)
    rng = random.Random(seed * 131 + period)
    for _ in range(max(1, n // 997)):
        pos = rng.randrange(n)
        b[pos] = rng.randrange(256)
    return bytes(b)

LV = [(0xE00, "L00"), (0xE01, "L01"), (0xE05, "L05"), (0xE09, "L09")]
res = []
bnd_ok = bnd_bad = 0
bnd_detail = collections.Counter()
B = []
for period in [2, 3, 4, 5, 6, 7, 8, 12, 16]:
    for N in [200, 500, 1000, 2000, 5000]:
        for seed in [1, 2]:
            for alg, lv in LV:
                data = gen_per(N, seed, period)
                e = enc_bytes(data, alg)
                if not e: continue
                r, d = dec_bytes(e, N, alg)
                if not (r == N and d == data): continue
                blocks, ok, _ = walk(e)
                if not ok: continue
                for bi, b in enumerate(blocks):
                    if b["tag"] != 1: continue
                    pb = parse_comp(e, b)
                    ab = analyze_block(e, pb)
                    if ab["decode"] != "ok": continue
                    distc = pb["distc"]
                    for ld in ab["lanes_detail"]:
                        if ld["L"] == 0 or ld["k"] == 0: continue
                        assigned = (distc > 8) or (ld["lane"] < distc)
                        bitC = ld["pad"] & 1
                        key = (distc if distc <= 12 else ">12", assigned, bitC == 1)
                        bnd_detail[key] += 1
                        if (bitC == 1) == assigned: bnd_ok += 1
                        else:
                            bnd_bad += 1
                            res.append(("RVIOL", period, N, seed, lv, bi, ld["lane"],
                                        distc, ld["k"], ld["final"], ld["pad"]))
                        hi = ld["pad"] >> 1
                        if hi != 0:
                            B.append((period, N, seed, lv, bi, ld["lane"], distc,
                                      ld["L"], ld["C"], ld["k"], ld["final"], ld["pad"],
                                      tuple(pb["modes"]), pb["tok"], pb["lenc"],
                                      pb["litc"]))
print(f"micro R*: ok={bnd_ok} bad={bnd_bad}")
print("(distc,assigned,bitC)->n:")
for k in sorted(bnd_detail, key=str): print("  ", k, bnd_detail[k])
for x in res[:20]: print("RVIOL:", x)
print(f"B-residual samples: {len(B)}")
lvb = collections.Counter(x[3] for x in B)
print("B by level:", dict(lvb))
padb = collections.Counter(x[11] for x in B)
print("B pad values:", dict(padb))
json.dump(B, open("MICROB.json", "w"))
# distinct small distc coverage
dc = collections.Counter()
for period in [2, 3, 4, 5, 6, 7, 8, 12, 16]:
    for N in [200, 500, 1000, 2000, 5000]:
        for seed in [1, 2]:
            for alg, lv in LV:
                if lv == "L00": continue
                data = gen_per(N, seed, period)
                e = enc_bytes(data, alg)
                if not e: continue
                blocks, ok, _ = walk(e)
                if not ok: continue
                for b in blocks:
                    if b["tag"] == 1:
                        pb = parse_comp(e, b)
                        if pb.get("region_size", 0) > 0:
                            dc[(lv, pb["distc"] if pb["distc"] <= 12 else ">12")] += 1
print("small-distc block coverage (non-L00):", sorted(dc.items()))
