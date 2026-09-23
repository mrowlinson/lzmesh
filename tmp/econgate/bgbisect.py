#!/usr/bin/env python3
"""bgbisect — random-prefix length threshold for fresh-match suppression."""
import os, subprocess, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(HERE, "econenc")
PARSE = os.path.join(HERE, "econparse.py")
SEL = "0xE05"
def enc_pair(name, probe, ctrl):
    pp, cp = os.path.join(HERE, name+"_p.bin"), os.path.join(HERE, name+"_c.bin")
    pl, cl = os.path.join(HERE, name+"_p.lz"), os.path.join(HERE, name+"_c.lz")
    open(pp,'wb').write(probe); open(cp,'wb').write(ctrl)
    rp = subprocess.run([ENC, pp, pl, SEL], capture_output=True, text=True)
    rc = subprocess.run([ENC, cp, cl, SEL], capture_output=True, text=True)
    if rp.returncode!=0 or rc.returncode!=0:
        print(f"{name}: ENCFAIL"); return
    sp, sc = os.path.getsize(pl), os.path.getsize(cl)
    # verdict via dist count in probe
    r = subprocess.run([sys.executable, PARSE, pl], capture_output=True, text=True)
    dc = "?"
    for line in r.stdout.splitlines():
        if "modes=" in line:
            # tc=.. lc=.. litc=.. dc=..
            import re
            m = re.search(r'dc=(\d+)', line)
            if m: dc = m.group(1)
            print(f"{name}: src={len(probe)} enc_p={sp} enc_c={sc} gain={sc-sp:+d} probe_dc={dc} {line.strip()}")
            break
def P(L, base=0xA0): return bytes(base+i for i in range(L))
for bglen in [500, 1000, 1500]:
    rng = random.Random(12345)
    bg = bytes(rng.randrange(256) for _ in range(bglen))
    L, d = 3, 4095
    p1 = P(L); fill = bytes([0xCC])*(d-L); trail = bytes([0xDD])*200
    probe = bg+p1+fill+p1+trail
    ctrl = bg+p1+fill+bytes(reversed(p1))+trail
    enc_pair(f"bg{bglen}_L3d4095", probe, ctrl)
