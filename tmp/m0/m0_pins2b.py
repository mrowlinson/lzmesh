#!/usr/bin/env python3
"""M0 pins-2b: s06 tip first-div + s04-n46 MUST-SKIP still IDENT? + s06 KO beds."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
from m0_common import *
d6 = open(f"{VDIR}/s06-n65536-alphabet-0xe09.bin", "rb").read()
o6 = oenc(d6); p6 = penc(d6)
To = all_takes(o6, "s06o"); Tp = all_takes(p6, "s06p")
print(f"s06 tip: olen={len(o6)} plen={len(p6)} nt={len(To)}/{len(Tp)}")
for i, (a, b) in enumerate(zip(To, Tp)):
    if a != b:
        print(f"  first-tdiv t{i}: o={a} p={b}")
        for j in range(i+1, min(i+4, len(To), len(Tp))):
            print(f"  next t{j}: o={To[j]} p={Tp[j]}")
        break
else:
    print("  takes IDENTICAL all" if len(To) == len(Tp) else f"  prefix-ident, lens {len(To)}/{len(Tp)}")
# block structure: first block end both sides
bo = split(o6); bp = split(p6)
print(f"  blocks o={len(bo)} p={len(bp)} o0len={len(bo[0])} p0len={len(bp[0])}")
# MUST-SKIP cell
try:
    d4 = open(f"{VDIR}/s04-n46-alphabet-0xe09.bin", "rb").read()
except FileNotFoundError:
    import glob
    print("  s04n46 vectors:", glob.glob(f"{VDIR}/s04-n46*"))
    d4 = None
if d4 is not None:
    o4 = oenc(d4); p4 = penc(d4)
    print(f"s04-n46: olen={len(o4)} plen={len(p4)} {'IDENT' if o4==p4 else 'DIV'}")
    if o4 != p4:
        T4o = all_takes(o4); T4p = all_takes(p4)
        for i, (a, b) in enumerate(zip(T4o, T4p)):
            if a != b:
                print(f"  tdiv t{i}: o={a} p={b}"); break
