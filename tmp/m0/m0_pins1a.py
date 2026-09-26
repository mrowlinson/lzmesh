#!/usr/bin/env python3
"""M0 pins-1: reproduce + KO-72 + KP-self + boundary + transplant."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
from m0_common import *

data = open(f"{VDIR}/s11-n257-sparse-0xe09.bin", "rb").read()
print(f"n={len(data)} d72={data[72:76].hex()} d174={data[174:178].hex()} d175={data[175:179].hex()}")
print(f"lcp(72,174)={lcp(data,72,174)} lcp(175,176)={lcp(data,175,176)} lcp(72,176)={lcp(data,72,176)}")
o = oenc(data); p = penc(data)
print(f"o len={len(o)} sha={sha8(o)} | p len={len(p)} sha={sha8(p)}")
To, Tp = all_takes(o, "o"), all_takes(p, "p")
print(f"ntakes o={len(To)} p={len(Tp)}"); print("ORACLE:"); show(To); print("PORT:"); show(Tp)

# KO-72: break src head (flip d[72] 0x5b -> 0xa4)
for nm, mut in (("KO72", {72: 0xa4}), ("KO72b", {72: 0xa4, 73: 0xa4}),
                ("KPself175", {175: 0xa4}), ("KPself176", {176: 0xa4}),
                ("KPboth", {175: 0xa4, 176: 0xa4})):
    d2 = bytearray(data)
    for k, v in mut.items(): d2[k] = v
    d2 = bytes(d2)
    o2 = oenc(d2); p2 = penc(d2)
    print(f"== {nm} o_len={len(o2)} p_len={len(p2)} olcp={lcp(d2,72,174)} slcp={lcp(d2,175,176)}")
    print("  O:"); show(all_takes(o2, nm+"o"))
    print("  P:"); show(all_takes(p2, nm+"p"))
