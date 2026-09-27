#!/usr/bin/env python3
"""z-duel b8: Y/S role census + I5SLOT store-path/order trace per div slot."""
import sys, subprocess, os
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes
PB = R + "/tmp/wt-z-duel/port/port_cli"
VDIR = R + "/tmp/z-e09finder/full-ship/vectors/"

def enc_trace(cli, d, sel, env):
    e = dict(os.environ); e.update(env)
    p = subprocess.run([cli, "enc", sel], input=d, capture_output=True, timeout=300, env=e)
    assert p.returncode == 0, p.stderr[:200]
    return p.stdout, p.stderr.decode(errors="replace")

DIVS = {"s03-n16384-alphabet-0xe09.bin": [(13934, 10520, 431, 13841)],
        "s04-n100000-alphabet-0xe09.bin": [(15473, 13611, 1824, 14855), (23647, 22231, 3901, 22821), (51447, 48628, 1900, 51025), (96506, 93171, 3439, 93831)],
        "s07-n65535-alphabet-0xe09.bin": [(2927, 2396, 3995, 2898), (5664, 4559, 2331, 4876), (29735, 27629, 1148, 28834), (39249, 37208, 865, 39085), (45609, 44678, 3968, 45472), (48738, 47456, 2944, 47629)],
        "s09-n16384-alphabet-0xe09.bin": [(11346, 11170, 1475, 11178)],
        "s12-n65536-alphabet-0xe09.bin": [(11587, 10522, 2981, 11292), (21064, 20503, 506, 20615), (30447, 27861, 1854, 29552), (52852, 51009, 3268, 52437)]}
for name, sites in DIVS.items():
    d = open(VDIR + name, "rb").read()
    pt, _ = mb_takes(enc(PB, d, "e09"))
    cov = {}
    for (M, run, ml, dd, *_) in pt:
        cov[M] = "takeM"
        for p in range(M + 1, M + ml):
            cov.setdefault(p, "span")
    for Q, S, s, Y in sites:
        rY = cov.get(Y, "lit"); rS = cov.get(S, "lit")
        _, err = enc_trace(PB, d, "e09", {"LZMESH_I5_SLOT": str(s)})
        opsY = [l for l in err.splitlines() if l.endswith(f"pos={Y}")]
        opsS = [l for l in err.splitlines() if l.endswith(f"pos={S}")]
        # order: last occurrence index
        lines = err.splitlines()
        iY = max([i for i, l in enumerate(lines) if l.endswith(f"pos={Y}")] or [-1])
        iS = max([i for i, l in enumerate(lines) if l.endswith(f"pos={S}")] or [-1])
        print(f"{name.split('-')[0]} Q{Q}: Y{Y}={rY} last=[{opsY[-1] if opsY else 'NONE'}] S{S}={rS} last=[{opsS[-1] if opsS else 'NONE'}] order={'Y-after-S' if iY > iS else 'S-after-Y' if iS > iY else 'TIE/NONE'}")
print("done")
