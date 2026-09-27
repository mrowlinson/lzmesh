#!/usr/bin/env python3
"""z-duel b7: W9Q under imm0 at all diagonal Qs + mid-verifier lens."""
import sys, subprocess, os
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes, has_take, lcp_at
from mt import ko_enc
PB = R + "/tmp/wt-z-duel/port/port_cli"
VDIR = R + "/tmp/z-e09finder/full-ship/vectors/"

def enc_trace(cli, d, sel, env):
    e = dict(os.environ); e.update(env)
    p = subprocess.run([cli, "enc", sel], input=d, capture_output=True, timeout=300, env=e)
    assert p.returncode == 0, p.stderr[:200]
    return p.stdout, p.stderr.decode(errors="replace")

DIVS = {"s03-n16384-alphabet-0xe09.bin": [(13934, 10520)],
        "s04-n100000-alphabet-0xe09.bin": [(15473, 13611), (23647, 22231), (51447, 48628), (96506, 93171)],
        "s07-n65535-alphabet-0xe09.bin": [(2927, 2396), (5664, 4559), (29735, 27629), (39249, 37208), (45609, 44678), (48738, 47456)],
        "s09-n16384-alphabet-0xe09.bin": [(8926, 6769), (11346, 11170)],
        "s12-n65536-alphabet-0xe09.bin": [(11587, 10522), (21064, 20503), (30447, 27861), (52852, 51009)]}
for name, sites in DIVS.items():
    d = open(VDIR + name, "rb").read()
    for Q, S in sites:
        _, err0 = enc_trace(PB, d, "e09", {"LZMESH_W9_QTRACE": str(Q)})
        _, err1 = enc_trace(PB, d, "e09", {"LZMESH_W9_QTRACE": str(Q), "LZMESH_U3_IMM": "0"})
        w0 = [l for l in err0.splitlines() if l.startswith("W9Q ")]
        w1 = [l for l in err1.splitlines() if l.startswith("W9Q ")]
        print(f"{name.split('-')[0]} Q{Q} S{S}: stock={w0[0] if w0 else 'NOLINE'}")
        print(f"   imm0={w1[0] if w1 else 'NOLINE'}")
# mid lens
d3 = open(VDIR + "s03-n16384-alphabet-0xe09.bin", "rb").read()
d4 = open(VDIR + "s04-n100000-alphabet-0xe09.bin", "rb").read()
d12 = open(VDIR + "s12-n65536-alphabet-0xe09.bin", "rb").read()
print(f"mid-lcp s03 lcp(11399,13934)={lcp_at(d3,11399,13934)} s04 lcp(49531,51447)={lcp_at(d4,49531,51447)} s12 lcp(51820,52852)={lcp_at(d12,51820,52852)}")
print("done")
