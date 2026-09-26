#!/usr/bin/env python3
"""M1X x2: V-lit trio + 1193 vs merge-7 base: W-serve scan, atlas, KO, lift-scan.
Cells: s04-257 s03-632 s07big-550 s07-1193 (V-lit) + Y 329/689/1459 serve census."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/m0")
from m0_common import oenc, enc, all_takes, lcp
BASE = [R + "/tmp/wt-m1x-base/port/port_cli", "enc", "e09"]
VDIR = R + "/tmp/verify-w/m7-full/vectors"
RVDIR = R + "/tmp/byteexact/rescore-t/vectors"

def load(fn, vdir=VDIR):
    return open(f"{vdir}/{fn}", "rb").read()

def takes_covering(takes, q):
    return [(j, t) for j, t in enumerate(takes) if t[0] + t[1] == q and t[2] >= 3]

def atlas(V, q, top=6):
    cands = []
    for s in range(0, q):
        L = lcp(V, s, q)
        if L >= 3:
            cands.append((L, q - s, s))
    cands.sort(reverse=True)
    return cands[:top]

def ko_vec(V, i):
    d = bytearray(V); d[i] ^= 0xFF; return bytes(d)

def serve_scan(takes, w):
    return [(j, t) for j, t in enumerate(takes) if t[0] + t[1] - t[3] == w]

CASES = [
    ("s04-n100000-alphabet-0xe09.bin", 257, 110, None),
    ("s03-n16384-alphabet-0xe09.bin", 632, 155, None),
    ("s07-n65535-alphabet-0xe09.bin", 550, 288, None),
    ("s07-n4095-alphabet-0xe09.bin", 1193, 563, None),
]
for fn, W, CUR, _ in CASES:
    V = load(fn)
    ob, pb = oenc(V, "e09"), enc(BASE, V)
    ot, bt = all_takes(ob, "O"), all_takes(pb, "P")
    print(f"===== {fn} W={W} cur={CUR} =====")
    so = serve_scan(ot, W)[:4]; sb = serve_scan(bt, W)[:4]
    print(f"  oracle serves-from-W: {[(j, t) for j, t in so]}")
    print(f"  base serves-from-W: {[(j, t) for j, t in sb]}")
    co = serve_scan(ot, CUR)[:3]; cb = serve_scan(bt, CUR)[:3]
    print(f"  oracle serves-from-CUR: {len(serve_scan(ot, CUR))} e.g.{[(j, t) for j, t in co]}")
    print(f"  base serves-from-CUR: {len(serve_scan(bt, CUR))} e.g.{[(j, t) for j, t in cb]}")
    if so:
        j, (m, run, ml, d, nw) = so[0]
        Q = m + run
        print(f"  Q={Q} take#{j} (m={m} run={run} len={ml} d={d}) lcp(W,Q)={lcp(V, W, Q)}")
        print(f"  atlas@{Q}: {atlas(V, Q)}")
        # oracle KO@W
        kot = all_takes(oenc(ko_vec(V, W), "e09"), "K")
        cov = takes_covering(kot, Q)
        print(f"  oracle KO@{W}: take@Q: {cov[:2] if cov else 'NONE (lost)'}")
        # base KO@W
        kbt = all_takes(enc(BASE, ko_vec(V, W)), "K")
        covb = takes_covering(kbt, Q)
        basecov = takes_covering(bt, Q)
        print(f"  base KO@{W}: take@Q: {covb[:2] if covb else 'NONE'} (base was {basecov[:2] if basecov else 'NONE'})")
        # base lift-scan [0,Q)
        lifts = []
        for i in range(0, Q):
            try:
                pt = all_takes(enc(BASE, ko_vec(V, i)), "P")
            except Exception:
                continue
            for (jj, t) in takes_covering(pt, Q):
                if t[3] == d:  # oracle-exact dist
                    lifts.append(i)
        print(f"  base lift-scan [0,{Q}): {len(lifts)} exact-lifts: {lifts[:15]}")
    else:
        print(f"  NO oracle take served from W in decoded takes; KO@{W} oracle delta:")
        kot = all_takes(oenc(ko_vec(V, W), "e09"), "K")
        nd = sum(1 for a, b in zip(ot, kot) if a != b) + abs(len(ot) - len(kot))
        print(f"    takes-diff vs base-oracle: {nd} (nt {len(ot)}->{len(kot)})")

print()
print("===== Y serve census (takes-frame) =====")
Y = [("s08-n1025-alphabet-0xe09.bin", 329, 209, RVDIR),
     ("s13-n65535-alphabet-0xe09.bin", 689, 361, VDIR),
     ("s03-n16384-alphabet-0xe09.bin", 1459, 564, VDIR)]
for fn, W, CUR, vd in Y:
    V = load(fn, vd)
    ot = all_takes(oenc(V, "e09"), "O")
    bt = all_takes(enc(BASE, V), "B")
    print(f"  {fn} W={W}: o-serves={len(serve_scan(ot, W))} b-serves={len(serve_scan(bt, W))} "
          f"cur{CUR}: o-serves={len(serve_scan(ot, CUR))} b-serves={len(serve_scan(bt, CUR))}")
    for j, t in serve_scan(ot, W)[:2]:
        print(f"    o-serve-W t{j}: m={t[0]} run={t[1]} len={t[2]} d={t[3]} Q={t[0]+t[1]}")
