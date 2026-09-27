#!/usr/bin/env python3
"""z-duel b10: W-gate retest at TC4 (knock-on-filtered W9TAKE census)."""
import sys, subprocess, os, re
from collections import Counter
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes
OP = R + "/tmp/portrepo/oracle_probe"
PB = R + "/tmp/wt-z-duel/port/port_cli"
VDIR = R + "/tmp/z-e09finder/full-ship/vectors/"
VOLD = R + "/tmp/verify-v/merged-full/vectors/"

def enc_trace(cli, d, sel, env):
    e = dict(os.environ); e.update(env)
    p = subprocess.run([cli, "enc", sel], input=d, capture_output=True, timeout=300, env=e)
    assert p.returncode == 0, p.stderr[:200]
    return p.stdout, p.stderr.decode(errors="replace")

def role_of(To, b):
    for (m, run, ml, d, *_) in To:
        if m <= b < m + run + ml:
            o = b - m
            if b < m + run:
                return "LIT-off%d" % o
            return "MSTART" if o == run else "INT-off%d" % (o - run)
    return "NONE"

CELLS = ["s03-n16384-alphabet-0xe09.bin", "s04-n100000-alphabet-0xe09.bin",
         "s07-n65535-alphabet-0xe09.bin", "s09-n16384-alphabet-0xe09.bin",
         "s12-n65536-alphabet-0xe09.bin"]
pat = re.compile(r"pos=(\d+) young=(\d+) win=(\d+) depth=(\d+) len=(\d+)")
for name in CELLS:
    d = open(VDIR + name, "rb").read()
    To, _ = mb_takes(enc(OP, d, "e09"))
    Ts, _ = mb_takes(enc(PB, d, "e09"))
    _, err = enc_trace(PB, d, "e09", {"LZMESH_W9_QPICK": "1", "LZMESH_W9_TAKETRACE": "1"})
    Tw, _ = mb_takes(enc(PB, d, "e09", {"LZMESH_W9_QPICK": "1"}))
    # firstdiv M between stock and w9 (validity frontier)
    fm = None
    for a, b in zip(Ts, Tw):
        if a[:4] != b[:4]:
            fm = min(a[0], b[0])
            break
    omap = {}
    cover = {}
    for (m, run, ml, dd, *_) in To:
        omap[m + run] = (m + run - dd, ml)
        for b in range(m, m + run + ml):
            cover[b] = (m, run, ml, dd)
    sites = set()
    for ln in err.splitlines():
        m = pat.search(ln)
        if m:
            sites.add(tuple(map(int, m.groups())))
    gate = Counter()
    nvalid = 0
    takew = []
    for Q, Y, W, dep, ln in sorted(sites):
        if fm is not None and Q >= fm:
            continue
        nvalid += 1
        c = cover.get(Q)
        if c is None:
            v = "OOR"
        else:
            m, run, ml, dd = c
            if Q == m + run:
                o = omap[Q]
                v = "TAKE-W" if o[0] == W else "TAKE-D"
                if v == "TAKE-W":
                    takew.append(Q)
            elif Q < m + run:
                v = "LIT"
            else:
                v = "INT"
        yr = role_of(To, Y)
        yc = "MSTART" if yr == "MSTART" else ("LIT" if yr.startswith("LIT") else ("INT1" if yr == "INT-off1" else "INTn"))
        gate[(yc, dep, ln, v)] += 1
    print(f"== {name.split('-')[0]} sites={len(sites)} valid={nvalid} frontierM={fm}")
    print(f"   TAKE-W Qs: {takew}")
    for k in sorted(gate):
        if k[2] >= 4 or k[3] == "TAKE-W":
            print(f"   {k}: {gate[k]}")
print("done")
