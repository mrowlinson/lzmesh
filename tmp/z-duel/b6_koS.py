#!/usr/bin/env python3
"""z-duel b6: KO@S oracle-side (fallback?) + diagonal-div survey (longest!=oldest hunt)."""
import sys, subprocess, os
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes, has_take, lcp_at, ko_enc
OP = R + "/tmp/portrepo/oracle_probe"
PB = R + "/tmp/wt-z-duel/port/port_cli"
VDIR = R + "/tmp/z-e09finder/full-ship/vectors/"

def enc_trace(cli, d, sel, env):
    e = dict(os.environ); e.update(env)
    p = subprocess.run([cli, "enc", sel], input=d, capture_output=True, timeout=300, env=e)
    assert p.returncode == 0, p.stderr[:200]
    return p.stdout, p.stderr.decode(errors="replace")

DIAG = [("s09-n16384-alphabet-0xe09.bin", 11346, 11170),
        ("s03-n16384-alphabet-0xe09.bin", 13934, 10520),
        ("s04-n100000-alphabet-0xe09.bin", 15473, 13611),
        ("s07-n65535-alphabet-0xe09.bin", 2927, 2396),
        ("s12-n65536-alphabet-0xe09.bin", 11587, 10522)]
# 1. KO@S oracle-side: fallback-to-mid@Q vs none@Q?
for name, Q, S in DIAG:
    d = open(VDIR + name, "rb").read()
    arms = ko_enc(OP, d, "e09", S, None, nval=2)
    outs = []
    for v, b in arms.items():
        t, _ = mb_takes(b)
        q = [x[:4] for x in t if x[0] == Q]
        q1 = [x[:4] for x in t if x[0] == Q + 1]
        outs.append(f"{v:#x}:@Q={q}@Q+1={q1}")
    print(f"KO@S{S} oracle {name.split('-')[0]} Q{Q}: " + " ".join(outs))

# 2. survey ALL diagonal divs: o=(Q,0,4,d) p=(Q+1,1,3,d) same-d
for name in sorted({n for n, _, _ in DIAG}):
    d = open(VDIR + name, "rb").read()
    ot, _ = mb_takes(enc(OP, d, "e09"))
    pt, _ = mb_takes(enc(PB, d, "e09"))
    pmap = {t[0]: t for t in pt}
    divs = []
    for i, o in enumerate(ot):
        Q, run, ml, dd = o[:4]
        p = pmap.get(Q)
        p1 = pmap.get(Q + 1)
        if run == 0 and ml == 4 and p is None and p1 is not None and p1[1] == 1 and p1[2] == 3 and p1[3] == dd:
            divs.append((i, Q, Q - dd))
    print(f"{name.split('-')[0]} diagonal-divs: {divs}")
    for i, Q, S in divs:
        _, err = enc_trace(PB, d, "e09", {"LZMESH_W9_QTRACE": str(Q)})
        w9 = [l for l in err.splitlines() if l.startswith("W9Q ")]
        w = w9[0] if w9 else "NO-LINE"
        # newest-verifier len: parse win pos, lcp(win,Q)
        print(f"   #{i} Q{Q} S{S}: {w}")
print("done")
