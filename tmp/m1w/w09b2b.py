#!/usr/bin/env python3
"""M1W bed2 for QUESTION-w-e09bulk-2: Q-side tie (1544:4->3 vs 1561:3), upstream-clean."""
import subprocess, sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/hint-um1")
from u_mb import mb_takes
OP = R + "/tmp/portrepo/oracle_probe"

def enc(d, sel="e09"):
    p = subprocess.run([OP, "enc", sel], input=d, capture_output=True, timeout=300)
    assert p.returncode == 0, p.stderr[:200]
    return p.stdout

def take_at(takes, q):
    for t in takes:
        if t[0] == q:
            return t
    for t in takes:
        if t[0] < q < t[0] + t[2]:
            return ("COVER",) + t
    return None

vec = "s06-n65536-alphabet-0xe09.bin"
d0 = bytes(bytearray(open(R + "/tmp/verify-v/merged-full/vectors/" + vec, "rb").read()))
Q = 1610
t0, _ = mb_takes(encbytes=enc(d0))
print(f"base take@Q: {take_at(t0, Q)} ntakes={len(t0)}")
print(f"d[1613]={d0[1613]:02x} d[1547]={d0[1547]:02x} d[1564]={d0[1564]:02x}")

def bed(name, pos, val=None):
    d2 = bytearray(d0)
    d2[pos] = val if val is not None else (d2[pos] ^ 0xFF)
    t2, _ = mb_takes(encbytes=enc(bytes(d2)))
    a = [t for t in t0 if t[0] < Q]
    b = [t for t in t2 if t[0] < Q]
    print(f"{name}: take@Q={take_at(t2, Q)} up={'IDENT' if a==b else 'SHIFT'} "
          f"upn {len(a)}->{len(b)} ntakes {len(t0)}->{len(t2)}")

# TIE: KO@1613 breaks 1544 4->3, 1561 stays 3, key(1610..1612) kept, upstream untouched
bed("Q-TIE KO@1613", 1613)
# control: KO@1614 beyond both extends -> take must stay (1610,0,4,66)
bed("Q-CTL KO@1614", 1614)
# control2: KO@1615
bed("Q-CTL KO@1615", 1615)
# TR-shift autopsy: which upstream takes changed under TR-1561-len8?
d2 = bytearray(d0)
for k in (3, 4, 5, 6, 7):
    d2[1561+k] = d2[Q+k]
t2, _ = mb_takes(encbytes=enc(bytes(d2)))
a = [t for t in t0 if t[0] < Q]
b = [t for t in t2 if t[0] < Q]
print(f"TR-len8 take@Q={take_at(t2, Q)}")
nd = 0
for i in range(max(len(a), len(b))):
    x = a[i] if i < len(a) else None
    y = b[i] if i < len(b) else None
    if x != y and nd < 8:
        print(f"  updiv@{i}: {x} -> {y}")
        nd += 1
print(f"  up total divs: {sum(1 for i in range(max(len(a),len(b))) if (a[i] if i < len(a) else None) != (b[i] if i < len(b) else None))}")
