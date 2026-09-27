#!/usr/bin/env python3
"""z-duel b24: backward-extension at (Q+1,S+1): TW-A vs divs (content-only)."""
import sys, subprocess, os, re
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
DIVS = [(VDIR + "s03-n16384-alphabet-0xe09.bin", "s03", 13934, 10520), (VDIR + "s04-n100000-alphabet-0xe09.bin", "s04", 15473, 13611),
        (VDIR + "s04-n100000-alphabet-0xe09.bin", "s04", 23647, 22231), (VDIR + "s04-n100000-alphabet-0xe09.bin", "s04", 51447, 48628),
        (VDIR + "s04-n100000-alphabet-0xe09.bin", "s04", 96506, 93171), (VDIR + "s07-n65535-alphabet-0xe09.bin", "s07", 2927, 2396),
        (VDIR + "s07-n65535-alphabet-0xe09.bin", "s07", 5664, 4559), (VDIR + "s07-n65535-alphabet-0xe09.bin", "s07", 29735, 27629),
        (VDIR + "s07-n65535-alphabet-0xe09.bin", "s07", 39249, 37208), (VDIR + "s07-n65535-alphabet-0xe09.bin", "s07", 45609, 44678),
        (VDIR + "s07-n65535-alphabet-0xe09.bin", "s07", 48738, 47456), (VDIR + "s09-n16384-alphabet-0xe09.bin", "s09", 11346, 11170),
        (VDIR + "s12-n65536-alphabet-0xe09.bin", "s12", 11587, 10522), (VDIR + "s12-n65536-alphabet-0xe09.bin", "s12", 21064, 20503),
        (VDIR + "s12-n65536-alphabet-0xe09.bin", "s12", 30447, 27861), (VDIR + "s12-n65536-alphabet-0xe09.bin", "s12", 52852, 51009)]
def backext(d, Q1, S1):
    n = 0
    while Q1 - 1 - n >= 0 and S1 - 1 - n >= 0 and d[Q1 - 1 - n] == d[S1 - 1 - n]:
        n += 1
    return n
print("DIVS backext(Q+1,S+1):")
from collections import Counter
c = Counter()
for path, tag, Q, S in DIVS:
    d = open(path, "rb").read()
    b = backext(d, Q + 1, S + 1)
    c[b] += 1
    print(f"   {tag} Q{Q}: back={b}")
print("div back-hist:", sorted(c.items()))
pat = re.compile(r"W9Q pos=(\d+) s=\d+ young=(\d+) yv=(\d+) win=(\d+) depth=(\d+) winlen=(\d+)")
EMPTY = 4294967295
c2 = Counter()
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
        Q, Y, yv, W, dep, wl = map(int, m.groups())
        if yv != 0 or W == EMPTY or wl != 4 or Q in seen:
            continue
        seen.add(Q)
        if fm is not None and Q >= fm:
            continue
        cc = cover.get(Q)
        if cc is None:
            continue
        m0, run, ml, dd = cc
        if Q == m0 + run and omap[Q][0] == W:
            c2[backext(d, Q + 1, W + 1)] += 1
print("TW-A back-hist:", sorted(c2.items()))
print("done")
