#!/usr/bin/env python3
"""z-duel b1: repro TC4-frame duel residue at 9e115089 + serve-from census (Q3-ASK1)."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes, has_take, lcp_at, atlas
OP = R + "/tmp/portrepo/oracle_probe"
PB = R + "/tmp/wt-z-duel/port/port_cli"
VDIR = R + "/tmp/z-e09finder/full-ship/vectors/"

CELLS = ["s09-n16384-alphabet-0xe09.bin", "s03-n16384-alphabet-0xe09.bin",
         "s04-n100000-alphabet-0xe09.bin", "s07-n65535-alphabet-0xe09.bin",
         "s12-n65536-alphabet-0xe09.bin"]
EXPECT = {"s09-n16384-alphabet-0xe09.bin": [(8926, 6769, 5), (11346, 11170, 4)],
          "s03-n16384-alphabet-0xe09.bin": [(13934, 10520, 4)],
          "s04-n100000-alphabet-0xe09.bin": [(15473, 13611, 4)]}

for name in CELLS:
    d = open(VDIR + name, "rb").read()
    ot, _ = mb_takes(enc(OP, d, "e09"))
    pt, _ = mb_takes(enc(PB, d, "e09"))
    fd = [i for i, (a, b) in enumerate(zip(ot, pt)) if a[:4] != b[:4]][:3]
    print(f"== {name} ntakes o{len(ot)}/p{len(pt)} firstdivs {fd}")
    for i in fd[:2]:
        print(f"   o#{i}={ot[i][:4]} p#{i}={pt[i][:4]}")
    for (Q, S, ml) in EXPECT.get(name, []):
        o = has_take(ot, Q, S, ml)
        pall = [t for t in pt if t[0] == Q]
        print(f"   Q{Q}: o-shape={o[:4] if o else None} port@Q={[t[:4] for t in pall]}")
        if pall:
            Sp = pall[0][0] - pall[0][3]
            fo = [t[:4] for t in ot if t[0] - t[3] == Sp]
            fp = [t[:4] for t in pt if t[0] - t[3] == Sp]
            print(f"     serve-from Sp={Sp}: oracle {len(fo)} {fo[:6]} | port {len(fp)} {fp[:6]}")
        fo = [t[:4] for t in ot if t[0] - t[3] == S]
        fp = [t[:4] for t in pt if t[0] - t[3] == S]
        print(f"     serve-from So={S}: oracle {len(fo)} {fo[:6]} | port {len(fp)} {fp[:6]}")
print("done")
