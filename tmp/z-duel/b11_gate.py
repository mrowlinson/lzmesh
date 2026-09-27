#!/usr/bin/env python3
"""z-duel b11: stock-parse gate census (young-diff sites x oracle verdict)."""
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
    for (m, run, ml, dd, *_) in To:
        if m <= b < m + run + ml:
            o = b - m
            if b < m + run:
                return "LIT-off%d" % o
            return "MSTART" if o == run else "INT-off%d" % (o - run)
    return "NONE"

CELLS = [(VDIR + "s03-n16384-alphabet-0xe09.bin", "s03"), (VDIR + "s04-n100000-alphabet-0xe09.bin", "s04"),
         (VDIR + "s07-n65535-alphabet-0xe09.bin", "s07"), (VDIR + "s09-n16384-alphabet-0xe09.bin", "s09"),
         (VDIR + "s12-n65536-alphabet-0xe09.bin", "s12"), (VOLD + "s06-n65536-alphabet-0xe09.bin", "s06"),
         (VOLD + "s11-n4097-alphabet-0xe09.bin", "s11")]
pat = re.compile(r"W9Q pos=(\d+) s=\d+ young=(\d+) yv=(\d+) win=(\d+) depth=(\d+) winlen=(\d+)")
EMPTY = 4294967295
for path, tag in CELLS:
    d = open(path, "rb").read()
    To, _ = mb_takes(enc(OP, d, "e09"))
    _, err = enc_trace(PB, d, "e09", {"LZMESH_ZDUEL_CENSUS": "1"})
    omap = {}
    cover = {}
    for (m, run, ml, dd, *_) in To:
        omap[m + run] = (m + run - dd, ml)
        for b in range(m, m + run + ml):
            cover[b] = (m, run, ml, dd)
    sites = {}
    for ln in err.splitlines():
        m = pat.search(ln)
        if m:
            Q, Y, yv, W, dep, wl = map(int, m.groups())
            if yv == 0 and W != EMPTY:
                sites[Q] = (Y, W, dep, wl)
    gate = Counter()
    takew = []
    lit4 = []
    for Q, (Y, W, dep, wl) in sorted(sites.items()):
        c = cover.get(Q)
        if c is None:
            v = "OOR"
        else:
            m, run, ml, dd = c
            if Q == m + run:
                o = omap[Q]
                v = "TAKE-W" if o[0] == W else "TAKE-D"
                if v == "TAKE-W":
                    takew.append((Q, W, dep, wl))
            elif Q < m + run:
                v = "LIT"
                if wl >= 4:
                    lit4.append((Q, W, dep, wl))
            else:
                v = "INT"
        yr = role_of(To, Y)
        yc = "MSTART" if yr == "MSTART" else ("LIT" if yr.startswith("LIT") else ("INT1" if yr == "INT-off1" else "INTn"))
        gate[(yc, dep, wl, v)] += 1
    print(f"== {tag} trigsites={len(sites)} TAKE-W={takew}")
    for k in sorted(gate):
        if k[2] >= 4 and k[3] in ("TAKE-W", "LIT", "TAKE-D"):
            print(f"   {k}: {gate[k]}")
    if lit4:
        print(f"   LIT-killers(len4+): {lit4[:12]}{'...' if len(lit4) > 12 else ''} n={len(lit4)}")
print("done")
