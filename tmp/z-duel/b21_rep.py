#!/usr/bin/env python3
"""z-duel b21: rep-map verify (d in recent? port isn?) at TW/LT/divs."""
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
pat = re.compile(r"W9Q pos=(\d+) s=\d+ young=(\d+) yv=(\d+) win=(\d+) depth=(\d+) winlen=(\d+)")
EMPTY = 4294967295

def recent_at(takes, Q):
    r = [0, 0, 0, 0]
    for (M, run, ml, dd, isn, slot, blk) in takes:
        if M >= Q:
            break
        if isn == 0:
            k = slot
            if 1 <= k <= 3:
                tmp = r[k]
                for i in range(k, 0, -1):
                    r[i] = r[i - 1]
                r[0] = tmp
        else:
            r = [dd, r[0], r[1], r[2]]
    return r

g = Counter()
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
    pmap = {t[0]: t for t in Tp}
    seen = set()
    for ln in err.splitlines():
        m = pat.search(ln)
        if not m:
            continue
        Q, Y, yv, W, dep, wl = map(int, m.groups())
        if yv != 0 or W == EMPTY or wl != 4 or Q in seen:
            continue
        seen.add(Q)
        if fm is not None and Q >= fm and Q not in DIVQ:
            continue
        c = cover.get(Q)
        if c is None:
            continue
        m0, run, ml, dd = c
        if Q == m0 + run:
            if omap[Q][0] != W:
                continue
            v = "DIV" if Q in DIVQ else "TW"
        elif Q < m0 + run:
            v = "LT"
        else:
            continue
        ddw = Q - W
        rp = recent_at(Tp, Q)
        ro = recent_at(To, Q)
        pin = pmap.get(Q)
        pisn = ("isn%d" % pin[4]) if pin else "None"
        g[(v, "dInRp" if ddw in rp[:3] else "dOutRp", "dInRo" if ddw in ro[:3] else "dOutRo", "port" + pisn)] += 1
for k in sorted(g):
    print(f"   {k}: {g[k]}")
print("done")
