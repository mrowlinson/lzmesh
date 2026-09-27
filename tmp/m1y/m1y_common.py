#!/usr/bin/env python3
"""m1y_common: memo-Y black-box harness (own code, behavior-only). ZERO port/src."""
import struct, subprocess, sys, os, hashlib
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/m1")
sys.path.insert(0, R + "/tmp/wt-t2-e05/tmp")
from takedec_m1 import decode_takes2 as _dec1
try:
    from takedec3 import decode_takes2 as _dec3
except Exception:
    _dec3 = None

def decode_takes2(b, cpos0=1):
    if _dec3 is not None:
        try:
            return _dec3(b, cpos0)
        except Exception:
            pass
    return _dec1(b)
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
PB = [R + "/tmp/wt-y-s07small/port/port_cli", "enc"]  # c64ea926 base, p2397 verified; main port_cli stale
VDIR = R + "/tmp/verify-x/m8-full/vectors/"
VHOLD = R + "/tmp/verify-x/m8-hold/vectors/"

def enc(cli, d, sel="e09", env=None):
    e = dict(os.environ)
    for k in ("LZMESH_F2_KEYED", "LZMESH_F3_STOREG", "LZMESH_WC_TC2N",
              "LZMESH_YF_L9CUT", "VEB_TC"):
        e.pop(k, None)
    if env:
        e.update(env)
    p = subprocess.run(cli + [sel], input=d, capture_output=True, timeout=600, env=e)
    assert p.returncode == 0, (cli, sel, p.returncode, p.stderr[:200])
    return p.stdout

def split(b):
    out = []
    off = 0
    while off < len(b):
        t = b[off]
        if t == 0xFF:
            out.append(("END", off, 1, 0)); off += 1; break
        elif t == 0x00:
            ds = struct.unpack_from("<I", b, off + 1)[0]
            out.append(("RAW", off, 5 + ds, ds)); off += 5 + ds
        elif t == 0x01:
            ds, bo, fo = struct.unpack_from("<IHH", b, off + 1)
            out.append(("COMP", off, fo + 10, ds, bo, fo)); off += fo + 10
        else:
            out.append((f"BAD{t:02x}", off, len(b) - off, 0)); break
    return out

def mb_takes(encbytes):
    blks = split(encbytes)
    out = []
    base = 0
    for i, blk in enumerate(blks):
        if blk[0] == "END":
            break
        if blk[0] != "COMP":
            base += blk[3]; continue
        _, off, ln, ds = blk[0], blk[1], blk[2], blk[3]
        r = decode_takes2(encbytes[off:off + ln] + b"\xff")
        c = 1 if i == 0 else 1
        for (run, mlen, dd, isn, slot) in r["takes"]:
            c += run
            out.append((base + c, run, mlen, dd, isn, slot, i))
            c += mlen
        base += ds
    return out, blks

def lcp_at(d, a, b, cap=64):
    n = 0
    while n < cap and a + n < len(d) and b + n < len(d) and d[a+n] == d[b+n]:
        n += 1
    return n

def atlas(d, Q, back=4000, lenmin=3, cap=64):
    cands = []
    lo = max(0, Q - back)
    for S in range(lo, Q):
        L = lcp_at(d, S, Q, cap)
        if L >= lenmin:
            cands.append((L, Q - S, S))
    cands.sort(reverse=True)
    return cands

def ko_vals(d, pos, vals=(0x00, 0x51, 0xA7, 0x01, 0xFF)):
    o = d[pos]
    return [v for v in vals if v != o]

def sha(b):
    return hashlib.sha256(b).hexdigest()[:16]

def ndivs(a, b):
    return sum(1 for x, y in zip(a, b) if x[:4] != y[:4]) + abs(len(a) - len(b))

def firstdivs(ot, pt, n=8):
    return [i for i, (a, b) in enumerate(zip(ot, pt)) if a[:4] != b[:4]][:n]

def has_take(takes, Q, S=None, mlen=None):
    for t in takes:
        M, run, ml, dd = t[0], t[1], t[2], t[3]
        if M == Q and (S is None or M - dd == S) and (mlen is None or ml == mlen):
            return t
    return None

def takes_from_S(takes, S):
    return [(M, run, ml, dd) for (M, run, ml, dd, i, s, b) in takes if M - dd == S]

def load_vec(name, hold=False):
    return bytes(open((VHOLD if hold else VDIR) + name, "rb").read())

def show(takes, lo=0, hi=10**9):
    for i, t in enumerate(takes):
        M, run, ml, dd = t[0], t[1], t[2], t[3]
        if M < lo or M > hi:
            continue
        print(f"  t{i}: m={M} run={run} len={ml} d={dd} src={M-dd} new={t[4]}")
