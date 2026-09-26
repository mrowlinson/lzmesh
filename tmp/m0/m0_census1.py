#!/usr/bin/env python3
"""M0 census: oracle NEW-read of REP-take-m across e09 residue + s06 prefix gate."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
from m0_common import *
import glob
cells = sorted(glob.glob(f"{VDIR}/*-0xe09.bin"))
print(f"e09 vectors={len(cells)}")
rows = []
for vf in cells:
    iid = vf.split("/")[-1].replace("-0xe09.bin", "")
    d = open(vf, "rb").read()
    try:
        o = oenc(d); p = penc(d)
    except Exception as e:
        print(f"{iid} ENCERR"); continue
    if o == p: continue
    To = all_takes(o, iid+"o"); Tp = all_takes(p, iid+"p")
    # first take-div
    di = None
    for i, (a, b) in enumerate(zip(To, Tp)):
        if a != b: di = i; break
    if di is None:
        print(f"{iid} BYTES-DIV TAKES-SAME nt={len(To)}"); continue
    m, run, ml, dd, nw = To[di]
    src = m+run-dd
    # is src == an earlier oracle take-m with REP coding?
    repms = {t[0] for t in To[:di] if t[4] == 0}
    newms = {t[0] for t in To[:di] if t[4] == 1}
    tag = "REP-M" if src in repms else ("NEW-M" if src in newms else "NON-M")
    pm, prun, pml, pd, pnw = Tp[di]
    print(f"{iid} tdi#{di} o=({m},{run},{ml},{dd},s{src},n{nw}) p=({pm},{prun},{pml},{pd},s{pm+prun-pd},n{pnw}) src:{tag}")
# s06 prefix gate
d6 = open(f"{VDIR}/s06-n65536-alphabet-0xe09.bin", "rb").read()
print("== s06 prefix gate @372")
for n in [370,372,373,375,378,380,384,390]:
    d2 = d6[:n]
    o2 = oenc(d2)
    To = all_takes(o2)
    cov = [t for t in To if t[0] <= 372 < t[0]+t[1]+t[2]]
    print(f"n={n} {cov}")
