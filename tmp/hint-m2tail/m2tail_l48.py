#!/usr/bin/env python3
"""M2TAIL lane-4-8: decline-site takes + entry-leg + feature table.
Sites: port takes with src in pair sets where oracle differs/lit.
Black-box: oracle_probe + port_cli + takedec3 + input bytes."""
import struct, subprocess, sys, glob
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/wt-t2-e05/tmp")
from takedec3 import decode_takes2
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
PP = [R + "/tmp/wt-lane-4/build/port_cli", "enc"]
VD = R + "/tmp/byteexact/rescore-t/vectors"

def enc(cli, sel, data):
    p = subprocess.run(cli + [sel], input=data, capture_output=True, timeout=300)
    assert p.returncode == 0, p.stderr[:200]
    return p.stdout

def split(b):
    out = []; off = 0
    while off < len(b):
        t = b[off]
        if t == 0xFF:
            out.append(("END", off, 1, 0)); off += 1; break
        elif t == 0x00:
            ds = struct.unpack_from("<I", b, off + 1)[0]
            out.append(("RAW", off, 5 + ds, ds)); off += 5 + ds
        elif t == 0x01:
            ds, bo, fo = struct.unpack_from("<IHH", b, off + 1)
            out.append(("COMP", off, fo + 10, ds)); off += fo + 10
        else:
            out.append(("BAD", off, len(b) - off, 0)); break
    return out

def mb_takes(st):
    out = []; base = 0
    for bi, (typ, off, ln, ds) in enumerate(split(st)):
        if typ == "END":
            break
        if typ != "COMP":
            base += ds; continue
        r = decode_takes2(st[off:off + ln] + b"\xff", 1 if bi == 0 else 0)
        c = 1 if bi == 0 else 0
        for (run, ml, d, isn, slot) in r["takes"]:
            c0 = c
            c += run
            out.append((base + c0, run, ml, d, isn, slot, bi))
            c += ml
        base += ds
    return out

def covering(T, pos):
    for i, t in enumerate(T):
        if t[0] <= pos < t[0] + t[1] + t[2]:
            q = t[0] + t[1]
            region = "LIT" if pos < q else f"MATCH-off{pos - q}"
            return i, t, region
    return None, None, "NONE"

def lcp(a, i, j):
    n = 0; la = len(a)
    while i + n < la and j + n < la and a[i + n] == a[j + n]:
        n += 1
    return n

CELLS = {
    "s08-n1025-alphabet-0xe09.bin": {129, 510, 209, 329},
    "s07-n4095-alphabet-0xe09.bin": {1060, 1113},
    "s03-n16384-alphabet-0xe09.bin": {662, 1653},
    "s13-n65535-alphabet-0xe09.bin": {332, 775},
    "s05-n65537-alphabet-0xe09.bin": {170, 1088},
    "s07-n65535-alphabet-0xe09.bin": {915, 922, 10106},
    "s15-n16384-alphabet-0xe09.bin": {1323},
    "s04-n100000-alphabet-0xe09.bin": {30638},
}
for bn, targets in CELLS.items():
    data = open(f"{VD}/{bn}", "rb").read()
    To = mb_takes(enc(OP, "e09", data))
    Tp = mb_takes(enc(PP, "e09", data))
    qo = {t[0] + t[1]: t for t in To}
    qp = {t[0] + t[1]: t for t in Tp}
    print(f"== {bn} takes o/p={len(To)}/{len(Tp)}")
    # port takes reading targets + oracle side at same Q
    for t in Tp:
        Q = t[0] + t[1]
        if Q - t[3] in targets:
            o = qo.get(Q)
            print(f"   port {t} src={Q - t[3]} oracle@Q={o}")
    for t in To:
        Q = t[0] + t[1]
        if Q - t[3] in targets:
            p = qp.get(Q)
            if p is None or p[:6] != t[:6]:
                print(f"   oracle {t} src={Q - t[3]} port@Q={p}")
    # covering-take context per target (oracle takes)
    for s in sorted(targets):
        i, t, region = covering(To, s)
        e = ""
        if t is not None:
            e = f"take#{i}(m{t[0]},r{t[1]},l{t[2]},d{t[3]},new{t[4]},slot{t[5]}) {region}"
        print(f"   pos{s}: {e if e else 'UNCOVERED'}")
