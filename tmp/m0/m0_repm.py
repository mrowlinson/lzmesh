#!/usr/bin/env python3
"""M0 classB: len3-far census + s05 prefixes + transplant + blk takes try."""
import sys, glob
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hint-m2t")
from m0_common import *
from m2t_q7a import h3
# D first (cheap): full-take REP-M scan
print("== D: NEW-read-of-REP-M scan (all e09, coverage-limited)")
for vf in sorted(glob.glob(f"{VDIR}/*-0xe09.bin")):
    iid = vf.split("/")[-1].replace("-0xe09.bin", "")
    d = open(vf, "rb").read()
    To = all_takes(oenc(d), iid)
    repms = {}
    for idx, t in enumerate(To):
        if t[4] == 0: repms.setdefault(t[0], idx)
    hits = []
    for idx, t in enumerate(To):
        m, run, ml, dd, nw = t
        if nw == 1 and (m+run-dd) in repms and repms[m+run-dd] < idx:
            hits.append((m, m+run-dd, ml, dd))
    cov = To[-1][0]+To[-1][1]+To[-1][2] if To else 0
    flag = f" HITS={hits[:6]}" if hits else ""
    print(f"{iid} nt={len(To)} cov={cov}/{len(d)} nhits={len(hits)}{flag}")
