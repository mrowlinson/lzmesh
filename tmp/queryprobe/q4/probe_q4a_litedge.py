#!/usr/bin/env python3
"""Q4a: lit-edge sweep. e00 encode over (u distinct x n) -> RAW/HUF verdict.
Bisects R-081 lit lower edge. Encodes uncounted; 1 decode each."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oq

ALG = 0xE00
def mk(u, n, tex):
    if u == 1:
        return bytes([0x41]) * n
    if tex == 0:
        return bytes([i % u for i in range(n)])
    return bytes([(i * 37 + 11) % u for i in range(n)])

NS = [8, 9, 10, 11, 12, 13, 14, 15, 16, 20, 26, 30, 44, 51]
US = [1, 2, 4, 11, 14, None]  # None = u=n (all distinct)
TEXS = [0, 1]

out = ["# Q4a lit-edge: u x n -> oracle emission (e00). fmt: u n tex tag len modes m1 tc lc litc dc bo fo dec rt"]
ndec = 0
for n in NS:
    for u in US:
        uu = n if u is None else u
        if uu > n:
            continue
        for tex in TEXS:
            if tex == 1 and uu in (1, n):
                continue
            data = mk(uu, n, tex)
            blob = oq.encode(data, ALG)
            if blob is None:
                out.append(f"u={uu} n={n} tex={tex} ENC-FAIL")
                continue
            st, ret, dec = oq.verdict(blob, ALG, n)
            ndec += 1
            rt = "RT-OK" if dec == data else ("RT-DIFF" if st == "ok" else "RT-NA")
            tag = blob[0]
            if tag == 0x01:
                d = oq.parse_comp(blob)
                if isinstance(d, dict):
                    out.append(f"u={uu} n={n} tex={tex} tag=01 len={len(blob)} modes={d.get('modes',-1):#06x} m1={d.get('m1')} tc={d.get('tc')} lc={d.get('lc')} litc={d.get('litc')} dc={d.get('dc')} bo={d.get('bo')} fo={d.get('fo')} dec={st} ret={ret} {rt}")
                else:
                    out.append(f"u={uu} n={n} tex={tex} tag=01 len={len(blob)} PARSE-{d} dec={st} ret={ret} {rt}")
            else:
                out.append(f"u={uu} n={n} tex={tex} tag={tag:02x} len={len(blob)} dec={st} ret={ret} {rt}")
out.append(f"# decodes={ndec}")
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "res_q4a.txt"), "w").write("\n".join(out) + "\n")
print(f"done decodes={ndec}")
