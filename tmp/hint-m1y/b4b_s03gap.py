#!/usr/bin/env python3
"""M1Y b4b: s03#3215 gap-close stride-1 scans [Qo-40,Qo)+[So-8,So+20] + lcp confirm."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/wt-m2tail-wavex/tmp/m2tail-x")
from mt import enc, mb_takes, has_take, lcp_at
TB = R + "/tmp/wt-y-divexp/port/port_cli"
FDIR = R + "/tmp/verify-x/m8-full/vectors/"
TC4 = {"LZMESH_VEB_TC": "4"}
d = open(FDIR + "s03-n16384-alphabet-0xe09.bin", "rb").read()
Qo, So, Lo = 13934, 10520, 4
print(f"lcp(S10520,Q13934)={lcp_at(d,So,Qo)} lcp(S,Qo+1)={lcp_at(d,So,Qo+1)} (atlas back2000 missed dist3414)")
lifts = []
for W in list(range(Qo-40, Qo)) + list(range(So-8, So+20)):
    dd = bytearray(d); dd[W] ^= 0xFF
    if dd[W] == d[W]: dd[W] ^= 0x01
    try: t, _ = mb_takes(enc(TB, bytes(dd), "e09", TC4))
    except Exception: continue
    if has_take(t, Qo, So, Lo) is not None: lifts.append(W)
print(f"s03 stride-1 gap scan lifts n={len(lifts)} {lifts}")
# duel-fallback probe: kill port's (13935,1,3,3414) Q+1 competitor -> o-shape?
dd = bytearray(d); dd[13935] ^= 0xFF
t, _ = mb_takes(enc(TB, bytes(dd), "e09", TC4))
print(f"KO@Qp13935 -> o-shape={has_take(t,Qo,So,Lo) is not None}")
print("done")
