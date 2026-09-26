#!/usr/bin/env python3
"""M1X x2b: s07big-550 takes-frame re-bed (frame-unmapped V).
atlas@942, lcp(550,942), port KO@550 on #78, oracle KO@550 position-diff."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/m0")
from m0_common import oenc, enc, all_takes, lcp
BASE = [R + "/tmp/wt-m1x-base/port/port_cli", "enc", "e09"]
V = open(R + "/tmp/verify-w/m7-full/vectors/s07-n65535-alphabet-0xe09.bin", "rb").read()
ot = all_takes(oenc(V, "e09"), "O")
bt = all_takes(enc(BASE, V), "B")
print(f"lcp(550,942)={lcp(V, 550, 942)} lcp(288,942)={lcp(V, 288, 942)}")
cands = []
for s in range(0, 942):
    L = lcp(V, s, 942)
    if L >= 2:
        cands.append((L, 942 - s, s))
cands.sort(reverse=True)
print(f"atlas@942 (len>=2): {cands[:10]}")
print(f"o#78: {ot[78]} b#78: {bt[78]}")
def ko_vec(V, i):
    d = bytearray(V); d[i] ^= 0xFF; return bytes(d)
# port KO@550: does #78 change?
kbt = all_takes(enc(BASE, ko_vec(V, 550)), "K")
print(f"port KO@550 #78: {kbt[78]} (was {bt[78]}) same={kbt[78] == bt[78]}")
# port KO@288: control
kbt2 = all_takes(enc(BASE, ko_vec(V, 288)), "K")
print(f"port KO@288 #78: {kbt2[78]} (was {bt[78]}) same={kbt2[78] == bt[78]}")
# oracle KO@550: position-shape diff (first 6)
kot = all_takes(oenc(ko_vec(V, 550), "e09"), "K")
def poskey(t):
    return (t[0], t[1], t[2], t[3])
oset = set(map(poskey, ot))
shown = 0
for j, t in enumerate(kot):
    if poskey(t) not in oset and shown < 6:
        print(f"  KO-oracle extra t{j}: m={t[0]} run={t[1]} len={t[2]} d={t[3]} Q={t[0]+t[1]} S={t[0]+t[1]-t[3]}")
        shown += 1
kset = set(map(poskey, kot))
shown = 0
for j, t in enumerate(ot):
    if poskey(t) not in kset and shown < 6:
        print(f"  KO-oracle lost o#{j}: m={t[0]} run={t[1]} len={t[2]} d={t[3]} Q={t[0]+t[1]} S={t[0]+t[1]-t[3]}")
        shown += 1
# where is the earliest index-div under KO@550?
for j, (a, b) in enumerate(zip(ot, kot)):
    if a != b:
        print(f"  first index-div @{j}: o={a} k={b}")
        break
