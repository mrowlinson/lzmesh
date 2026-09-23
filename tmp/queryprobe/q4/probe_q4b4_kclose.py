#!/usr/bin/env python3
"""Q4b4: close k12/13/14 R flips (e05)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oq
HERE = os.path.dirname(os.path.abspath(__file__))
cells = [(12, 13), (13, 13), (13, 14), (13, 15), (14, 13), (14, 14), (14, 15)]
out = ["# Q4b4 k-R flips (e05)"]
for (k, R) in cells:
    data = bytes([i % k for i in range(29)]) + bytes([k - 1]) * R
    blob = oq.encode(data, 0xE05)
    st, ret, dec = oq.verdict(blob, 0xE05, len(data))
    rt = "RT-OK" if dec == data else "RT-DIFF"
    if blob[0] == 0x01:
        d = oq.parse_comp(blob)
        out.append(f"k={k} R={R} n={len(data)} tag=01 len={len(blob)} m={d['m1']}{d['m2']}{d['m3']}{d['m4']} litc={d['litc']} bo={d['bo']} fo={d['fo']} {rt}")
    else:
        out.append(f"k={k} R={R} n={len(data)} tag=00 len={len(blob)} {rt}")
out.append("# decodes=7")
open(os.path.join(HERE, "res_q4b4.txt"), "w").write("\n".join(out) + "\n")
print("done decodes=7")
