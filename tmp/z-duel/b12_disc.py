#!/usr/bin/env python3
"""z-duel b12: TAKE-W vs LIT discriminant (orun/litrun, S-role, Y-age, loss)."""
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
                return "LIT"
            return "MSTART" if o == run else "INT"
    return "NONE"

def loss_ok(ln, dd):
    cap = 4096 if ln <= 3 else (65536 if ln == 4 else 1000000)
    return dd < cap

CELLS = [(VDIR + "s03-n16384-alphabet-0xe09.bin", "s03"), (VDIR + "s04-n100000-alphabet-0xe09.bin", "s04"),
         (VDIR + "s07-n65535-alphabet-0xe09.bin", "s07"), (VDIR + "s09-n16384-alphabet-0xe09.bin", "s09"),
         (VDIR + "s12-n65536-alphabet-0xe09.bin", "s12"), (VOLD + "s06-n65536-alphabet-0xe09.bin", "s06"),
         (VOLD + "s11-n4097-alphabet-0xe09.bin", "s11")]
pat = re.compile(r"W9Q pos=(\d+) s=\d+ young=(\d+) yv=(\d+) win=(\d+) depth=(\d+) winlen=(\d+)")
EMPTY = 4294967295
TW = Counter(); LT = Counter()
tw_rows = []; lt_rows = []
for path, tag in CELLS:
    d = open(path, "rb").read()
    To, _ = mb_takes(enc(OP, d, "e09"))
    _, err = enc_trace(PB, d, "e09", {"LZMESH_ZDUEL_CENSUS": "1"})
    omap = {}
    cover = {}
    for (m, run, ml, dd, *_) in To:
        omap[m + run] = (m + run - dd, ml, run)
        for b in range(m, m + run + ml):
            cover[b] = (m, run, ml, dd)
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
            o = omap[Q]
            if o[0] != W:
                continue
            v = "TW"
        elif Q < m0 + run:
            v = "LT"
        else:
            continue
        srole = role_of(To, W)
        yrole = role_of(To, Y)
        orun = omap[Q][2] if v == "TW" else None
        qlit = (Q - m0) if v == "LT" else None  # offset into lit run
        age = Q - Y
        ddw = Q - W
        lo = loss_ok(wl, ddw)
        key = (v, tag)
        if v == "TW":
            tw_rows.append((tag, Q, W, dep, wl, orun, srole, yrole, age, ddw, lo))
        else:
            lt_rows.append((tag, Q, W, dep, wl, qlit, srole, yrole, age, ddw, lo))
print(f"TAKE-W n={len(tw_rows)} LIT n={len(lt_rows)}")
print("TW orun==0:", sum(1 for r in tw_rows if r[5] == 0), "/", len(tw_rows))
print("TW Srole:", Counter(r[6] for r in tw_rows), " Yrole:", Counter(r[7] for r in tw_rows))
print("LT Srole:", Counter(r[6] for r in lt_rows), " Yrole:", Counter(r[7] for r in lt_rows))
print("TW age: min", min(r[8] for r in tw_rows), "max", max(r[8] for r in tw_rows))
print("LT age: min", min(r[8] for r in lt_rows), "max", max(r[8] for r in lt_rows))
print("TW dist: max", max(r[9] for r in tw_rows), "loss-fail:", sum(1 for r in tw_rows if not r[10]))
print("LT dist: max", max(r[9] for r in lt_rows), "loss-fail:", sum(1 for r in lt_rows if not r[10]))
print("TW dep:", Counter(r[3] for r in tw_rows), " winlen:", Counter(r[4] for r in tw_rows))
print("LT dep:", Counter(r[3] for r in lt_rows), " winlen:", Counter(r[4] for r in lt_rows))
print("done")
