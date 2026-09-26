#!/usr/bin/env python3
"""M0 slotbed: downstream slot queries per site + full-take REP-M scan."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/m0")
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/hint-m2t")
from m0_common import *
from m2t_q7a import h3
import glob

SITES = [
    ("s03-n262144-alphabet-0xe09.bin", 16, "W-ctl"),
    ("s03-n262144-alphabet-0xe09.bin", 17, "ok-weak"),
    ("s03-n262144-alphabet-0xe09.bin", 18, "W-ctl"),
    ("s06-n65536-alphabet-0xe09.bin", 362, "W-ctl"),
    ("s06-n65536-alphabet-0xe09.bin", 363, "ok-weak"),
    ("s16-n9999-alphabet-0xe09.bin", 1247, "W-ctl"),
    ("s16-n9999-alphabet-0xe09.bin", 1248, "ok-weak"),
    ("s16-n9999-alphabet-0xe09.bin", 1249, "ok-weak"),
]
# s00-n128 via battery
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/port/tests/battery")
import battery
def corpus_input(seed, want_id):
    for iid, data in battery.corpus_for_seed(seed, "full"):
        if iid == want_id: return data
    raise KeyError(want_id)

cache = {}
def OT(vf):
    if vf not in cache:
        d = open(f"{VDIR}/{vf}", "rb").read()
        cache[vf] = (d, all_takes(oenc(d), vf))
    return cache[vf]

for vf, i, tag in SITES:
    d, To = OT(vf)
    sl = h3(d[i:i+3])
    qs = []
    for (m, run, ml, dd, nw) in To:
        Q = m + run
        if Q <= i or Q + 3 > len(d): continue
        if h3(d[Q:Q+3]) == sl:
            qs.append((Q, Q-dd, ml, nw))
    reads = [q for q in qs if q[1] == i]
    cov = To[-1][0] + To[-1][1] + To[-1][2] if To else 0
    print(f"{vf.split('-0x')[0]}@{i} [{tag}] slot={sl} head={d[i:i+3].hex()} cov_end={cov}/{len(d)} nq={len(qs)} reads_i={len(reads)}")
    for q in qs[:12]:
        print(f"    Q={q[0]} src={q[1]} len={q[2]} new={q[3]}")
d0 = corpus_input(0, "s00-n128-alphabet")
T0 = all_takes(oenc(d0), "s00n128")
sl = h3(d0[26:29])
qs = []
for (m, run, ml, dd, nw) in T0:
    Q = m + run
    if Q <= 26 or Q + 3 > len(d0): continue
    if h3(d0[Q:Q+3]) == sl:
        qs.append((Q, Q-dd, ml, nw))
print(f"s00-n128@26 [skip-correct] slot={sl} head={d0[26:29].hex()} nq={len(qs)} reads_i={[q for q in qs if q[1]==26]}")
for q in qs[:12]:
    print(f"    Q={q[0]} src={q[1]} len={q[2]} new={q[3]}")
