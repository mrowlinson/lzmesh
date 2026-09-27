#!/usr/bin/env python3
"""y0: s07-n4095 e09 repro across arms (oracle/base/TC2N/TC4). takes/divs/bytes."""
import struct, subprocess, sys, os, hashlib
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
W = R + "/tmp/wt-y-s07small"
sys.path.insert(0, R + "/tmp/wt-t2-e05/tmp")
from takedec3 import decode_takes2
OP = R + "/tmp/portrepo/oracle_probe"
PB = W + "/port/port_cli"
TC2 = R + "/tmp/wt-x-tc2rework/port/port_cli"
VDIR = R + "/tmp/verify-x/m8-full/vectors/"

def enc(cli, d, sel="e09", env=None):
    e = dict(os.environ)
    for k in ("LZMESH_F2_KEYED", "LZMESH_F3_STOREG"):
        e.pop(k, None)
    if env:
        e.update(env)
    p = subprocess.run([cli, "enc", sel], input=d, capture_output=True,
                       timeout=300, env=e)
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
        typ = blk[0]
        if typ == "END":
            break
        if typ != "COMP":
            base += blk[3]; continue
        _, off, ln, ds = blk[0], blk[1], blk[2], blk[3]
        r = decode_takes2(encbytes[off:off + ln] + b"\xff", 1 if i == 0 else 0)
        c = 1 if i == 0 else 0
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

def ndivs(a, b):
    return sum(1 for x, y in zip(a, b) if x[:4] != y[:4]) + abs(len(a) - len(b))

def firstdivs(ot, pt, n=6):
    return [i for i, (a, b) in enumerate(zip(ot, pt)) if a[:4] != b[:4]][:n]

def sha(b):
    return hashlib.sha256(b).hexdigest()[:16]

d = bytes(open(VDIR + "s07-n4095-alphabet-0xe09.bin", "rb").read())
print(f"input n={len(d)}")
arms = {
    "oracle": enc(OP, d),
    "base": enc(PB, d),
    "tc2n": enc(TC2, d),
    "tc2n-stock": enc(TC2, d, env={"LZMESH_WC_TC2N": "0"}),
    "tc4": enc(TC2, d, env={"LZMESH_VEB_TC": "4"}),
}
for nm, b in arms.items():
    print(f"{nm}: len={len(b)} sha={sha(b)}")
takes = {}
for nm, b in arms.items():
    t, blks = mb_takes(b)
    takes[nm] = t
    print(f"{nm}: ntakes={len(t)} blks={[(x[0], x[3] if len(x) > 3 else None) for x in blks]}")
ot = takes["oracle"]
for nm in ("base", "tc2n", "tc2n-stock", "tc4"):
    print(f"oracle-vs-{nm}: ndiv={ndivs(ot, takes[nm])} fd={firstdivs(ot, takes[nm], 8)}")
# takes around #15 and #115 all arms
for idx in (15, 16, 114, 115, 116):
    row = []
    for nm in ("oracle", "base", "tc2n", "tc4"):
        t = takes[nm]
        row.append(f"{nm}#{idx}=" + (str(t[idx][:6]) if idx < len(t) else "NONE"))
    print(" | ".join(row))
# verify stock arm == base bytes?
print("base==tc2n-stock bytes:", arms["base"] == arms["tc2n-stock"])
print("oracle==tc4 bytes:", arms["oracle"] == arms["tc4"])
