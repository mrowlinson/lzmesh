#!/usr/bin/env python3
"""z-duel b20: n4 (len4+ verifier count) split TW-A vs LT-A + divs."""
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
CELLS = [(VDIR + "s03-n16384-alphabet-0xe09.bin", "s03"), (VDIR + "s04-n100000-alphabet-0xe09.bin", "s04"),
         (VDIR + "s07-n65535-alphabet-0xe09.bin", "s07"), (VDIR + "s09-n16384-alphabet-0xe09.bin", "s09"),
         (VDIR + "s12-n65536-alphabet-0xe09.bin", "s12"), (VOLD + "s06-n65536-alphabet-0xe09.bin", "s06"),
         (VOLD + "s11-n4097-alphabet-0xe09.bin", "s11")]
DIVQ = {13934, 15473, 23647, 51447, 96506, 2927, 5664, 29735, 39249, 45609, 48738, 11346, 11587, 21064, 30447, 52852}
pat = re.compile(r"W9Q pos=(\d+) s=\d+ young=(\d+) yv=(\d+) win=(\d+) depth=(\d+) winlen=(\d+) n4=(\d+)")
EMPTY = 4294967295
g = Counter()
divn4 = {}
for path, tag in CELLS:
    d = open(path, "rb").read()
    To, _ = mb_takes(enc(OP, d, "e09"))
    Tp, _ = mb_takes(enc(PB, d, "e09"))
    _, err = enc_trace(PB, d, "e09", {"LZMESH_ZDUEL_CENSUS": "1"})
    fm = None
    for a, b in zip(To, Tp):
        if a[:4] != b[:4]:
            fm = a[0]
            break
    omap = {}
    cover = {}
    for (m, run, ml, dd, *_) in To:
        omap[m + run] = (m + run - dd, ml)
        for x in range(m, m + run + ml):
            cover[x] = (m, run, ml, dd)
    seen = set()
    for ln in err.splitlines():
        m = pat.search(ln)
        if not m:
            continue
        Q, Y, yv, W, dep, wl, n4 = map(int, m.groups())
        if yv != 0 or W == EMPTY or wl != 4 or Q in seen:
            continue
        seen.add(Q)
        if fm is not None and Q >= fm:
            continue
        if Q in DIVQ:
            divn4[(tag, Q)] = n4
        c = cover.get(Q)
        if c is None:
            continue
        m0, run, ml, dd = c
        if Q == m0 + run:
            if omap[Q][0] != W:
                continue
            v = "TW"
        elif Q < m0 + run:
            v = "LT"
        else:
            continue
        g[(v, n4)] += 1
print("TW/LT x n4:", sorted(g.items()))
print("div n4:", sorted(divn4.items()))
print("done")
