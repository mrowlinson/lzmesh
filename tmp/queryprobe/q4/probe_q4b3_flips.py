#!/usr/bin/env python3
"""Q4b3: close veto flips (e05). k11 R9-11; k12/13/14 R-extend; C2 R3-7;
C4 R12/16/20."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oq
ALG = 0xE05
HERE = os.path.dirname(os.path.abspath(__file__))
cells = []
for R in (9, 10, 11):
    cells.append((f"D1-k11-R{R}", bytes([i % 11 for i in range(29)]) + bytes([10]) * R))
for R in (14, 16, 20):
    cells.append((f"D1-k12-R{R}", bytes([i % 12 for i in range(29)]) + bytes([11]) * R))
for R in (16, 20):
    cells.append((f"D1-k13-R{R}", bytes([i % 13 for i in range(29)]) + bytes([12]) * R))
for R in (16, 20):
    cells.append((f"D1-k14-R{R}", bytes([i % 14 for i in range(29)]) + bytes([13]) * R))
for R in (3, 4, 5, 6, 7):
    cells.append((f"D2-u8-n60-R{R}", bytes([i % 8 for i in range(60)]) + bytes([7]) * R))
body30 = bytes([(i * 37 + 11) % 8 + 10 for i in range(30)])
for R in (12, 16, 20):
    cells.append((f"D3-lead12-R{R}", bytes([0x41]) * 12 + body30 + bytes([0x42]) * R))
out = ["# Q4b3 flips (e05)"]
ndec = 0
for (name, data) in cells:
    blob = oq.encode(data, ALG)
    st, ret, dec = oq.verdict(blob, ALG, len(data)); ndec += 1
    rt = "RT-OK" if dec == data else ("RT-DIFF" if st == "ok" else "RT-NA")
    if blob[0] == 0x01:
        d = oq.parse_comp(blob)
        out.append(f"{name} n={len(data)} tag=01 len={len(blob)} modes={d['modes']:#06x} m={d['m1']}{d['m2']}{d['m3']}{d['m4']} tc={d['tc']} lc={d['lc']} litc={d['litc']} dc={d['dc']} bo={d['bo']} fo={d['fo']} dec={st} {rt}")
    else:
        out.append(f"{name} n={len(data)} tag={blob[0]:02x} len={len(blob)} dec={st} {rt}")
out.append(f"# decodes={ndec}")
open(os.path.join(HERE, "res_q4b3.txt"), "w").write("\n".join(out) + "\n")
print(f"done decodes={ndec}")
