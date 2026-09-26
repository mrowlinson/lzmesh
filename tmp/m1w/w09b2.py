#!/usr/bin/env python3
"""M1W bed for QUESTION-w-e09bulk-2: 1561 visibility (transplant + KO ladder)."""
import subprocess, sys, hashlib
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/hint-um1")
from u_mb import mb_takes
OP = R + "/tmp/portrepo/oracle_probe"

def enc(d, sel="e09"):
    p = subprocess.run([OP, "enc", sel], input=d, capture_output=True, timeout=300)
    assert p.returncode == 0, p.stderr[:200]
    return p.stdout

def lcp(d, a, b, cap=64):
    n = 0
    while n < cap and a+n < len(d) and b+n < len(d) and d[a+n] == d[b+n]:
        n += 1
    return n

def take_at(takes, q):
    for t in takes:
        if t[0] == q:
            return t
    for t in takes:
        if t[0] < q < t[0] + t[2]:
            return ("COVER",) + t
    return None

def upstab(t0, t2, q):
    a = [t for t in t0 if t[0] < q]
    b = [t for t in t2 if t[0] < q]
    return len(a), len(b), a == b

vec = "s06-n65536-alphabet-0xe09.bin"
d0 = bytes(bytearray(open(R + "/tmp/verify-v/merged-full/vectors/" + vec, "rb").read()))
Q = 1610
t0, b0 = mb_takes(encbytes=enc(d0))
print(f"base takes={len(t0)} blks={[(t, ds) for t, _, _, ds in b0]}")
print(f"base take@Q{Q}: {take_at(t0, Q)}")
print("window takes [1500,1700]:")
for t in t0:
    if 1500 <= t[0] <= 1700:
        print(f"  pos={t[0]} run={t[1]} len={t[2]} d={t[3]} isn={t[4]} slot={t[5]} blk={t[6]}")
for s in (1544, 1561, 1562, 1604):
    print(f"lcp(Q,{s})={lcp(d0, Q, s)} Qhead={d0[Q:Q+6].hex()} Shead={d0[s:s+6].hex()} d={Q-s}")
print(f"key1561={d0[1561:1564].hex()} keyQ={d0[Q:Q+3].hex()} match={d0[1561:1564]==d0[Q:Q+3]}")

def bed(name, mut):
    d2 = bytearray(d0)
    mut(d2)
    t2, _ = mb_takes(encbytes=enc(bytes(d2)))
    na, nb, same = upstab(t0, t2, Q)
    print(f"{name}: take@Q={take_at(t2, Q)} up[{na}->{nb}] {'STABLE' if same else 'SHIFT'} ntakes {len(t0)}->{len(t2)}")

# KO ladder: kill winner 1544, then 1561, then 1562, then 1604
bed("KO@1544", lambda d: d.__setitem__(1544, d[1544] ^ 0xFF))
def ko2(d):
    d[1544] ^= 0xFF; d[1561] ^= 0xFF
bed("KO@1544+1561", ko2)
def ko3(d):
    d[1544] ^= 0xFF; d[1561] ^= 0xFF; d[1562] ^= 0xFF
bed("KO@1544+1561+1562", ko3)
def ko4(d):
    d[1544] ^= 0xFF; d[1561] ^= 0xFF; d[1562] ^= 0xFF; d[1604] ^= 0xFF
bed("KO@1544+1561+1562+1604", ko4)
# transplant: elevate 1561 to len>=6 (head 1561..1563 untouched => slot kept)
def tr5(d):
    for k in (3, 4, 5):
        d[1561+k] = d[Q+k]
bed("TR-1561-len6", tr5)
def tr8(d):
    for k in (3, 4, 5, 6, 7):
        d[1561+k] = d[Q+k]
bed("TR-1561-len8", tr8)
# control: KO@1561 alone (does base take survive?)
bed("KO@1561", lambda d: d.__setitem__(1561, d[1561] ^ 0xFF))
print("sha-base=" + hashlib.sha256(enc(d0)).hexdigest()[:16])
