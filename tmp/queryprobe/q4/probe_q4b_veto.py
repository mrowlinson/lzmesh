#!/usr/bin/env python3
"""Q4b: veto-boundary emission map (e05 L5). Lane-blind veto-adjacent fams.
B1 core(k distinct)+trail run R | B2 lead12+body30+trail | B3 run22+trail |
B4 lead/gap+R1R2 (R17-SPOT-adjacent). Records oracle emission class."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oq
ALG = 0xE05
HERE = os.path.dirname(os.path.abspath(__file__))
def core_run(k, R, core_len=None):
    core = bytes([i % k for i in range(core_len or k)])
    return core + bytes([k - 1]) * R
cells = []
for R in range(0, 13):
    cells.append((f"B1-k3-core11-R{R}", core_run(3, R, 11)))
for k in (11, 12, 13, 14):
    for R in range(0, 13):
        cells.append((f"B1-k{k}-core{k}-R{R}", core_run(k, R)))
body30 = bytes([(i * 37 + 11) % 8 + 10 for i in range(30)])
for R in (0, 1, 2, 8):
    cells.append((f"B2-lead12-body30-R{R}", bytes([0x41]) * 12 + body30 + bytes([0x42]) * R))
for R in range(0, 10):
    cells.append((f"B3-run22-R{R}", bytes([0x41]) * 22 + bytes([0x42]) * R))
for L in (12, 20):
    for R in (1, 2):
        cells.append((f"B4-lead{L}-body30-R{R}", bytes([0x41]) * L + body30 + bytes([0x42]) * R))
gap = bytes([(i * 53 + 7) % 9 + 20 for i in range(15)]) + bytes([0x43]) * 6 + bytes([(i * 29 + 3) % 9 + 30 for i in range(15)])
for R in (1, 2):
    cells.append((f"B4-gap36-R{R}", gap + bytes([0x44]) * R))
out = ["# Q4b veto-boundary (e05)"]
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
open(os.path.join(HERE, "res_q4b.txt"), "w").write("\n".join(out) + "\n")
print(f"done decodes={ndec}")
