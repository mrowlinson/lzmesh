#!/usr/bin/env python3
"""M0 pins-2c: MUST-SKIP pins IDENT + s04-n46 takes + s06 KO-355/KO-362 under LEGA."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/port/tests/battery")
from m0_common import *
import battery
def corpus_input(seed, want_id):
    for iid, data in battery.corpus_for_seed(seed, "full"):
        if iid == want_id: return data
    raise KeyError(want_id)

for seed, iid in [(4,"s04-n46-alphabet"),(2,"s02-n512-textlike"),(14,"s14-n512-textlike"),(0,"s00-n128-alphabet")]:
    d = corpus_input(seed, iid)
    o = oenc(d); p = penc(d)
    print(f"{iid} e09: {'IDENT' if o==p else 'DIV'} olen={len(o)} plen={len(p)}")
d4 = corpus_input(4, "s04-n46-alphabet")
print("== s04-n46 oracle takes:"); show(all_takes(oenc(d4), "s46o"))
print("== s04-n46 port takes:"); show(all_takes(penc(d4), "s46p"))
print(f"d16={d4[16:22].hex()} d20={d4[20:26].hex()} lcp(16,20)={lcp(d4,16,20)}")

# s06 KO beds, both sides + LEGA control
d6 = open(f"{VDIR}/s06-n65536-alphabet-0xe09.bin", "rb").read()
for nm, mut in (("KO355", {355: 0x22}), ("KO362", {362: 0x22})):
    d2 = bytearray(d6)
    for k, v in mut.items(): d2[k] = v
    d2 = bytes(d2)
    o2 = oenc(d2); p2 = penc(d2); pl = penc(d2, extra={"LZMESH_UPINS_LEGA": "1"})
    print(f"== s06 {nm}: olcp355={lcp(d2,355,372)} olcp362={lcp(d2,362,372)}")
    for tag, b in (("O", o2), ("P", p2), ("LEGA", pl)):
        T = all_takes(b)
        cov = [t for t in T if t[0] <= 372 < t[0]+t[1]+t[2]]
        m, run, ml, dd, nw = cov[0]
        print(f"  {tag}: len={len(b)} t372=m{m} r{run} l{ml} d{dd} s{m+run-dd} n{nw}")
