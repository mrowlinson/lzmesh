#!/usr/bin/env python3
"""Q4a5: close u=26 edge 106..109 (e00)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oq
HERE = os.path.dirname(os.path.abspath(__file__))
out = ["# Q4a5 u=26 edge (e00)"]
for n in (106, 107, 108, 109):
    data = bytes([i % 26 for i in range(n)])
    blob = oq.encode(data, 0xE00)
    st, ret, dec = oq.verdict(blob, 0xE00, n)
    rt = "RT-OK" if dec == data else "RT-DIFF"
    if blob[0] == 0x01:
        d = oq.parse_comp(blob)
        out.append(f"u=26 n={n} tag=01 len={len(blob)} m1={d['m1']} litc={d['litc']} bo={d['bo']} fo={d['fo']} {rt}")
    else:
        out.append(f"u=26 n={n} tag=00 len={len(blob)} {rt}")
out.append("# decodes=4")
open(os.path.join(HERE, "res_q4a5.txt"), "w").write("\n".join(out) + "\n")
print("done decodes=4")
