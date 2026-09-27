#!/usr/bin/env python3
"""z-duel b5: s04 w9 takes window + stock peek/take traces @15473."""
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

d = open(VDIR + "s04-n100000-alphabet-0xe09.bin", "rb").read()
ts, _ = mb_takes(enc(PB, d, "e09"))
tw, _ = mb_takes(enc(PB, d, "e09", {"LZMESH_W9_QPICK": "1"}))
print(f"s04 ntakes stock {len(ts)} w9 {len(tw)}")
for i in range(3588, 3598):
    a = ts[i][:4] if i < len(ts) else None
    b = tw[i][:4] if i < len(tw) else None
    print(f"   #{i} stock={a} w9={b} {'SAME' if a == b else 'DIFF'}")
_, err = enc_trace(PB, d, "e09", {"LZMESH_T4_TRACE": "1"})
n = 0
for l in err.splitlines():
    if l.startswith("T4PEEK pos=15473 ") or l.startswith("T4PEEK pos=15472 "):
        print(f"stock {l}"); n += 1
        if n >= 4:
            break
print("done")
