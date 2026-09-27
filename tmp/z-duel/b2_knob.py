#!/usr/bin/env python3
"""z-duel b2: knob sweep at 6 duel sites (port take@Q? o-shape Y/N per knob)."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes, has_take
PB = R + "/tmp/wt-z-duel/port/port_cli"
VDIR = R + "/tmp/z-e09finder/full-ship/vectors/"
SITES = [("s09-n16384-alphabet-0xe09.bin", 8926, 6769, 5),
         ("s09-n16384-alphabet-0xe09.bin", 11346, 11170, 4),
         ("s03-n16384-alphabet-0xe09.bin", 13934, 10520, 4),
         ("s04-n100000-alphabet-0xe09.bin", 15473, 13611, 4),
         ("s07-n65535-alphabet-0xe09.bin", 2927, 2396, 4),
         ("s12-n65536-alphabet-0xe09.bin", 11587, 10522, 4)]
KNOBS = {"stock": None, "T4_LAG=0": {"LZMESH_T4_LAG": "0"},
         "T4_PEEK=0": {"LZMESH_T4_PEEK": "0"},
         "U3_IMM=5": {"LZMESH_U3_IMM": "5"}, "U3_IMM=0": {"LZMESH_U3_IMM": "0"},
         "W9_QPICK=1": {"LZMESH_W9_QPICK": "1"},
         "SVISG=0": {"LZMESH_YF_SVISG": "0"},
         "TC=0": {"LZMESH_VEB_TC": "0"}, "TC=6": {"LZMESH_VEB_TC": "6"},
         "M4=0": {"LZMESH_M4_DUEL": "0"}, "SBDUEL=0": {"LZMESH_T4_SBDUEL": "0"},
         "T4_H3=0": {"LZMESH_T4_H3": "0"},
         "PEEKREP=0": {"LZMESH_TC_PEEKREP": "0"},
         "L9CUT=0": {"LZMESH_YF_L9CUT": "0"}}
cache = {}
for name, Q, S, ml in SITES:
    d = open(VDIR + name, "rb").read()
    row = []
    for kn, env in KNOBS.items():
        key = (name, kn)
        if key not in cache:
            t, _ = mb_takes(enc(PB, d, "e09", env))
            cache[key] = t
        t = cache[key]
        o = has_take(t, Q, S, ml)
        q = [x[:4] for x in t if x[0] == Q]
        row.append(f"{kn}:{'O' if o else ('q'+str(q[0][2:4]) if q else 'None')}")
    print(f"{name.split('-')[0]} Q{Q} o=({Q},0,{ml},{Q-S}): " + " ".join(row))
print("done")
