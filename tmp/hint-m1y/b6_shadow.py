#!/usr/bin/env python3
"""M1Y b6: holder id for residue lifts + s04 gap scan (stride-1 [Qo-40,Qo)+[So-8,So+20])."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/wt-m2tail-wavex/tmp/m2tail-x")
from mt import enc, mb_takes, has_take, lcp_at
TB = R + "/tmp/wt-y-divexp/port/port_cli"
FDIR = R + "/tmp/verify-x/m8-full/vectors/"
TC4 = {"LZMESH_VEB_TC": "4"}
jobs = [
    ("s03-n16384-alphabet", 13934, 10520, 4, [13933, 10519]),
    ("s09-n16384-alphabet", 8926, 6769, 5, [8925]),
    ("s09-n16384-alphabet", 11346, 11170, 4, [11178, 11179, 11180, 11345]),
]
for inp, Qo, So, Lo, lifts in jobs:
    d = open(f"{FDIR}{inp}-0xe09.bin", "rb").read()
    cb = enc(TB, d, "e09", TC4); ct, _ = mb_takes(cb)
    print(f"===== {inp[:12]} Qo={Qo} So={So} len={Lo}")
    for W in lifts:
        span = [x[:4] for x in ct if x[0] <= W < x[0] + x[2]]
        at = [x[:4] for x in ct if abs(x[0] - W) <= 3][:3]
        age = Qo - W
        print(f"  W={W} age={age} span={span} at={at}")
# s04 gap scan
d = open(FDIR + "s04-n100000-alphabet-0xe09.bin", "rb").read()
Qo, So, Lo = 15473, 13611, 4
print(f"s04 lcp(S13611,Q15473)={lcp_at(d,So,Qo)} lcp(S+1,Qo+1)={lcp_at(d,So+1,Qo+1)} (diagonal check)")
lifts = []
for W in list(range(Qo-40, Qo)) + list(range(So-8, So+20)):
    dd = bytearray(d); dd[W] ^= 0xFF
    if dd[W] == d[W]: dd[W] ^= 0x01
    try: t, _ = mb_takes(enc(TB, bytes(dd), "e09", TC4))
    except Exception: continue
    if has_take(t, Qo, So, Lo) is not None: lifts.append(W)
print(f"s04 gap lifts n={len(lifts)} {lifts}")
cb = enc(TB, d, "e09", TC4); ct, _ = mb_takes(cb)
for W in lifts[:12]:
    span = [x[:4] for x in ct if x[0] <= W < x[0] + x[2]]
    at = [x[:4] for x in ct if abs(x[0] - W) <= 3][:3]
    print(f"  W={W} age={Qo-W} span={span} at={at}")
print("done")
