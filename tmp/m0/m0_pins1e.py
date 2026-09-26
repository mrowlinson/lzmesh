#!/usr/bin/env python3
"""M0 pins-1e: run-length ladder KO at j in [176,232): lcp72=j-174, lcpself=j-176."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
from m0_common import *
data = open(f"{VDIR}/s11-n257-sparse-0xe09.bin", "rb").read()
for j in [176,177,178,179,180,182,184,186,190,200,210,220,230]:
    d2 = bytearray(data); d2[j] = 0xa4; d2 = bytes(d2)
    o2 = oenc(d2); p2 = penc(d2)
    To = all_takes(o2); Tp = all_takes(p2)
    pre_o = [t for t in To if t[0] < 174]; pre_p = [t for t in Tp if t[0] < 174]
    co = [t for t in To if t[0] <= 174 < t[0]+t[1]+t[2]]
    cp = [t for t in Tp if t[0] <= 174 < t[0]+t[1]+t[2]]
    def f(c):
        m, run, ml, d, nw = c[0]
        return f"m{m} r{run} l{ml} d{d} s{m+run-d} n{nw}"
    print(f"j={j} lcp72={lcp(d2,72,174)} lcps={lcp(d2,175,176)} pre{len(pre_o)}/{len(pre_p)} O:{f(co)} P:{f(cp)} {'AGREE' if co==cp else 'div'}")
