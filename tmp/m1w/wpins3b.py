#!/usr/bin/env python3
"""M1W bed3b: takes detail + onset shapes for w-pins-3."""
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

def blk_of(t, off):
    p = 0
    for i, x in enumerate(t):
        if x[0] == "END":
            return ("END", off - p)
        ln = (5 + x[1]) if x[0] == "RAW" else (10 + x[3])
        if off < p + ln:
            return (i, off - p)
        p += ln
    return ("PAST", None)

for vec, ons in (("s05-n65537-alphabet-0xe09.bin", 16382), ("s09-n262144-alphabet-0xe09.bin", 236506)):
    d = load(vec)
    ob = enc(OP, d); pb = enc(PB, d)
    ot = blks(ob); pt = blks(pb)
    fd = firstdiv(ob, pb)
    print(f"== {vec[:12]} full: firstdiv={fd} -> oblk{blk_of(ot, fd)} pblk{blk_of(pt, fd)}")
    print(f"  ofull={ot}")
    print(f"  pfull={pt}")
    to, _ = mb_takes(encbytes=ob); tp, _ = mb_takes(encbytes=pb)
    print(f"  o-takes({len(to)}): {to}")
    print(f"  p-takes({len(tp)}): {tp}")
    oo = enc(OP, d[:ons]); pp = enc(PB, d[:ons])
    print(f"  onset n={ons}: o={blks(oo)} p={blks(pp)} {'IDENT' if oo==pp else 'DIV@'+str(firstdiv(oo,pp))}")
    oo1 = enc(OP, d[:ons-1]); pp1 = enc(PB, d[:ons-1])
    print(f"  n-1={ons-1}: {'IDENT' if oo1==pp1 else 'DIV@'+str(firstdiv(oo1,pp1))}")
