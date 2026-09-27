#!/usr/bin/env python3
"""z-duel b14: drain-mask sweep at 16 diagonal divs + dist-duel."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes, has_take
PB = R + "/tmp/wt-z-duel/port/port_cli"
VDIR = R + "/tmp/z-e09finder/full-ship/vectors/"
DIVS = {"s03-n16384-alphabet-0xe09.bin": [(13934, 10520, 4)],
        "s04-n100000-alphabet-0xe09.bin": [(15473, 13611, 4), (23647, 22231, 4), (51447, 48628, 4), (96506, 93171, 4)],
        "s07-n65535-alphabet-0xe09.bin": [(2927, 2396, 4), (5664, 4559, 4), (29735, 27629, 4), (39249, 37208, 4), (45609, 44678, 4), (48738, 47456, 4)],
        "s09-n16384-alphabet-0xe09.bin": [(8926, 6769, 5), (11346, 11170, 4)],
        "s12-n65536-alphabet-0xe09.bin": [(11587, 10522, 4), (21064, 20503, 4), (30447, 27861, 4), (52852, 51009, 4)]}
for mask in ("7", "6", "5", "3", "4", "2", "1", "0"):
    env = {"LZMESH_ZDUEL_DRAIN": mask}
    res = []
    for name, sites in DIVS.items():
        d = open(VDIR + name, "rb").read()
        t, _ = mb_takes(enc(PB, d, "e09", env))
        for Q, S, ml in sites:
            o = has_take(t, Q, S, ml) is not None
            res.append("O" if o else ".")
    print(f"mask={mask}: {''.join(res)} n={sum(1 for r in res if r=='O')}/17")
print("done")
