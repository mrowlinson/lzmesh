#!/usr/bin/env python3
"""M1X x4: Y-KO takes-dependence + 550 frame note + s07big#354 + s09#229 shapes."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/m0")
from m0_common import oenc, enc, all_takes, lcp
BASE = [R + "/tmp/wt-m1x-base/port/port_cli", "enc", "e09"]
TRIAL = [R + "/tmp/wt-x-tc2rework/port/port_cli", "enc", "e09"]
VDIR = R + "/tmp/verify-w/m7-full/vectors"
RVDIR = R + "/tmp/byteexact/rescore-t/vectors"

def ko_vec(V, i):
    d = bytearray(V); d[i] ^= 0xFF; return bytes(d)

def poskey(t):
    return (t[0], t[1], t[2], t[3])

print("== Y-KO takes-dependence (oracle) ==")
for fn, vd, W in [("s08-n1025-alphabet-0xe09.bin", RVDIR, 329),
                  ("s13-n65535-alphabet-0xe09.bin", VDIR, 689),
                  ("s03-n16384-alphabet-0xe09.bin", VDIR, 1459)]:
    V = open(f"{vd}/{fn}", "rb").read()
    ot = all_takes(oenc(V, "e09"), "O")
    kot = all_takes(oenc(ko_vec(V, W), "e09"), "K")
    oset, kset = set(map(poskey, ot)), set(map(poskey, kot))
    lost = [(j, t) for j, t in enumerate(ot) if poskey(t) not in kset]
    print(f"  {fn.split('-0x')[0]} KO@{W}: nt {len(ot)}->{len(kot)} lost={len(lost)} "
          f"first-lost={[ (j, (t[0],t[1],t[2],t[3],t[0]+t[1]-t[3])) for j, t in lost[:3]]}")

print("== 550 frame note ==")
V = open(f"{VDIR}/s07-n65535-alphabet-0xe09.bin", "rb").read()
print(f"  lcp(549,942)={lcp(V, 549, 942)} lcp(549,941)={lcp(V, 549, 941)} lcp(550,941)={lcp(V, 550, 941)}")

print("== s07big takes #354 region (base-vs-trial first-div) ==")
ot = all_takes(oenc(V, "e09"), "O")
bt = all_takes(enc(BASE, V), "B")
tt = all_takes(enc(TRIAL, V), "T")
for j in range(352, 358):
    print(f"  #{j} o={ot[j] if j < len(ot) else 'SHORT'} b={bt[j] if j < len(bt) else 'SHORT'} "
          f"t={tt[j] if j < len(tt) else 'SHORT'}")

print("== s09 #229 heal + #381 tail ==")
V9 = open(f"{VDIR}/s09-n16384-alphabet-0xe09.bin", "rb").read()
o9 = all_takes(oenc(V9, "e09"), "O")
b9 = all_takes(enc(BASE, V9), "B")
t9 = all_takes(enc(TRIAL, V9), "T")
for j in (229, 230, 381):
    print(f"  #{j} o={o9[j]} b={b9[j]} t={t9[j]}")
