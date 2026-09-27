#!/usr/bin/env python3
"""z-duel b22: block maps + iter-variance at TW/divs."""
import sys, subprocess, os, re
from collections import Counter
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes, split
OP = R + "/tmp/portrepo/oracle_probe"
PB = R + "/tmp/wt-z-duel/port/port_cli"
VDIR = R + "/tmp/z-e09finder/full-ship/vectors/"
def enc_trace(cli, d, sel, env):
    e = dict(os.environ); e.update(env)
    p = subprocess.run([cli, "enc", sel], input=d, capture_output=True, timeout=300, env=e)
    assert p.returncode == 0, p.stderr[:200]
    return p.stdout, p.stderr.decode(errors="replace")
CELLS = ["s03-n16384-alphabet-0xe09.bin", "s04-n100000-alphabet-0xe09.bin", "s07-n65535-alphabet-0xe09.bin",
         "s09-n16384-alphabet-0xe09.bin", "s12-n65536-alphabet-0xe09.bin"]
DIVQ = {13934, 15473, 23647, 51447, 96506, 2927, 5664, 29735, 39249, 45609, 48738, 11346, 11587, 21064, 30447, 52852}
pat = re.compile(r"W9Q pos=(\d+) s=\d+ young=(\d+) yv=(\d+) win=(\d+) depth=(\d+) winlen=(\d+)")
for name in CELLS:
    d = open(VDIR + name, "rb").read()
    ob = enc(OP, d, "e09"); pb = enc(PB, d, "e09")
    def bounds(b):
        out = []; base = 0
        for blk in split(b):
            if blk[0] == "END":
                break
            if blk[0] == "COMP":
                out.append((base, base + blk[3])); base += blk[3]
            else:
                base += blk[3]
        return out
    oo = bounds(ob); pp = bounds(pb)
    print(f"{name.split('-')[0]} oblocks={len(oo)} pblocks={len(pp)} same={oo==pp}")
    if oo != pp:
        print(f"   o={oo[:8]}")
        print(f"   p={pp[:8]}")
    _, err = enc_trace(PB, d, "e09", {"LZMESH_ZDUEL_CENSUS": "1"})
    per = {}
    for ln in err.splitlines():
        m = pat.search(ln)
        if m:
            Q, Y, yv, W, dep, wl = map(int, m.groups())
            per.setdefault(Q, []).append((Y, yv, W, dep, wl))
    var = {Q: v for Q, v in per.items() if len(set(v)) > 1}
    print(f"   traced-Qs={len(per)} itervar-Qs={len(var)} divs-traced={[Q for Q in DIVQ if Q in per]}")
    for Q in sorted(DIVQ):
        if Q in per:
            print(f"   divQ{Q}: {per[Q][:4]}")
print("done")
