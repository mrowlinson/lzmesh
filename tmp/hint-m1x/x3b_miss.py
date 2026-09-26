#!/usr/bin/env python3
"""M1X x3b: s07 position-set diff (oracle takes trial lacks) + EVO-wide
trial-position-exact census (3216-class signature scan)."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/m0")
from m0_common import oenc, enc, all_takes
BASE = [R + "/tmp/wt-m1x-base/port/port_cli", "enc", "e09"]
TRIAL = [R + "/tmp/wt-x-tc2rework/port/port_cli", "enc", "e09"]
VDIR = R + "/tmp/verify-w/m7-full/vectors"

def poskey(t):
    m, run, ml, d, nw = t
    return (m, run, ml, d)

V = open(f"{VDIR}/s07-n4095-alphabet-0xe09.bin", "rb").read()
ot = all_takes(oenc(V, "e09"), "O")
tt = all_takes(enc(TRIAL, V), "T")
bt = all_takes(enc(BASE, V), "B")
tset, bset = set(map(poskey, tt)), set(map(poskey, bt))
print("s07 oracle takes MISSING in trial (position-shape):")
miss = 0
for j, t in enumerate(ot):
    if poskey(t) not in tset:
        m, run, ml, d, nw = t
        print(f"  o#{j}: m={m} run={run} len={ml} d={d} Q={m+run} S={m+run-d}")
        miss += 1
print(f"  total missed: {miss}/{len(ot)}; trial extras: {len(tt)-len(ot)+miss}")
print("s07 trial takes MISSING in oracle (overfire/extra shapes):")
tmiss = 0
oset = set(map(poskey, ot))
for j, t in enumerate(tt):
    if poskey(t) not in oset:
        m, run, ml, d, nw = t
        print(f"  t#{j}: m={m} run={run} len={ml} d={d} Q={m+run} S={m+run-d}")
        tmiss += 1
        if tmiss > 8:
            print("  ..."); break
print(f"  total extras: {tmiss}")

print()
print("EVO-wide: trial-vs-oracle position-shape miss/extra counts:")
for c in ["s03-n16384", "s04-n100000", "s07-n65535", "s09-n16384",
          "s11-n4097", "s12-n65536", "s13-n65535"]:
    Vv = open(f"{VDIR}/{c}-alphabet-0xe09.bin", "rb").read()
    oo = all_takes(oenc(Vv, "e09"), "O")
    tr = all_takes(enc(TRIAL, Vv), "T")
    os_, ts_ = set(map(poskey, oo)), set(map(poskey, tr))
    nmiss = sum(1 for t in oo if poskey(t) not in ts_)
    nextra = sum(1 for t in tr if poskey(t) not in os_)
    print(f"  {c}: nt o/t={len(oo)}/{len(tr)} miss={nmiss} extra={nextra}")
