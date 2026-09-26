#!/usr/bin/env python3
"""M0 pins-1d: KO sweep W in [73,173] — port flip to 72-read?"""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
from m0_common import *
data = open(f"{VDIR}/s11-n257-sparse-0xe09.bin", "rb").read()
base = penc(data)
print(f"base plen={len(base)}")
nflip = 0
for W in range(73, 174):
    d2 = bytearray(data)
    if d2[W] == 0xa4: continue
    d2[W] = 0xa4; d2 = bytes(d2)
    try:
        p2 = penc(d2)
    except Exception as e:
        print(f"KO[{W}] ENCERR"); continue
    Tp = all_takes(p2)
    cov = [t for t in Tp if t[0] <= 174 < t[0]+t[1]+t[2]]
    if not cov:
        continue
    m, run, ml, d, nw = cov[0]
    src = m+run-d
    # takes before 174 intact? t2 covering [72,174)
    pre = [t for t in Tp if t[0] < 174]
    ok = len(pre) == 3 and pre[2][0] == 72
    flag = "FLIP72" if (src == 72 and m == 174) else ""
    if flag:
        nflip += 1
    if flag or not ok:
        print(f"KO[{W}] plen={len(p2)} pt174=m{m} run{run} len{ml} d{d} src{src} new{nw} pre3={ok} {flag}")
print(f"flips={nflip}")
