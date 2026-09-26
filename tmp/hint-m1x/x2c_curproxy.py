#!/usr/bin/env python3
"""M1X x2c: cur serve-deadness + covering-take proxy table.
V-lit curs 110/155/550?/563, V-match curs 228/919/1576, Y curs 209/361/564."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/m0")
from m0_common import oenc, enc, all_takes, lcp
BASE = [R + "/tmp/wt-m1x-base/port/port_cli", "enc", "e09"]
VDIR = R + "/tmp/verify-w/m7-full/vectors"
RVDIR = R + "/tmp/byteexact/rescore-t/vectors"
CASES = [
    ("Vlit", "s04-n100000-alphabet-0xe09.bin", VDIR, 257, 110),
    ("Vlit", "s03-n16384-alphabet-0xe09.bin", VDIR, 632, 155),
    ("Vlit", "s07-n4095-alphabet-0xe09.bin", VDIR, 1193, 563),
    ("Vmat", "s07-n4095-alphabet-0xe09.bin", VDIR, 269, 228),
    ("Vmat", "s12-n65536-alphabet-0xe09.bin", VDIR, 1020, 919),
    ("Vmat", "s13-n65535-alphabet-0xe09.bin", VDIR, 1655, 1576),
    ("Y", "s08-n1025-alphabet-0xe09.bin", RVDIR, 329, 209),
    ("Y", "s13-n65535-alphabet-0xe09.bin", VDIR, 689, 361),
    ("Y", "s03-n16384-alphabet-0xe09.bin", VDIR, 1459, 564),
]
for cls, fn, vd, W, CUR in CASES:
    V = open(f"{vd}/{fn}", "rb").read()
    ot = all_takes(oenc(V, "e09"), "O")
    bt = all_takes(enc(BASE, V), "B")
    so = [(j, t) for j, t in enumerate(ot) if t[0] + t[1] - t[3] == CUR]
    sb = [(j, t) for j, t in enumerate(bt) if t[0] + t[1] - t[3] == CUR]
    # covering oracle take at CUR
    cov = [(j, t) for j, t in enumerate(ot) if t[0] <= CUR < t[0] + t[1] + t[2]]
    cstr = ""
    if cov:
        j, (m, run, ml, d, nw) = cov[0]
        part = "LIT" if CUR < m + run else "MATCH"
        cstr = f"cov#{j}(m{m}r{run}l{ml}d{d})@{CUR - m}{part}"
    else:
        cstr = "covNONE"
    # W-serve counts
    wo = sum(1 for t in ot if t[0] + t[1] - t[3] == W)
    wb = sum(1 for t in bt if t[0] + t[1] - t[3] == W)
    print(f"{cls:4s} {fn.split('-0x')[0]:22s} W{W}: oW={wo} bW={wb} | cur{CUR}: oS={len(so)} bS={len(sb)} {cstr}")
    for j, t in so[:2]:
        print(f"      o-serve-cur t{j}: m={t[0]} run={t[1]} len={t[2]} d={t[3]} Q={t[0]+t[1]}")
