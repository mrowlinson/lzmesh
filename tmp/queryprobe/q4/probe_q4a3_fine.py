#!/usr/bin/env python3
"""Q4a3: fine-bisect remaining HUF onset edges (e00, tex0)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oq
ALG = 0xE00
HERE = os.path.dirname(os.path.abspath(__file__))
def mk(u, n):
    return bytes([i % u for i in range(n)])
cells = [(3, n) for n in (49, 50)]
cells += [(u, n) for u in (5, 6, 7) for n in (52, 54, 56, 58)]
cells += [(u, n) for u in (8, 10) for n in (65, 70, 75)]
cells += [(11, n) for n in (72, 74, 76, 78)]
cells += [(14, n) for n in (85, 90, 95)]
cells += [(26, n) for n in (120, 150, 200)]
out = ["# Q4a3 fine edges (e00)"]
ndec = 0
for (u, n) in cells:
    data = mk(u, n)
    blob = oq.encode(data, ALG)
    st, ret, dec = oq.verdict(blob, ALG, n); ndec += 1
    rt = "RT-OK" if dec == data else "RT-DIFF"
    if blob[0] == 0x01:
        d = oq.parse_comp(blob)
        out.append(f"u={u} n={n} tag=01 len={len(blob)} m1={d['m1']} litc={d['litc']} bo={d['bo']} fo={d['fo']} {rt}")
    else:
        out.append(f"u={u} n={n} tag=00 len={len(blob)} {rt}")
out.append(f"# decodes={ndec}")
open(os.path.join(HERE, "res_q4a3.txt"), "w").write("\n".join(out) + "\n")
print(f"done decodes={ndec}")
