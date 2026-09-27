#!/usr/bin/env python3
"""z-duel b16: dist distributions TW-A vs LT-A (+divs), loss-cap split test."""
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
tw = []; lt = []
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
        c = cover.get(Q)
        if c is None:
            continue
        m0, run, ml, dd = c
        if Q == m0 + run:
            if omap[Q][0] != W:
                continue
            tw.append((tag, Q, Q - W, dep))
        elif Q < m0 + run:
            lt.append((tag, Q, Q - W, dep))
    print(f"{tag}: done")
import statistics
twD = sorted(d for _, _, d, _ in tw); ltD = sorted(d for _, _, d, _ in lt)
print(f"TW-A n={len(twD)} dist min={twD[0]} max={twD[-1]} med={statistics.median(twD)}")
print(f"LT-A n={len(ltD)} dist min={ltD[0]} max={ltD[-1]} med={statistics.median(ltD)}")
print(f"TW-A d<4096: {sum(1 for d in twD if d<4096)}/{len(twD)}; LT-A d<4096: {sum(1 for d in ltD if d<4096)}/{len(ltD)}")
print(f"TW-A d<1024: {sum(1 for d in twD if d<1024)}/{len(twD)}; LT-A d<1024: {sum(1 for d in ltD if d<1024)}/{len(ltD)}")
print(f"TW-A d<512: {sum(1 for d in twD if d<512)}/{len(twD)}; LT-A d<512: {sum(1 for d in ltD if d<512)}/{len(ltD)}")
lt_lo = sorted(d for _, _, d, _ in lt if d < 4096)
print(f"LT-A d<4096 dists: {lt_lo[:20]} n={len(lt_lo)}")
print("done")
