#!/usr/bin/env python3
"""z-duel b18: port-diagonal sites x oracle-take@Q (takes-only, 7 cells)."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes
OP = R + "/tmp/portrepo/oracle_probe"
PB = R + "/tmp/wt-z-duel/port/port_cli"
VDIR = R + "/tmp/z-e09finder/full-ship/vectors/"
VOLD = R + "/tmp/verify-v/merged-full/vectors/"
CELLS = [(VDIR + "s03-n16384-alphabet-0xe09.bin", "s03"), (VDIR + "s04-n100000-alphabet-0xe09.bin", "s04"),
         (VDIR + "s07-n65535-alphabet-0xe09.bin", "s07"), (VDIR + "s09-n16384-alphabet-0xe09.bin", "s09"),
         (VDIR + "s12-n65536-alphabet-0xe09.bin", "s12"), (VOLD + "s06-n65536-alphabet-0xe09.bin", "s06"),
         (VOLD + "s11-n4097-alphabet-0xe09.bin", "s11")]
for path, tag in CELLS:
    d = open(path, "rb").read()
    To, _ = mb_takes(enc(OP, d, "e09"))
    Tp, _ = mb_takes(enc(PB, d, "e09"))
    pmap = {t[0]: t for t in Tp}
    omap = {t[0]: t for t in To}
    nDiag = 0; oTake = 0; oTake4 = 0; ex = []
    for Q, p1 in pmap.items():
        if Q - 1 < 0:
            continue
        # port diagonal candidate: port None@(Q-1)?? no: diag = take@Q with run1 len3, port None@Q-1
        if p1[1] == 1 and p1[2] == 3 and (Q - 1) not in pmap:
            nDiag += 1
            ot = omap.get(Q - 1)
            if ot is not None:
                oTake += 1
                if ot[2] == 4 and ot[1] == 0:
                    oTake4 += 1
            elif len(ex) < 8:
                ex.append(Q - 1)
    print(f"{tag}: port-diag-sites={nDiag} oracle-take@Q={oTake} oracle-len4run0@Q={oTake4} nolift-ex={ex}")
print("done")
