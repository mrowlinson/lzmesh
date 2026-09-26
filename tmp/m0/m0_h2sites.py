#!/usr/bin/env python3
"""M0 h2sites: U9SKIP trace census at tip + oracle verdicts (tlen6-vs-7 split)."""
import sys, subprocess, os, re, glob
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
from m0_common import *
vecs = sorted(glob.glob(f"{VDIR}/*-0xe09.bin"))
print(f"vecs={len(vecs)}")
rows = []
for vf in vecs:
    bn = vf.split("/")[-1]
    d = open(vf, "rb").read()
    e = dict(os.environ); e["LZMESH_U9_SKIPSITES"] = "1"
    p = subprocess.run([PCLI, "enc", "e09"], input=d, capture_output=True, timeout=300, env=e)
    assert p.returncode == 0, bn
    sites = re.findall(rb"U9SKIP/(\w+) i=(\d+) tm=(\d+) tend=(\d+) tlo=(\d+) td=(\d+) tlen=(\d+)", p.stderr)
    if not sites: continue
    o = oenc(d)
    To = all_takes(o, bn)
    srcs = {t[0]+t[1]-t[3] for t in To}
    for (v, i, tm, tend, tlo, td, tlen) in sites:
        i = int(i); tm = int(tm); tend = int(tend); td = int(td); tlen = int(tlen)
        verdict = "WRONG" if i in srcs else "ok?"
        rows.append((bn, v.decode(), i, tm, tend, int(tlo), td, tlen, i-tm, tend-i, verdict))
        print(f"{bn} {v.decode()} i={i} tm={tm} tend={tend} td={td} tlen={tlen} itm={i-tm} tendi={tend-i} {verdict}")
from collections import Counter
print(f"nsites={len(rows)} verdict={Counter(r[-1] for r in rows)}")
print(f"tlen7 rows: {[r for r in rows if r[7]==7]}")
print(f"skip rows: {[ (r[0].split('-0x')[0],r[2],r[6],r[7],r[-1]) for r in rows if r[1]=='skip']}")
