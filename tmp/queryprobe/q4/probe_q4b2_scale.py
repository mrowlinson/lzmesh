#!/usr/bin/env python3
"""Q4b2: veto-scale straddle + HUF+trail combos (e05)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oq
ALG = 0xE05
HERE = os.path.dirname(os.path.abspath(__file__))
cells = []
for k in (3, 11, 12, 13, 14):
    for R in (0, 1, 2, 8, 12):
        core = bytes([i % k for i in range(29)])
        cells.append((f"C1-k{k}-c29-R{R}", core + bytes([k - 1]) * R))
for n0 in (40, 60, 80):
    for R in (0, 2, 8):
        cells.append((f"C2-u8-n{n0}-R{R}", bytes([i % 8 for i in range(n0)]) + bytes([7]) * R))
for u in (2, 4):
    for n0 in (60, 100):
        for R in (0, 1, 2, 3, 8):
            cells.append((f"C3-huftrail-u{u}-n{n0}-R{R}", bytes([i % u for i in range(n0)]) + bytes([u - 1]) * R))
body30 = bytes([(i * 37 + 11) % 8 + 10 for i in range(30)])
for R in (3, 4, 5, 6, 7, 9):
    cells.append((f"C4-lead12-body30-R{R}", bytes([0x41]) * 12 + body30 + bytes([0x42]) * R))
out = ["# Q4b2 veto-scale (e05)"]
ndec = 0
for (name, data) in cells:
    blob = oq.encode(data, ALG)
    if blob is None:
        out.append(f"{name} n={len(data)} ENC-FAIL"); continue
    st, ret, dec = oq.verdict(blob, ALG, len(data)); ndec += 1
    rt = "RT-OK" if dec == data else ("RT-DIFF" if st == "ok" else "RT-NA")
    if blob[0] == 0x01:
        d = oq.parse_comp(blob)
        out.append(f"{name} n={len(data)} tag=01 len={len(blob)} modes={d['modes']:#06x} m={d['m1']}{d['m2']}{d['m3']}{d['m4']} tc={d['tc']} lc={d['lc']} litc={d['litc']} dc={d['dc']} bo={d['bo']} fo={d['fo']} dec={st} {rt}")
    else:
        out.append(f"{name} n={len(data)} tag={blob[0]:02x} len={len(blob)} dec={st} {rt}")
out.append(f"# decodes={ndec}")
open(os.path.join(HERE, "res_q4b2.txt"), "w").write("\n".join(out) + "\n")
print(f"done decodes={ndec}")
