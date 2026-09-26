#!/usr/bin/env python3
"""M0 pins-1c: 5b-head census + KO-evictor sweep (port flip to 72-read?)."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
from m0_common import *
data = open(f"{VDIR}/s11-n257-sparse-0xe09.bin", "rb").read()
pos5b = [i for i in range(len(data)) if data[i] == 0x5b]
print(f"5b count={len(pos5b)}: {pos5b}")
for i in pos5b:
    print(f"  [{i}] head={data[i:i+6].hex()} lcp(i,174)={lcp(data,i,174) if i<174 else '-'}")
# KO sweep: mutate each 5b-head in (72,174) + a few controls, check port t@174
print("== KO sweep (port take covering 174)")
for i in pos5b:
    if i <= 72 or i >= 174: continue
    d2 = bytearray(data); d2[i] = 0xa4; d2 = bytes(d2)
    p2 = penc(d2)
    Tp = all_takes(p2)
    cov = [t for t in Tp if t[0] <= 174 < t[0]+t[1]+t[2]]
    s = ""
    if cov:
        m, run, ml, d, nw = cov[0]
        s = f"m={m} run={run} len={ml} d={d} src={m+run-d} new={nw}"
    print(f"KO[{i}] plen={len(p2)} pt174={s}")
