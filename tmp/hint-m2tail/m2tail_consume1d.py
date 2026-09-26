#!/usr/bin/env python3
"""M2TAIL consume-1d: entry-leg census per direct row (no surgery).
Per row: H3 (3B head) sharing Q/so/sp; writers of H3 in [:Q] (younger-than-so?);
dp in recents@Q?; s10 H7 younger-writer census. ~5 oracle encs."""
import struct, subprocess, sys, json, glob
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/wt-t2-e05/tmp")
from takedec3 import decode_takes2
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
VDIRS = [R + "/tmp/umerge2/full/vectors", R + "/tmp/byteexact/rescore-t/vectors",
         R + "/tmp/verify-s/head-full/vectors", R + "/tmp/verify-s/head-hold/vectors"]

def enc(sel, data):
    p = subprocess.run(OP + [sel], input=data, capture_output=True, timeout=300)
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

def findvec(bn):
    for vd in VDIRS:
        g = glob.glob(vd + "/" + bn)
        if g:
            return g[0]
    return None

def occs(data, H, hi):
    out = []; i = data.find(H, 0, hi)
    while i != -1:
        out.append(i); i = data.find(H, i + 1, hi)
    return out

rows = [json.loads(l) for l in open(R + "/tmp/hint-m2t/q6_ties.jsonl")]
direct = [r for r in rows if r["tb_do"] is not None and r["tb_dp"] is not None]
for r in direct:
    bn, sel = r["cell"], r["sel"]
    m, run, ln, do, dp = r["m"], r["run"], r["len"], r["do"], r["dp"]
    Q = m + run
    so, sp = Q - do, Q - dp
    data = open(findvec(bn), "rb").read()
    H3 = bytes(data[Q:Q + 3])
    share_so = bytes(data[so:so + 3]) == H3
    share_sp = bytes(data[sp:sp + 3]) == H3
    w = occs(data, H3, Q)
    younger = [x for x in w if x > so]
    print(f"{bn} Q={Q} L={ln} do={do}@so{so} dp={dp}@sp{sp} newo={r['newo']} slot={r['sloto']}")
    print(f"   H3={H3.hex()} share_so={share_so} share_sp={share_sp} nwriters={len(w)} nyounger={len(younger)} maxyounger={max(younger) if younger else None}")
    print(f"   recents@Q={r['recent']} dp_in_recents={dp in r['recent']}")
To = None
# s10 H7 census
d = open(findvec("s10-n100000-alphabet-0xe09.bin"), "rb").read()
H7 = bytes(d[19807:19814])
w7 = occs(d, H7, 19807)
print(f"s10 H7={H7.hex()} nwriters={len(w7)} writers={w7}")
print(f"   younger-than-19743: {[x for x in w7 if x > 19743]}")
print(f"   H7@19694={bytes(d[19694:19701]).hex()} H7@19743={bytes(d[19743:19750]).hex()} H7@19801={bytes(d[19801:19808]).hex()}")
