#!/usr/bin/env python3
"""M1Y b3: holdout twins takes pricing + TC4-knob verify on y-divexp trial binary."""
import sys, hashlib
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/wt-m2tail-wavex/tmp/m2tail-x")
from mt import enc, mb_takes, ndivs, firstdivs
OP = R + "/tmp/portrepo/oracle_probe"
TB = R + "/tmp/wt-y-divexp/port/port_cli"
HDIR = R + "/tmp/verify-x/m8-hold/vectors/"
FDIR = R + "/tmp/verify-x/m8-full/vectors/"
STOCK = {"LZMESH_WC_TC2N": "0"}
TC4 = {"LZMESH_VEB_TC": "4"}
def sha8(b): return hashlib.sha256(b).hexdigest()[:16]

for vname in ("s17-n65537-alphabet-0xe09.bin", "s18-n65536-alphabet-0xe09.bin"):
    d = open(HDIR + vname, "rb").read()
    ob = enc(OP, d, "e09")
    sb = enc(TB, d, "e09", STOCK)
    tb = enc(TB, d, "e09", None)
    ot, _ = mb_takes(ob); st, _ = mb_takes(sb); tt, _ = mb_takes(tb)
    print(f"{vname[:12]} o={len(ob)} s={len(sb)} t={len(tb)} sg={abs(len(ob)-len(sb))} tg={abs(len(ob)-len(tb))} "
          f"sdiv={ndivs(ot,st)} tdiv={ndivs(ot,tt)} sfd={firstdivs(ot,st)} tfd={firstdivs(ot,tt)}")
# TC4 knob verify: s07 + s11 IDENT?
for vname in ("s07-n4095-alphabet-0xe09.bin", "s11-n4097-alphabet-0xe09.bin"):
    d = open(FDIR + vname, "rb").read()
    ob = enc(OP, d, "e09")
    cb = enc(TB, d, "e09", TC4)
    ot, _ = mb_takes(ob); ct, _ = mb_takes(cb)
    print(f"{vname[:12]} TC4: o={len(ob)} c4={len(cb)} gap={abs(len(ob)-len(cb))} c4div={ndivs(ot,ct)} "
          f"c4fd={firstdivs(ot,ct)} sha-ident={sha8(cb)==sha8(ob)}")
print("done")
