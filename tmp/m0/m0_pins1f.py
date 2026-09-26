#!/usr/bin/env python3
"""M0 pins-1f: n=183 onset + d232 context. pins-2a: s06 takes t80..t86."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
from m0_common import *
data = open(f"{VDIR}/s11-n257-sparse-0xe09.bin", "rb").read()
print(f"d226={data[226:236].hex()} d232={data[232:240].hex()} d130={data[130:134].hex()}")
for n in [182,183,184]:
    d2 = data[:n]
    o2 = oenc(d2); p2 = penc(d2)
    print(f"n={n} {'IDENT' if o2==p2 else 'DIV'} olen={len(o2)} plen={len(p2)}")
    To = all_takes(o2)
    co = [t for t in To if t[0] <= 174 < t[0]+t[1]+t[2]]
    print(f"  ot174={co}")
print("== s06-n65536 e09 takes around 355-372")
d6 = open(f"{VDIR}/s06-n65536-alphabet-0xe09.bin", "rb").read()
o6 = oenc(d6); p6 = penc(d6)
print(f"o len={len(o6)} sha={sha8(o6)} p len={len(p6)} sha={sha8(p6)}")
To = all_takes(o6, "s06o"); Tp = all_takes(p6, "s06p")
print(f"ntakes o={len(To)} p={len(Tp)}")
for i, t in enumerate(To):
    m, run, ml, d, nw = t
    if 300 <= m <= 420:
        print(f"  Ot{i}: m={m} run={run} len={ml} d={d} src={m+run-d} new={nw}")
for i, t in enumerate(Tp):
    m, run, ml, d, nw = t
    if 300 <= m <= 420:
        print(f"  Pt{i}: m={m} run={run} len={ml} d={d} src={m+run-d} new={nw}")
print(f"d355={d6[355:362].hex()} d362={d6[362:369].hex()} d372={d6[372:379].hex()}")
print(f"lcp(355,372)={lcp(d6,355,372)} lcp(362,372)={lcp(d6,362,372)}")
