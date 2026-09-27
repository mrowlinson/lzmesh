#!/usr/bin/env python3
"""z-duel b9: takes-frame EVO adjudication for imm0 (3 cells)."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes, firstdivs, ndivs
OP = R + "/tmp/portrepo/oracle_probe"
PB = R + "/tmp/wt-z-duel/port/port_cli"
VDIR = R + "/tmp/z-e09finder/full-ship/vectors/"
for name in ("s07-n65535-alphabet-0xe09.bin", "s09-n16384-alphabet-0xe09.bin", "s12-n65536-alphabet-0xe09.bin"):
    d = open(VDIR + name, "rb").read()
    ot, _ = mb_takes(enc(OP, d, "e09"))
    st, _ = mb_takes(enc(PB, d, "e09"))
    zt, _ = mb_takes(enc(PB, d, "e09", {"LZMESH_U3_IMM": "0"}))
    print(f"{name.split('-')[0]}: sdiv={ndivs(ot,st)} ndiv={ndivs(ot,zt)} stock-fd={firstdivs(ot,st)} imm0-fd={firstdivs(ot,zt)}")
    for i in firstdivs(ot, zt, n=4):
        print(f"   imm0-div#{i} o={ot[i][:4]} z={zt[i][:4]}")
print("done")
