#!/usr/bin/env python3
"""M0 common: oracle/port enc + block-aware takes (cpos 1-based takes)."""
import subprocess, os, struct, sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/m1")
from takedec_m1 import decode_takes2
VDIR = R + "/tmp/byteexact/rescore-t/vectors"
OPROBE = R + "/tmp/portrepo/oracle_probe"
PCLI = R + "/build/port_cli"

def split(b):
    off = 0; out = []
    while off < len(b):
        t = b[off]
        if t == 0xFF: out.append(b[off:off+1]); off += 1; break
        if t == 0x00:
            ds = struct.unpack_from('<I', b, off+1)[0]
            out.append(b[off:off+5+ds]); off += 5+ds; continue
        ds, bo, fo = struct.unpack_from('<IHH', b, off+1)
        out.append(b[off:off+fo+10]); off += fo+10
    return out

def enc(cli, data, extra=None):
    e = dict(os.environ); e.update(extra or {})
    p = subprocess.run(cli, input=data, capture_output=True, timeout=300, env=e)
    assert p.returncode == 0, (cli, p.returncode, p.stderr[:200])
    return p.stdout

def oenc(data, sel="e09"):
    return enc([OPROBE, "enc", sel], data)

def penc(data, sel="e09", extra=None):
    return enc([PCLI, "enc", sel], data, extra)

def all_takes(blob, nm=""):
    out = []; cpos = 1
    for bi, blk in enumerate(split(blob)):
        if blk[0] == 0xFF: break
        if blk[0] == 0x00:
            cpos += struct.unpack_from('<I', blk, 1)[0]; continue
        try:
            tk = decode_takes2(blk + b'\xff')['takes']
        except Exception as e:
            print(f"{nm} blk{bi} DECERR {e} cpos_end={cpos}"); break
        for (run, ml, d, new, slot) in tk:
            out.append((cpos, run, ml, d, new))
            cpos += run + ml
    return out

def sha8(b):
    import hashlib
    return hashlib.sha256(b).hexdigest()[:16]

def lcp(a, i, j, n=None):
    n = len(a) if n is None else n
    k = 0
    while i+k < n and j+k < n and a[i+k] == a[j+k]:
        k += 1
    return k

def show(takes, lo=0, hi=10**9):
    for i, t in enumerate(takes):
        m, run, ml, d, nw = t
        if m < lo or m > hi: continue
        print(f"  t{i}: m={m} run={run} len={ml} d={d} src={m+run-d} new={nw}")
