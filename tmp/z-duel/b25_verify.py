#!/usr/bin/env python3
"""z-duel b25: ship takes-verify (both rules + isolation)."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes, has_take, ndivs, firstdivs
OP = R + "/tmp/portrepo/oracle_probe"
PB = R + "/tmp/wt-z-duel/port/port_cli"
VDIR = R + "/tmp/z-e09finder/full-ship/vectors/"
HDIR = R + "/tmp/z-e09finder/hold-ship/vectors/"
VOLD = R + "/tmp/verify-v/merged-full/vectors/"
DIVS = {"s03-n16384-alphabet-0xe09.bin": [(13934, 10520, 4)],
        "s04-n100000-alphabet-0xe09.bin": [(15473, 13611, 4), (23647, 22231, 4), (51447, 48628, 4), (96506, 93171, 4)],
        "s07-n65535-alphabet-0xe09.bin": [(2927, 2396, 4), (5664, 4559, 4), (29735, 27629, 4), (39249, 37208, 4), (45609, 44678, 4), (48738, 47456, 4)],
        "s09-n16384-alphabet-0xe09.bin": [(8926, 6769, 5), (11346, 11170, 4)],
        "s12-n65536-alphabet-0xe09.bin": [(11587, 10522, 4), (21064, 20503, 4), (30447, 27861, 4), (52852, 51009, 4)]}
ENVS = {"ship": None, "imm0-only": {"LZMESH_ZDUEL_J4LIT1": "0"}, "j4-only": {"LZMESH_U3_IMM": "3"}}
for nm, env in ENVS.items():
    n = 0; tot = 0
    for name, sites in DIVS.items():
        d = open(VDIR + name, "rb").read()
        t, _ = mb_takes(enc(PB, d, "e09", env))
        for Q, S, ml in sites:
            tot += 1
            if has_take(t, Q, S, ml) is not None:
                n += 1
    print(f"{nm}: divs-healed {n}/{tot}")
# green-hold + residue ndiv (ship env)
for path, tag in [(VOLD + "s06-n65536-alphabet-0xe09.bin", "s06"), (VOLD + "s11-n4097-alphabet-0xe09.bin", "s11"),
                  (VDIR + "s13-n65535-alphabet-0xe09.bin", "s13"), (HDIR + "s18-n65536-alphabet-0xe09.bin", "s18"),
                  (VDIR + "s03-n16384-alphabet-0xe09.bin", "s03"), (VDIR + "s04-n100000-alphabet-0xe09.bin", "s04"),
                  (VDIR + "s07-n65535-alphabet-0xe09.bin", "s07"), (VDIR + "s09-n16384-alphabet-0xe09.bin", "s09"),
                  (VDIR + "s12-n65536-alphabet-0xe09.bin", "s12")]:
    d = open(path, "rb").read()
    ot, _ = mb_takes(enc(OP, d, "e09"))
    st, _ = mb_takes(enc(PB, d, "e09", {"LZMESH_ZDUEL_J4LIT1": "0", "LZMESH_U3_IMM": "3"}))
    zt, _ = mb_takes(enc(PB, d, "e09"))
    print(f"{tag}: stock-ndiv={ndivs(ot,st)} ship-ndiv={ndivs(ot,zt)} ship-fd={firstdivs(ot,zt)}")
    if tag == "s04":
        print(f"   s04-6373 ship-take@6373={[t[:4] for t in zt if t[0]==6373]} stock-take@6373={[t[:4] for t in st if t[0]==6373]}")
print("done")
