#!/usr/bin/env python3
"""M1X x1: takes first-div table (oracle vs base vs trial) for 8 EVO e09 cells.
Also self-checks takes-coord convention (1-based cpos vs 0-based)."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/m0")
from m0_common import oenc, enc, all_takes, lcp
BASE = [R + "/tmp/wt-m1x-base/port/port_cli", "enc", "e09"]
TRIAL = [R + "/tmp/wt-x-tc2rework/port/port_cli", "enc", "e09"]
VDIR = R + "/tmp/verify-w/m7-full/vectors"
CELLS = ["s03-n16384", "s04-n100000", "s07-n4095", "s07-n65535",
         "s09-n16384", "s11-n4097", "s12-n65536", "s13-n65535"]

def fd(a, b):
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return i
    return min(len(a), len(b)) if len(a) != len(b) else None

for c in CELLS:
    V = open(f"{VDIR}/{c}-alphabet-0xe09.bin", "rb").read()
    ot = all_takes(oenc(V, "e09"), "O")
    bt = all_takes(enc(BASE, V), "B")
    tt = all_takes(enc(TRIAL, V), "T")
    # convention check on oracle takes: which frame gives lcp>=ml at 20 sample takes
    c1 = c0 = tot = 0
    for (m, run, ml, d, nw) in ot[::max(1, len(ot)//20)][:20]:
        tot += 1
        if m - 1 + run + ml <= len(V) and lcp(V, m - 1 + run - d, m - 1 + run) >= ml:
            c1 += 1
        if m + run + ml <= len(V) and lcp(V, m + run - d, m + run) >= ml:
            c0 += 1
    f_ob, f_ot, f_bt = fd(ot, bt), fd(ot, tt), fd(bt, tt)
    print(f"{c}: nt o/b/t={len(ot)}/{len(bt)}/{len(tt)} conv1={c1}/{tot} conv0={c0}/{tot} "
          f"fd(o,b)={f_ob} fd(o,t)={f_ot} fd(b,t)={f_bt}")
    for tag, i in (("o,b", f_ob), ("o,t", f_ot)):
        if i is not None:
            for nm, t in (("o", ot), ("b", bt), ("t", tt)):
                if i < len(t):
                    m, run, ml, d, nw = t[i]
                    print(f"    {tag}#{i} {nm}: m={m} run={run} len={ml} d={d} src={m+run-d} new={nw}")
                else:
                    print(f"    {tag}#{i} {nm}: SHORT")
