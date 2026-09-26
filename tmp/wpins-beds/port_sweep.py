#!/usr/bin/env python3
"""w-pins: port prefix sweep at div pos C. Does port EVER take the long match?"""
import struct, subprocess, sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/port/tests/battery"); sys.path.insert(0, R + "/tmp/m1")
from battery import corpus_for_seed
from takedec_m1 import decode_takes2
PORT = [R + "/tmp/wt-w-pins/port/port_cli"]
def enc(d, e):
    p = subprocess.run(PORT + ["enc", e], input=d, capture_output=True, timeout=300)
    assert p.returncode == 0, p.returncode
    return p.stdout
def blks(b):
    out = []; offs = []; p = 0
    while p < len(b):
        if b[p] == 0xFF: break
        if b[p] == 0x00:
            ds = struct.unpack_from("<I", b, p + 1)[0]
            out.append(("RAW", ds)); offs.append((p, 5 + ds)); p += 5 + ds
        elif b[p] == 0x01:
            ds, bo, fo = struct.unpack_from("<IHH", b, p + 1)
            out.append(("COMP", ds, bo, fo)); offs.append((p, fo + 10)); p += fo + 10
        else: break
    return out, offs
def get(seed, want):
    for iid, b in corpus_for_seed(seed, "full"):
        if want in iid: return bytes(b), iid
    raise AssertionError(want)
def take_at(b, C):
    """Find take covering 0-based pos C. Returns (blk, idx, take, m0)."""
    t, offs = blks(b)
    base = 0
    for bi, (typ, *rest) in enumerate(t):
        if typ != "COMP":
            base += rest[0]; continue
        p0, l0 = offs[bi]
        try:
            tk = decode_takes2(b[p0:p0 + l0 + 1])["takes"]
        except Exception as e:
            return ("UNDEC", bi, str(e)[:40], None)
        eff = base - bi  # block-overlap correction (mapcheck: blk1+ shift -1)
        cpos = 1
        for i, (run, mlen, dd, isnew, slot) in enumerate(tk):
            m0 = eff + cpos + run
            span0 = eff + cpos  # lit run starts here
            if span0 <= C < m0 + mlen:
                return (bi, i, (run, mlen, dd, isnew, slot), m0)
            cpos += run + mlen
        base += rest[0]
    return (None, None, None, None)
CELLS = [
    (1, "n100000-sparse", "e01", 33294, 180),
    (11, "n4097-alphabet", "e09", 1088, 4),
    (6, "n65536-alphabet", "e09", 1610, 4),
    (16, "n9999-alphabet", "e09", 301, 4),
]
for seed, want, sel, C, M in CELLS:
    d, iid = get(seed, want)
    print("==", iid, sel, "C=%d M=%d" % (C, M))
    for n in [C + M + 1, C + 50, C + 500, C + 2000, len(d)]:
        if n > len(d): continue
        if n <= C: continue
        b = enc(d[:n], sel)
        bi, i, tk, m0 = take_at(b, C)
        print("  n=%6d take@C: blk=%s idx=%s %s m0=%s" % (n, bi, i, tk, m0))
