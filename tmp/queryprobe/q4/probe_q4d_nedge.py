#!/usr/bin/env python3
"""Q4d: p12 N-edge (cap 20 decodes). Mint period12-120 e00; if Q3-p12 class
(02-led, dc=0, m1=2, L0len 16, lanes 8B), test L1-4 pin-10 + L5 {01,10}.
Else DEFER."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oq
HERE = os.path.dirname(os.path.abspath(__file__))
out = ["# Q4d p12 N-edge"]
ndec = 0
data = bytes([i % 12 for i in range(120)])
blob = oq.encode(data, 0xE00)
st, ret, dec = oq.verdict(blob, 0xE00, 120); ndec += 1
d = oq.parse_comp(blob)
out.append(f"mint n=120 tag={blob[0]:02x} len={len(blob)} modes={d['modes']:#06x} m1={d['m1']} dc={d['dc']} bo={d['bo']} fo={d['fo']} L0led={blob[d['bo']]:02x} dec={st} {'RT-OK' if dec == data else 'RT-DIFF'}")
ok = (blob[0] == 1 and d['m1'] == 2 and d['dc'] == 0 and blob[d['bo']] == 0x02)
L0len = 16; lanelen = 8
if ok and d['fo'] - d['bo'] >= L0len + 7 * lanelen:
    heads = [d['bo'] + L0len + j * lanelen for j in range(7)]
    out.append("heads=" + " ".join(f"L{j+1}@{h}={blob[h]:02x}" for j, h in enumerate(heads)))
    base = [blob[h] & 3 for h in heads]
    if base[:4] == [2, 2, 2, 2]:
        tests = []
        for j in range(4):
            for lo in (0, 1, 3):
                tests.append((j, lo))
        for lo in (0, 1, 2, 3):
            tests.append((4, lo))
        for (j, lo) in tests[:17]:
            b = bytearray(blob); b[heads[j]] = (b[heads[j]] & 0xFC) | lo
            s2, r2, o2 = oq.verdict(bytes(b), 0xE00, 120); ndec += 1
            out.append(f"L{j+1} low2->{lo:02b} {'ACCEPT ret=%d %s' % (r2, 'SAME' if o2 == data else 'DIFF') if s2 == 'ok' else 'REFUSE'}")
    else:
        out.append(f"DEFER: L1-4 low2={base[:4]} not pin-10 base")
else:
    out.append("DEFER: shape mismatch (not Q3-p12 class)")
out.append(f"# decodes={ndec}")
open(os.path.join(HERE, "res_q4d.txt"), "w").write("\n".join(out) + "\n")
print(f"done decodes={ndec}")
