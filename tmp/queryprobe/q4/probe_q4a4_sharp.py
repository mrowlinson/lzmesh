#!/usr/bin/env python3
"""Q4a4: close remaining onset edges to sharp pairs (e00, tex0)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oq
ALG = 0xE00
HERE = os.path.dirname(os.path.abspath(__file__))
def mk(u, n):
    return bytes([i % u for i in range(n)])
cells = [(5, 57), (6, 57), (7, 59)]
cells += [(8, n) for n in (66, 67, 68, 69)]
cells += [(10, n) for n in (71, 72, 73, 74)]
cells += [(11, 73)]
cells += [(14, n) for n in (81, 82, 83, 84)]
cells += [(26, n) for n in (105, 110, 115)]
out = ["# Q4a4 sharp edges (e00)"]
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
open(os.path.join(HERE, "res_q4a4.txt"), "w").write("\n".join(out) + "\n")
print(f"done decodes={ndec}")
