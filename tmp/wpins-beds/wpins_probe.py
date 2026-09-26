#!/usr/bin/env python3
"""w-pins: pin-cell takes/divs dump (oracle vs w-pins port)."""
import struct, subprocess, sys, hashlib
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/port/tests/battery")
sys.path.insert(0, R + "/tmp/m1")
from battery import corpus_for_seed
from takedec_m1 import decode_takes2

ORACLE = [R + "/tmp/portrepo/oracle_probe"]
PORT = [R + "/tmp/wt-w-pins/port/port_cli"]

def enc(cli, d, e):
    p = subprocess.run(cli + ["enc", e], input=d, capture_output=True, timeout=300)
    assert p.returncode == 0, (cli, e, p.returncode, p.stderr[:200])
    return p.stdout

def blks(b):
    out = []; offs = []; p = 0
    while p < len(b):
        if b[p] == 0xFF:
            break
        if b[p] == 0x00:
            ds = struct.unpack_from("<I", b, p + 1)[0]
            out.append(("RAW", ds)); offs.append((p, 5 + ds)); p += 5 + ds
        elif b[p] == 0x01:
            ds, bo, fo = struct.unpack_from("<IHH", b, p + 1)
            out.append(("COMP", ds, bo, fo)); offs.append((p, fo + 10)); p += fo + 10
        else:
            out.append(("BAD",)); break
    return out, offs

def sha(b):
    return hashlib.sha256(b).hexdigest()[:16]

def get(seed, want):
    for iid, b in corpus_for_seed(seed, "full"):
        if want in iid:
            return bytes(b), iid
    raise AssertionError(want)

def alltakes(b):
    t, offs = blks(b)
    tk = []
    for (typ, *rest), (p, l) in zip(t, offs):
        if typ == "COMP":
            try:
                dd = decode_takes2(b[p:p + l + 1])
                tk.append(dd["takes"])
            except Exception as e:
                tk.append([("UNDEC", str(e)[:60])])
        else:
            tk.append([])
    return t, tk

CELLS = [
    (6, "n65536-alphabet", "e09"),
    (1, "n100000-sparse", "e01"),
    (16, "n9999-alphabet", "e09"),
    (5, "n65537-alphabet", "e09"),
    (11, "n4097-alphabet", "e09"),
    (9, "n262144-alphabet", "e09"),
]

for seed, want, sel in CELLS:
    d, iid = get(seed, want)
    o = enc(ORACLE, d, sel)
    p = enc(PORT, d, sel)
    print("=" * 70)
    print(iid, sel, "n=%d" % len(d), "olen=%d %s plen=%d %s %s" % (
        len(o), sha(o), len(p), sha(p), "IDENT" if o == p else "DIV"))
    ot, otk = alltakes(o)
    pt, ptk = alltakes(p)
    print("  oblk:", [(x[0], x[1]) for x in ot])
    print("  pblk:", [(x[0], x[1]) for x in pt])
    # firstdiv byte offset
    fd = next((i for i in range(min(len(o), len(p))) if o[i] != p[i]), None)
    print("  firstdiv:", fd)
    for bi, (a, b) in enumerate(zip(otk, ptk)):
        if a != b:
            print("  blk%d takes: o%d p%d" % (bi, len(a), len(b)))
            for i, (x, y) in enumerate(zip(a, b)):
                if x != y:
                    print("    t%d o%s p%s" % (i, x, y))
                    if i > 6:
                        print("    ..."); break
            if len(a) != len(b):
                print("    len-div: o%d p%d" % (len(a), len(b)))
                longer, tag = (a, "o") if len(a) > len(b) else (b, "p")
                for i in range(min(len(a), len(b)), min(len(a), len(b)) + 4):
                    if i < len(longer):
                        print("    t%d %s%s" % (i, tag, longer[i]))
            break
    else:
        if otk == ptk:
            print("  takes IDENT all blks (pads/encoding-level div)")
