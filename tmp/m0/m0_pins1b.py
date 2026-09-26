#!/usr/bin/env python3
"""M0 pins-1b: KPself-keep72 + prefix boundary 175..200 + transplant."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
from m0_common import *
data = open(f"{VDIR}/s11-n257-sparse-0xe09.bin", "rb").read()

# KPself keeping 72-match: set d[73]=d[175]=0xa4 -> lcp(72,174)=58, lcp(175,176)=0
for nm, mut in (("KPkeep72", {73: 0xa4, 175: 0xa4}),
                ("KPkeep72b", {73: 0xa4, 175: 0xa4, 176: 0xa4}),):
    d2 = bytearray(data)
    for k, v in mut.items(): d2[k] = v
    d2 = bytes(d2)
    print(f"== {nm} lcp72={lcp(d2,72,174)} lcpself={lcp(d2,175,176)}")
    o2 = oenc(d2); p2 = penc(d2)
    print(f"  o_len={len(o2)} p_len={len(p2)}")
    print("  O:"); show(all_takes(o2, nm+"o"))
    print("  P:"); show(all_takes(p2, nm+"p"))

# boundary: prefixes
print("== PREFIX boundary")
for n in [174,175,176,178,180,181,182,184,185,186,188,190,195,200,210,232,257]:
    d2 = data[:n]
    o2 = oenc(d2); p2 = penc(d2)
    To = all_takes(o2); Tp = all_takes(p2)
    div = "IDENT" if o2 == p2 else "DIV"
    # find take covering 174 if present
    co = [t for t in To if t[0] <= 174 < t[0]+t[1]+t[2]]
    cp = [t for t in Tp if t[0] <= 174 < t[0]+t[1]+t[2]]
    print(f"n={n} {div} olen={len(o2)} plen={len(p2)} ot174={co} pt174={cp}")
