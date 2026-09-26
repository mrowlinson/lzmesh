#!/usr/bin/env python3
"""M1W bed3c: s05 onset-takes + 16623 KO causality + unowned triage (s14/s15/s07-4095)."""
import struct, subprocess, sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/hint-um1")
from u_mb import mb_takes
OP = R + "/tmp/portrepo/oracle_probe"
PB = R + "/port/port_cli"

def enc(cli, d, sel="e09"):
    p = subprocess.run([cli, "enc", sel], input=d, capture_output=True, timeout=300)
    assert p.returncode == 0
    return p.stdout

def blks(b):
    out = []; p = 0
    while p < len(b):
        if b[p] == 0xFF:
            out.append(("END",)); break
        if b[p] == 0x00:
            ds = struct.unpack_from("<I", b, p + 1)[0]
            out.append(("RAW", ds)); p += 5 + ds
        elif b[p] == 0x01:
            ds, bo, fo = struct.unpack_from("<IHH", b, p + 1)
            out.append(("COMP", ds, bo, fo)); p += fo + 10
        else:
            out.append(("BAD",)); break
    return out

def firstdiv(a, b):
    return next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), None if len(a) == len(b) else min(len(a), len(b)))

def load(vec):
    return bytes(open(R + "/tmp/verify-v/merged-full/vectors/" + vec, "rb").read())

def takes(b):
    try:
        t, _ = mb_takes(encbytes=b)
        return t
    except Exception as e:
        return f"FAIL {str(e)[:80]}"

# s05 onset takes + KO causality
s05 = load("s05-n65537-alphabet-0xe09.bin")
oo = enc(OP, s05[:16382]); pp = enc(PB, s05[:16382])
print("s05@n16382 o-takes:", takes(oo))
print("s05@n16382 p-takes:", takes(pp))
d2 = bytearray(s05); d2[16585] ^= 0xFF  # KO source of take@16623 d38
o2 = enc(OP, bytes(d2))
print("s05 KO@16585 o-blks:", blks(o2), "o-takes:", takes(o2))
d3 = bytearray(s05); d3[16623] ^= 0xFF  # KO query head of take@16623
o3 = enc(OP, bytes(d3))
print("s05 KO@16623 o-blks:", blks(o3), "o-takes:", takes(o3))

# unowned triage
for vec in ("s14-n32768-alphabet-0xe09.bin", "s15-n262144-alphabet-0xe09.bin", "s07-n4095-alphabet-0xe09.bin"):
    d = load(vec)
    ob = enc(OP, d); pb = enc(PB, d)
    fd = firstdiv(ob, pb)
    print(f"== {vec[:12]} n={len(d)} olen={len(ob)} plen={len(pb)} firstdiv={fd}")
    print(f"  oblk={blks(ob)}")
    print(f"  pblk={blks(pb)}")
    print(f"  o-takes={takes(ob)}")
    print(f"  p-takes={takes(pb)}")
    lo, hi = 2, len(d)
    while lo < hi:
        mid = (lo + hi) // 2
        if enc(OP, d[:mid]) != enc(PB, d[:mid]):
            hi = mid
        else:
            lo = mid + 1
    oo = enc(OP, d[:lo]); pp = enc(PB, d[:lo])
    print(f"  onset n={lo}: o={blks(oo)} p={blks(pp)} {'IDENT' if oo==pp else 'DIV@'+str(firstdiv(oo,pp))}")
