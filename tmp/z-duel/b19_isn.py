#!/usr/bin/env python3
"""z-duel b19: port isn at TW/diag + preceding-take shapes (takes-only)."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes
from collections import Counter
OP = R + "/tmp/portrepo/oracle_probe"
PB = R + "/tmp/wt-z-duel/port/port_cli"
VDIR = R + "/tmp/z-e09finder/full-ship/vectors/"
DIVS = {"s03": [(13934, 10520)], "s04": [(15473, 13611), (23647, 22231), (51447, 48628), (96506, 93171)],
        "s07": [(2927, 2396), (5664, 4559), (29735, 27629), (39249, 37208), (45609, 44678), (48738, 47456)],
        "s09": [(11346, 11170)], "s12": [(11587, 10522), (21064, 20503), (30447, 27861), (52852, 51009)]}
FN = {"s03": "s03-n16384-alphabet-0xe09.bin", "s04": "s04-n100000-alphabet-0xe09.bin", "s07": "s07-n65535-alphabet-0xe09.bin",
      "s09": "s09-n16384-alphabet-0xe09.bin", "s12": "s12-n65536-alphabet-0xe09.bin"}
for tag, sites in DIVS.items():
    d = open(VDIR + FN[tag], "rb").read()
    Tp, _ = mb_takes(enc(PB, d, "e09"))
    pmap = {t[0]: t for t in Tp}
    for Q, S in sites:
        i = next(k for k, t in enumerate(Tp) if t[0] >= Q)
        pre = Tp[i - 1] if i > 0 else None
        at1 = pmap.get(Q + 1)
        print(f"{tag} Q{Q}: pre={pre[:6] if pre else None} diag@Q+1={at1[:6] if at1 else None}")
print("done")
