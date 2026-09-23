#!/usr/bin/env python3
"""Q4c: HUF x trailing/decode-accept maps.
H1 = minimal HUF (e00 u2n42, 43B, litc=42, dc=0): full-range XOR01 +
  footer litc/tc sweep. H2 = HUF+match (e05 u8n60R6, 47B, litc=14,
  dc=1): full-range XOR01. Compare accept profiles."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oq, struct
HERE = os.path.dirname(os.path.abspath(__file__))
out = []
ndec = 0
def mut(blob, alg, n, off, val):
    global ndec
    b = bytearray(blob); b[off] = val
    st, ret, dec = oq.verdict(bytes(b), alg, n); ndec += 1
    if st == "ok":
        return f"off={off} {blob[off]:02x}->{val:02x} ACCEPT ret={ret} {'SAME' if dec == data_of.get(id(blob), None) else 'DIFF'}"
    return f"off={off} {blob[off]:02x}->{val:02x} REFUSE"
data_of = {}
# H1
d1 = bytes([i % 2 for i in range(42)])
h1 = oq.encode(d1, 0xE00)
p1 = oq.parse_comp(h1); data_of[id(h1)] = d1
out.append(f"# H1 len={len(h1)} m1={p1['m1']} litc={p1['litc']} bo={p1['bo']} fo={p1['fo']}")
for off in range(p1['bo'], len(h1) - 1):
    out.append("H1 " + mut(h1, 0xE00, 42, off, h1[off] ^ 0x01))
for lv in (0, 1, 10, 11, 13, 14, 41, 43, 50, 51, 100, 255, 256, 1000):
    b = bytearray(h1); struct.pack_into("<H", b, p1['fo'] + 6, lv)
    st, ret, dec = oq.verdict(bytes(b), 0xE00, 42); ndec += 1
    out.append(f"H1 litc={lv} {'ACCEPT ret=%d %s' % (ret, 'SAME' if dec == d1 else 'DIFF') if st == 'ok' else 'REFUSE'}")
for tv in (0, 2):
    b = bytearray(h1); struct.pack_into("<H", b, p1['fo'] + 2, tv)
    st, ret, dec = oq.verdict(bytes(b), 0xE00, 42); ndec += 1
    out.append(f"H1 tc={tv} {'ACCEPT ret=%d' % ret if st == 'ok' else 'REFUSE'}")
# H2
d2 = bytes([i % 8 for i in range(60)]) + bytes([7]) * 6
h2 = oq.encode(d2, 0xE05)
p2 = oq.parse_comp(h2); data_of[id(h2)] = d2
out.append(f"# H2 len={len(h2)} m={p2['m1']}{p2['m2']}{p2['m3']}{p2['m4']} litc={p2['litc']} bo={p2['bo']} fo={p2['fo']}")
for off in range(p2['bo'], len(h2) - 1):
    out.append("H2 " + mut(h2, 0xE05, len(d2), off, h2[off] ^ 0x01))
out.append(f"# decodes={ndec}")
open(os.path.join(HERE, "res_q4c.txt"), "w").write("\n".join(out) + "\n")
print(f"done decodes={ndec}")
