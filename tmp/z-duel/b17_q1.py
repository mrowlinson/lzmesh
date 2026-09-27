#!/usr/bin/env python3
"""z-duel b17: Q+1 linkage (port/oracle take@Q+1 at TW-A vs LT-A)."""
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
pat = re.compile(r"W9Q pos=(\d+) s=\d+ young=(\d+) yv=(\d+) win=(\d+) depth=(\d+) winlen=(\d+)")
EMPTY = 4294967295
g = Counter()
ex = {}
for path, tag in CELLS:
    d = open(VDIR + "s03-n16384-alphabet-0xe09.bin", "rb").read() if False else open(path, "rb").read()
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
    omapM = {t[0]: t for t in To}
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
        pt1 = pmap.get(Q + 1)
        ot1 = omapM.get(Q + 1)
        pt1s = ("len%d" % pt1[2]) if pt1 else "None"
        ot1s = ("len%d" % ot1[2]) if ot1 else "None"
        diag_p = (pt1 is not None and pt1[1] == 1 and pt1[2] == 3 and pt1[3] == Q + 1 - (W + 1))
        diag_o = (ot1 is not None and ot1[1] == 1 and ot1[2] == 3 and ot1[3] == Q + 1 - (W + 1))
        g[(v, "p@" + pt1s, "o@" + ot1s)] += 1
        if v == "LT" and diag_p:
            ex.setdefault("LT-diagP", []).append((tag, Q, W))
for k in sorted(g):
    print(f"   {k}: {g[k]}")
print("LT-with-port-diagonal:", ex.get("LT-diagP", [])[:10], "n=", len(ex.get("LT-diagP", [])))
print("done")
