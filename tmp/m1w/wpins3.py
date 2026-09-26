#!/usr/bin/env python3
"""M1W bed for QUESTION-w-pins-3: s05-cut onset/path + s09-blk5 div onset/shape + takes."""
import struct, subprocess, sys, hashlib
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/hint-um1")
from u_mb import mb_takes
OP = R + "/tmp/portrepo/oracle_probe"
PB = R + "/port/port_cli"  # base lane-4 binary, rebuilt 11:24, 3/3 p_sha match
def bt(b):
    return [(x[0], x[1] if len(x) > 1 else None) for x in blks(b)]

def enc(cli, d, sel):
    p = subprocess.run([cli, "enc", sel], input=d, capture_output=True, timeout=300)
    assert p.returncode == 0, (cli, p.returncode, p.stderr[:150])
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
            out.append(("BAD", b[p])); break
    return out

def sha(b):
    return hashlib.sha256(b).hexdigest()[:16]

def firstdiv(a, b):
    return next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), None if len(a) == len(b) else min(len(a), len(b)))

def load(vec):
    return bytes(open(R + "/tmp/verify-v/merged-full/vectors/" + vec, "rb").read())

def takes_of(b, tag):
    try:
        t, bl = mb_takes(encbytes=b)
        return f"{tag}: ntakes={len(t)} blks={[(x[0], x[3]) for x in bl]}"
    except Exception as e:
        return f"{tag}: TAKES-FAIL {str(e)[:100]}"

# ---- s05-n65537 e09 ----
s05 = load("s05-n65537-alphabet-0xe09.bin")
print("== s05 full ==")
ob = enc(OP, s05, "e09"); pb = enc(PB, s05, "e09")
print("olen", len(ob), sha(ob), "plen", len(pb), sha(pb), "firstdiv", firstdiv(ob, pb))
print("oblk", bt(ob))
print("pblk", bt(pb))
print(takes_of(ob, "s05-o"), "|", takes_of(pb, "s05-p"))
print("== s05 prefix path ==")
for n in (49153, 49154, 50000, 55000, 60000, 65537):
    d = s05[:n]
    oo = enc(OP, d, "e09"); pp = enc(PB, d, "e09")
    print(f"n={n} o={bt(oo)} p={bt(pp)} {'IDENT' if oo==pp else 'DIV@'+str(firstdiv(oo,pp))}")
# bisect oracle 3-block onset + byte-div onset
def bis_onset(d, sel, pred, lo, hi):
    while lo < hi:
        mid = (lo + hi) // 2
        if pred(d[:mid], sel):
            hi = mid
        else:
            lo = mid + 1
    return lo
o3 = bis_onset(s05, "e09", lambda x, s: len([t for t in blks(enc(OP, x, s)) if t[0] in ("RAW", "COMP")]) >= 3, 49154, 65537)
print("s05 oracle-3blk-onset n=", o3, "o=", bt(enc(OP, s05[:o3], "e09")))
od = bis_onset(s05, "e09", lambda x, s: enc(OP, x, s) != enc(PB, x, s), 2, 65537)
print("s05 byte-div-onset n=", od)

# ---- s09-n262144 e09 ----
s09 = load("s09-n262144-alphabet-0xe09.bin")
print("== s09 full ==")
ob = enc(OP, s09, "e09"); pb = enc(PB, s09, "e09")
print("olen", len(ob), sha(ob), "plen", len(pb), sha(pb), "firstdiv", firstdiv(ob, pb))
obt = blks(ob); pbt = blks(pb)
print("oblk", bt(ob))
print("oblk-full", obt)
print("pblk", bt(pb))
print("pblk-full", pbt)
print(takes_of(ob, "s09-o"), "|", takes_of(pb, "s09-p"))
od = bis_onset(s09, "e09", lambda x, s: enc(OP, x, s) != enc(PB, x, s), 2, 262144)
print("s09 byte-div-onset n=", od)
# blk5 input start = sum ds blk0..4
ds = [x[1] for x in obt if x[0] in ("RAW", "COMP")]
b5in = sum(ds[:5])
print("s09 blk5 input-start=", b5in, "ds=", ds)
crop = s09[b5in:]
oc = enc(OP, crop, "e09"); pc = enc(PB, crop, "e09")
print(f"s09 crop[{b5in}:] n={len(crop)} o={bt(oc)} p={bt(pc)} {'IDENT' if oc==pc else 'DIV@'+str(firstdiv(oc,pc))}")
# also crop with 1KB left context
crop2 = s09[b5in-1024:]
oc2 = enc(OP, crop2, "e09"); pc2 = enc(PB, crop2, "e09")
print(f"s09 crop[{b5in-1024}:] n={len(crop2)} {'IDENT' if oc2==pc2 else 'DIV@'+str(firstdiv(oc2,pc2))}")
