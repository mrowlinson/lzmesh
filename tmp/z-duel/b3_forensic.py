#!/usr/bin/env python3
"""z-duel b3: U3_IMM=0 takes-before + W9Q chain census + T4TAKE + KO cross."""
import sys, subprocess, os
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/z-duel")
from mt import enc, mb_takes, has_take, ko_enc
OP = R + "/tmp/portrepo/oracle_probe"
PB = R + "/tmp/wt-z-duel/port/port_cli"
VDIR = R + "/tmp/z-e09finder/full-ship/vectors/"

def enc_trace(cli, d, sel, env):
    e = dict(os.environ); e.update(env)
    p = subprocess.run([cli, "enc", sel], input=d, capture_output=True, timeout=300, env=e)
    assert p.returncode == 0, p.stderr[:200]
    return p.stdout, p.stderr.decode(errors="replace")

# 1. takes-before U3_IMM=0 vs stock @s09
d = open(VDIR + "s09-n16384-alphabet-0xe09.bin", "rb").read()
ts, _ = mb_takes(enc(PB, d, "e09"))
tu, _ = mb_takes(enc(PB, d, "e09", {"LZMESH_U3_IMM": "0"}))
print(f"s09 ntakes stock {len(ts)} imm0 {len(tu)}")
for i in range(2000, 2009):
    a, b = ts[i][:4], tu[i][:4]
    print(f"   #{i} stock={a} imm0={b} {'SAME' if a == b else 'DIFF'}")

# 2. W9Q @oQs stock
Qs = [("s09-n16384-alphabet-0xe09.bin", 8926, 6769), ("s09-n16384-alphabet-0xe09.bin", 11346, 11170),
      ("s03-n16384-alphabet-0xe09.bin", 13934, 10520), ("s04-n100000-alphabet-0xe09.bin", 15473, 13611),
      ("s07-n65535-alphabet-0xe09.bin", 2927, 2396), ("s12-n65536-alphabet-0xe09.bin", 11587, 10522)]
for name, Q, S in Qs:
    dd = open(VDIR + name, "rb").read()
    _, err = enc_trace(PB, dd, "e09", {"LZMESH_W9_QTRACE": str(Q)})
    w9 = [l for l in err.splitlines() if l.startswith("W9Q ")]
    print(f"W9Q {name.split('-')[0]} Q{Q} S{S}: {w9 if w9 else ['NO-LINE']} S-in-win={any(f'win={S} ' in l or l.endswith(f'win={S}') for l in w9)}")

# 3. T4TAKE m in [8920,8932] stock + imm0
for kn, env in (("stock", {}), ("imm0", {"LZMESH_U3_IMM": "0"})):
    _, err = enc_trace(PB, d, "e09", dict(env, LZMESH_T4_TRACE="1"))
    lines = [l for l in err.splitlines() if l.startswith("T4TAKE m=89")]
    print(f"T4TAKE s09 {kn}:")
    for l in lines:
        m = int(l.split("m=")[1].split()[0])
        if 8920 <= m <= 8932:
            print(f"   {l}")

# 4. KO cross s09#2005
for pos, nm in ((8925, "Sp"), (6769, "So")):
    for cli, cn in ((OP, "o"), (PB, "p")):
        arms = ko_enc(cli, d, "e09", pos, None, nval=5)
        outs = []
        for v, b in arms.items():
            t, _ = mb_takes(b)
            o = has_take(t, 8926, 6769, 5) is not None
            q = [x[:4] for x in t if x[0] == 8926]
            outs.append(f"{v:#x}:{'O' if o else q}")
        print(f"KO@{nm}{pos} {cn}: " + " ".join(outs))
print("done")
