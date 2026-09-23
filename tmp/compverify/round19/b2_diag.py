#!/usr/bin/env python3
"""R19 diag: u-window around native + B1 hi-edge bisect. Port-side."""
import sys, os, struct, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig import *
A, B, X, Y = 0x41, 0x42, 0x58, 0x59
D1 = R(A, 30) + R(X, 2) + R(B, 12) + R(Y, 1)
rc, comp, _ = enc(D1, "e05")
d = parse_comp(comp)
lit, tok = d["lit"], d["tok"]
def forge(new_len, new_lenc):
    fo = 9 + len(lit) + len(tok) + len(new_len)
    head = bytes([0x01]) + struct.pack("<I", 45) + struct.pack("<H", fo) + struct.pack("<H", fo)
    return head + lit + tok + new_len + struct.pack("<HHHHH", d["modes"], d["tokc"], new_lenc, d["litc"], d["distc"]) + bytes([0xFF])
def overlong(u):
    return bytes([0xFF]) + struct.pack("<I", u)
print("D1-sha", hashlib.sha256(D1).hexdigest()[:16])
for u in list(range(15, 26)) + [254, 255]:
    ol = forge(overlong(u) + bytes([0x00, 0x02]), 7)
    tw = forge(bytes([u & 0xFF, 0x00, 0x02]), 3) if u < 255 else None
    rc_o, out_o, _ = dec(ol)
    s_o = "%d/%dB/%s" % (rc_o, len(out_o), hashlib.sha256(out_o).hexdigest()[:8] if rc_o == 0 else "-")
    if tw is not None:
        rc_t, out_t, _ = dec(tw)
        s_t = "%d/%dB/%s" % (rc_t, len(out_t), hashlib.sha256(out_t).hexdigest()[:8] if rc_t == 0 else "-")
        print("u=%d ol=%s tw=%s" % (u, s_o, s_t))
    else:
        print("u=%d ol=%s" % (u, s_o))
# B1 hi-edge bisect on zeros-100 e00
z100 = bytes(100)
_, zc, _ = enc(z100, "e00")
print("B1 edge:")
row = []
for newL in list(range(94, 132)) + [200, 254]:
    m = bytearray(zc); m[11] = newL
    rc_m, out_m, _ = dec(bytes(m))
    flag = "A" if (rc_m == 0 and out_m == z100) else ("a%d" % len(out_m) if rc_m == 0 else "R")
    row.append("%d:%s" % (newL, flag))
print(" ".join(row))
