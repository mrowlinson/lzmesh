#!/usr/bin/env python3
"""M2TAIL merge4-1/4-2: merged port (f006f4ef) vs oracle on named cells.
Black-box: oracle_probe + port_cli binaries + takedec3 + input bytes. No port/src.
Cells: s00-n4096-alphabet e05+e09; s06-n65536-alphabet e09; s06-n262144-sparse e09.
Arms: oracle, base-tip (wt-lane-4), merged (wt-m2tail-merge4)."""
import struct, subprocess, sys, json, glob, hashlib
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/wt-t2-e05/tmp")
from takedec3 import decode_takes2
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
BP = [R + "/tmp/wt-lane-4/build/port_cli", "enc"]
MP = [R + "/tmp/wt-m2tail-merge4/build/port_cli", "enc"]
VDIR = R + "/tmp/verify-s/head-full/vectors"

def enc(cli, sel, data):
    p = subprocess.run(cli + [sel], input=data, capture_output=True, timeout=300)
    assert p.returncode == 0, (cli, sel, p.stderr[:200])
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
    out = []; base = 0; decerr = 0
    for bi, (typ, off, ln, ds) in enumerate(split(st)):
        if typ == "END":
            break
        if typ != "COMP":
            base += ds; continue
        try:
            r = decode_takes2(st[off:off + ln] + b"\xff", 1 if bi == 0 else 0)
        except Exception:
            decerr += 1; base += ds; continue
        c = 1 if bi == 0 else 0
        for (run, ml, d, isn, slot) in r["takes"]:
            c += run
            out.append((base + c, run, ml, d, isn, slot, bi))
            c += ml
        base += ds
    return out, decerr

def first_take_div(To, Tp):
    n = min(len(To), len(Tp))
    for k in range(n):
        if To[k][:6] != Tp[k][:6]:
            return k, To[k], Tp[k]
    if len(To) != len(Tp):
        k = n
        return k, To[k] if k < len(To) else None, Tp[k] if k < len(Tp) else None
    return None, None, None

def divbytes(a, b):
    n = min(len(a), len(b)); idx = [i for i in range(n) if a[i] != b[i]]
    return idx, abs(len(a) - len(b))

CELLS = [
    ("s00-n4096-alphabet-0xe05.bin", "e05"),
    ("s00-n4096-alphabet-0xe09.bin", "e09"),
    ("s06-n65536-alphabet-0xe09.bin", "e09"),
    ("s06-n262144-sparse-0xe09.bin", "e09"),
]
for bn, sel in CELLS:
    data = open(f"{VDIR}/{bn}", "rb").read()
    o = enc(OP, sel, data); b = enc(BP, sel, data); m = enc(MP, sel, data)
    To, eo = mb_takes(o); Tb, eb = mb_takes(b); Tm, em = mb_takes(m)
    ho = hashlib.sha256(o).hexdigest()[:16]; hb = hashlib.sha256(b).hexdigest()[:16]
    hm = hashlib.sha256(m).hexdigest()[:16]
    print(f"== {bn} inlen={len(data)}")
    print(f"   o_sha={ho} b_sha={hb} m_sha={hm} o==b:{o==b} o==m:{o==m} b==m:{b==m}")
    print(f"   takes o/b/m={len(To)}/{len(Tb)}/{len(Tm)} decerr={eo}/{eb}/{em}")
    if o != b:
        k, to, tp = first_take_div(To, Tb)
        print(f"   base-firstdiv k={k} o={to} p={tp}")
        idx, tail = divbytes(o, b)
        print(f"   base-divbytes n={len(idx)} head={idx[:8]} tail={tail} olen={len(o)} blen={len(b)}")
    if o != m:
        k, to, tp = first_take_div(To, Tm)
        print(f"   merg-firstdiv k={k} o={to} p={tp}")
        idx, tail = divbytes(o, m)
        print(f"   merg-divbytes n={len(idx)} head={idx[:8]} tail={tail} mlen={len(m)}")
    else:
        print(f"   MERGED-IDENT")
