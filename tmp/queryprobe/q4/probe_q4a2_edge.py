#!/usr/bin/env python3
"""Q4a2: bisect HUF onset edges found in Q4a. e00, tex0 (+tex1 spots)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oq
ALG = 0xE00
HERE = os.path.dirname(os.path.abspath(__file__))
def mk(u, n, tex=0):
    if u == 1:
        return bytes([0x41]) * n
    if tex == 0:
        return bytes([i % u for i in range(n)])
    return bytes([(i * 37 + 11) % u for i in range(n)])
cells = []
cells += [(1, n, 0) for n in range(21, 27)]
cells += [(2, n, 0) for n in range(31, 45)]
cells += [(2, n, 1) for n in (36, 40)]
cells += [(3, n, 0) for n in (31, 35, 40, 44, 45, 48, 51)]
cells += [(4, n, 0) for n in range(45, 52)]
for u in (5, 6, 7, 8, 10):
    cells += [(u, n, 0) for n in (51, 60, 80)]
for u in (11, 14):
    cells += [(u, n, 0) for n in (60, 70, 80, 100)]
cells += [(26, n, 0) for n in (60, 80, 100)]
out = ["# Q4a2 edge bisection (e00)"]
ndec = 0
for (u, n, tex) in cells:
    data = mk(u, n, tex)
    blob = oq.encode(data, ALG)
    if blob is None:
        out.append(f"u={u} n={n} tex={tex} ENC-FAIL"); continue
    st, ret, dec = oq.verdict(blob, ALG, n); ndec += 1
    rt = "RT-OK" if dec == data else ("RT-DIFF" if st == "ok" else "RT-NA")
    tag = blob[0]
    if tag == 0x01:
        d = oq.parse_comp(blob)
        out.append(f"u={u} n={n} tex={tex} tag=01 len={len(blob)} modes={d['modes']:#06x} m1={d['m1']} litc={d['litc']} bo={d['bo']} fo={d['fo']} dec={st} {rt}" if isinstance(d, dict) else f"u={u} n={n} tex={tex} PARSE-{d}")
    else:
        out.append(f"u={u} n={n} tex={tex} tag={tag:02x} len={len(blob)} dec={st} {rt}")
out.append(f"# decodes={ndec}")
open(os.path.join(HERE, "res_q4a2.txt"), "w").write("\n".join(out) + "\n")
print(f"done decodes={ndec}")
