#!/usr/bin/env python3
"""Q4e: seq/text shape classes x 4 algs."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oq
HERE = os.path.dirname(os.path.abspath(__file__))
sent = b"The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! "
text = (sent * 4)[:240]
seq = bytes(range(256))
out = ["# Q4e seq/text classes"]
ndec = 0
for (name, data) in (("text240", text), ("seq256", seq)):
    for alg in (0xE00, 0xE01, 0xE05, 0xE09):
        blob = oq.encode(data, alg)
        st, ret, dec = oq.verdict(blob, alg, len(data)); ndec += 1
        rt = "RT-OK" if dec == data else ("RT-DIFF" if st == "ok" else "RT-NA")
        if blob[0] == 0x01:
            d = oq.parse_comp(blob)
            out.append(f"{name} {alg:#x} tag=01 len={len(blob)} modes={d['modes']:#06x} m={d['m1']}{d['m2']}{d['m3']}{d['m4']} tc={d['tc']} lc={d['lc']} litc={d['litc']} dc={d['dc']} bo={d['bo']} fo={d['fo']} dec={st} {rt}")
        else:
            out.append(f"{name} {alg:#x} tag={blob[0]:02x} len={len(blob)} dec={st} {rt}")
out.append(f"# decodes={ndec}")
open(os.path.join(HERE, "res_q4e.txt"), "w").write("\n".join(out) + "\n")
print(f"done decodes={ndec}")
