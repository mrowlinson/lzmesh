#!/usr/bin/env python3
"""z-duel b4: s10-n63 imm-need retest + s03 chain probe + s04 W9+trace."""
import sys, subprocess, os
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes, has_take, lcp_at, atlas, ko_enc
OP = R + "/tmp/portrepo/oracle_probe"
PB = R + "/tmp/wt-z-duel/port/port_cli"
VDIR = R + "/tmp/z-e09finder/full-ship/vectors/"

def enc_trace(cli, d, sel, env):
    e = dict(os.environ); e.update(env)
    p = subprocess.run([cli, "enc", sel], input=d, capture_output=True, timeout=300, env=e)
    assert p.returncode == 0, p.stderr[:200]
    return p.stdout, p.stderr.decode(errors="replace")

# 1. s10-n63: oracle vs stock vs imm0
d = open(R + "/tmp/y-e09finder/full1/vectors/s10-n63-alphabet-0xe09.bin", "rb").read()
ot, _ = mb_takes(enc(OP, d, "e09"))
st, _ = mb_takes(enc(PB, d, "e09"))
zt, _ = mb_takes(enc(PB, d, "e09", {"LZMESH_U3_IMM": "0"}))
print(f"s10-n63 ntakes o{len(ot)} stock{len(st)} imm0{len(zt)}")
for i, (a, b, c) in enumerate(zip(ot, st, zt)):
    fl = "" if (a[:4] == b[:4] == c[:4]) else "  <-- SPLIT"
    print(f"   #{i} o={a[:4]} stock={b[:4]} imm0={c[:4]}{fl}")
if len(ot) != len(st) or len(st) != len(zt):
    print(f"   LEN-SPLIT o{len(ot)} stock{len(st)} imm0{len(zt)}")

# 2. s03: atlas + lcp + KO@11399 chain probe
d3 = open(VDIR + "s03-n16384-alphabet-0xe09.bin", "rb").read()
print(f"s03 lcp(11399,13934)={lcp_at(d3,11399,13934)} lcp(10520,13934)={lcp_at(d3,10520,13934)}")
print(f"s03 atlas@13934 top5={atlas(d3,13934)[:5]}")
for env, nm in ((None, "stock"), ({"LZMESH_W9_QPICK": "1"}, "w9")):
    arms = ko_enc(PB, d3, "e09", 11399, env, nval=1)
    for v, b in arms.items():
        t, _ = mb_takes(b)
        o = has_take(t, 13934, 10520, 4) is not None
        q = [x[:4] for x in t if x[0] == 13934]
        print(f"s03 KO@11399 {nm}: o-shape={o} take@Q={q}")

# 3. s04 W9_QPICK=1 + T4TRACE @15473
d4 = open(VDIR + "s04-n100000-alphabet-0xe09.bin", "rb").read()
_, err = enc_trace(PB, d4, "e09", {"LZMESH_W9_QPICK": "1", "LZMESH_T4_TRACE": "1"})
for l in err.splitlines():
    if l.startswith("T4PEEK pos=15473 ") or (l.startswith("T4TAKE m=1547") and int(l.split("m=")[1].split()[0]) in (15473, 15474)):
        print(f"s04 w9: {l}")
        break
print("done")
