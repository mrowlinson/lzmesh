#!/usr/bin/env python3
"""z-duel b13: aligned-region TW/LT split (port-litrun, S<Y, qlit)."""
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
for path, tag in CELLS:
    d = open(path, "rb").read()
    To, _ = mb_takes(enc(OP, d, "e09"))
    Tp, _ = mb_takes(enc(PB, d, "e09"))
    _, err = enc_trace(PB, d, "e09", {"LZMESH_ZDUEL_CENSUS": "1"})
    # aligned frontier: first M where takes differ
    fm = None
    for a, b in zip(To, Tp):
        if a[:4] != b[:4]:
            fm = a[0]
            break
    omap = {}
    cover = {}
    for (m, run, ml, dd, *_) in To:
        omap[m + run] = (m + run - dd, ml, run)
        for b in range(m, m + run + ml):
            cover[b] = (m, run, ml, dd)
    pcover = {}
    for (m, run, ml, dd, *_) in Tp:
        for b in range(m, m + run + ml):
            pcover[b] = (m, run, ml, dd)
    twA = []; ltA = []; twM = 0; ltM = 0
    for ln in err.splitlines():
        m = pat.search(ln)
        if not m:
            continue
        Q, Y, yv, W, dep, wl = map(int, m.groups())
        if yv != 0 or W == EMPTY or wl < 4:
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
        pc = pcover.get(Q)
        plr = (Q - pc[0]) if (pc and Q < pc[0] + pc[1]) else (0 if pc and Q == pc[0] + pc[1] else -1)
        sYoung = 1 if W < Y else 0
        aligned = (fm is None or Q < fm)
        if v == "TW":
            if aligned:
                twA.append((Q, plr, sYoung, dep))
            else:
                twM += 1
        else:
            if aligned:
                ltA.append((Q, plr, sYoung, dep))
            else:
                ltM += 1
    print(f"== {tag} frontierM={fm} TW-A={len(twA)} TW-M={twM} LT-A={len(ltA)} LT-M={ltM}")
    if twA or ltA:
        print(f"   TW-A plr0={sum(1 for r in twA if r[1]==0)}/{len(twA)} S<Y={sum(r[2] for r in twA)}/{len(twA)}")
        print(f"   LT-A plr0={sum(1 for r in ltA if r[1]==0)}/{len(ltA)} S<Y={sum(r[2] for r in ltA)}/{len(ltA)}")
        if ltA:
            print(f"   LT-A rows: {ltA[:10]}")
print("done")
