#!/usr/bin/env python3
"""M2TAIL lane-4-9: (i) replicate v6-b0 M8; (ii) 2-bit joint trails (degree);
(iii) fixed-v8 v6/v0 sweeps; (iv) idx11bg v6+v0 trails (2nd bg-mutant).
J08 apparatus (lane f3_trail.py convention). Oracle-only e01. ~6.5K encs."""
import subprocess, sys, time
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/h5")
from takedec import decode_takes
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
VDIR = R + "/tmp/byteexact/rescore-q/vectors"
BASE = open(f"{VDIR}/s06-n60-period-0xe01.bin", "rb").read()
PER = bytes(BASE[0:16])
def mk(bg, n): return (bg * ((n + 15) // 16))[:n]
def patch(bg, wins, vals, n=60):
    b = bytearray(mk(bg, n))
    for r in range((n + 15) // 16):
        for i, v in zip(wins, vals):
            if r * 16 + i < len(b): b[r * 16 + i] = v
    return bytes(b)
def enc(data):
    return subprocess.run(OP + ["e01"], input=data, capture_output=True, timeout=120).stdout
def lab16(d):
    blob = enc(d)
    if not blob or blob[0] == 0: return "S"
    try: to = decode_takes(blob)["takes"]
    except AssertionError: return "X"
    c = 1
    for (lr, L, dd, nw, sl) in to:
        c += lr
        if c == 16: return "T"
        c += L
    return "M"
def m8mine(J08):
    M8 = []
    for v in range(256):
        b = bytearray(J08); b[8] = v; b[24] = v
        if lab16(bytes(b)) != "T": M8.append(v)
    return M8
def J08of(per):
    rev = bytes(reversed(per))
    return patch(rev, list(range(8)), [per[i] for i in range(8)])
t0 = time.time()
J = J08of(PER)
M8 = m8mine(J)
print(f"stock M8-native n={len(M8)} {[hex(x) for x in M8]}", flush=True)
# (i) replicate v6-b0
nat6 = J[6]
Jt = bytearray(J)
for r in range(4):
    if r * 16 + 6 < 60: Jt[r * 16 + 6] = nat6 ^ 1
Mt = m8mine(bytes(Jt))
print(f"replicate v6-b0: n={len(Mt)} {[hex(x) for x in Mt]} overlap={len(set(Mt) & set(M8))} (lane: n2&0 [1f,cd])", flush=True)
# (ii) 2-bit joints
for dim, pos, bpair in [("v6", 6, (0, 1)), ("v6", 6, (0, 4)), ("v0", 0, (0, 1)), ("v0", 0, (5, 7))]:
    nat = J[pos]
    Jj = bytearray(J)
    for r in range(4):
        if r * 16 + pos < 60: Jj[r * 16 + pos] = nat ^ (1 << bpair[0]) ^ (1 << bpair[1])
    Mj = m8mine(bytes(Jj))
    print(f"joint {dim}{bpair}: n={len(Mj)} {[hex(x) for x in Mj]} overlap-nat={len(set(Mj) & set(M8))}", flush=True)
# (iii) fixed-v8 sweeps (lab16 only, no M8 mine)
for v8 in (0x2B, 0x75):
    for dim, pos in [("v6", 6), ("v0", 0)]:
        row = []
        for v in range(256):
            b = bytearray(J); b[8] = v8; b[24] = v8
            for r in range(4):
                if r * 16 + pos < 60: b[r * 16 + pos] = v
            row.append(lab16(bytes(b)))
        from collections import Counter
        print(f"sweep v8={v8:#x} {dim}: {dict(Counter(row))}", flush=True)
# (iv) idx11bg trails v6+v0
p11 = bytearray(PER); p11[11] ^= 1
J11 = J08of(bytes(p11))
M11 = m8mine(J11)
print(f"idx11bg base={lab16(J11)} M8-native n={len(M11)} {[hex(x) for x in M11]}", flush=True)
for dim, pos in [("v6", 6), ("v0", 0)]:
    nat = J11[pos]
    row = []
    for bit in range(8):
        Jt = bytearray(J11)
        for r in range(4):
            if r * 16 + pos < 60: Jt[r * 16 + pos] = nat ^ (1 << bit)
        Mt = m8mine(bytes(Jt))
        row.append(f"b{bit}:n{len(Mt)}&{len(set(Mt) & set(M11))}")
    print(f"   idx11bg {dim}: " + " ".join(row), flush=True)
print(f"secs={time.time()-t0:.0f}", flush=True)
