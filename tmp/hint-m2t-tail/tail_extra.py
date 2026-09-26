#!/usr/bin/env python3
"""M2T-tail extra: s06-i372 anomaly transplant (M1t datum-2, port-older shape)
+ 3 Q7-newer storedness probes (s08-329, s02-27500, s07-1980). Reuses v2 bed.
Black-box enc-only. ZERO port/src."""
import sys, json
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/hint-m2t-tail")
sys.path.insert(0, R + "/tmp/hint-m2t")
from tail_q1v2 import run_row
EXTRA = [
    # s06-i372 anomaly (fresh-win, port-src OLDER): oracle d10 len3 vs port d17
    {"cell": "s06-n65536-alphabet-0xe09.bin", "i": 9001, "m": 372, "run": 0,
     "len": 3, "do": 10, "dp": 17, "blk": 0},
    # Q7 newers (src_p=newer; oracle take len at Q)
    {"cell": "s08-n1025-alphabet-0xe09.bin", "i": 9002, "m": 495, "run": 0,
     "len": 4, "do": 495 - 209, "dp": 495 - 329, "blk": 0},
    {"cell": "s02-n65537-sparse-0xe09.bin", "i": 9003, "m": 38737, "run": 0,
     "len": 42, "do": 38737 - 17765, "dp": 38737 - 27500, "blk": 0},
    {"cell": "s07-n4095-alphabet-0xe09.bin", "i": 9004, "m": 2088, "run": 0,
     "len": 4, "do": 2088 - 1473, "dp": 2088 - 1980, "blk": 0},
]
for r in EXTRA:
    res = run_row(r)
    print(f"{res['cell']} i{res['i']} Q{res['Q']} l{res['len']} do{res['do']} "
          f"dp{res['dp']} repro={res['repro']} Ho={res['Ho']} Hp={res['Hp']}")
    print(f"  Qc={res['Qcands']}")
    for p in res["probes"]:
        print(f"  Qp={p['Qp']} {p['tag']}: {p.get('v', p.get('skip'))} "
              f"preok={p.get('preok')} at={p.get('at')} cov={p.get('cov')} "
              f"want={p.get('want')} H={p.get('H')}")
    print(f"  kill_do={res['kill_do']}")
