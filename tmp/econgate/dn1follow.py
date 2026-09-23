#!/usr/bin/env python3
"""dn1follow — why does random BG 2k cause SKIP? isolate cause."""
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
        print(f"{name}: ENCFAIL p={rp.returncode} {rp.stderr.strip()} c={rc.returncode} {rc.stderr.strip()}")
        return
    sp, sc = os.path.getsize(pl), os.path.getsize(cl)
    print(f"{name}: src={len(probe)} enc_p={sp} enc_c={sc} gain={sc-sp:+d}")
    for tag, lz in (("P",pl),("C",cl)):
        r = subprocess.run([sys.executable, PARSE, lz], capture_output=True, text=True)
        # compact: first COMP line + tok/dist
        for line in r.stdout.splitlines():
            if "COMP" in line or "tok=" in line or "dist=" in line or "modes=" in line or "lanes" in line or "END" in line or "RAW" in line:
                print(f"  {tag}: {line.strip()}")

def P(L, base=0xA0): return bytes(base+i for i in range(L))

rng = random.Random(12345)
bg2k = bytes(rng.randrange(256) for _ in range(2000))
rng200 = random.Random(12345)
bg200 = bytes(rng200.randrange(256) for _ in range(200))

L, d = 3, 4095
p1 = P(L); fill = bytes([0xCC])*(d-L); trail = bytes([0xDD])*200

# B: small random BG 200B before
probe = bg200+p1+fill+p1+trail
ctrl = bg200+p1+fill+bytes(reversed(p1))+trail
enc_pair("fB_bg200_L3d4095", probe, ctrl)

# C: BG after U1
probe = p1+fill+p1+trail+bg2k
ctrl = p1+fill+bytes(reversed(p1))+trail+bg2k
enc_pair("fC_L3d4095_bgAfter", probe, ctrl)

# D: random BG 2k + U1 L3/d100
L2, d2 = 3, 100
p1b = P(L2); fillb = bytes([0xCC])*(d2-L2)
probe = bg2k+p1b+fillb+p1b+trail
ctrl = bg2k+p1b+fillb+bytes(reversed(p1b))+trail
enc_pair("fD_bg2k_L3d100", probe, ctrl)

# E: random BG 2k + U1 L8/d4095
L3, d3 = 8, 4095
p1c = P(L3); fillc = bytes([0xCC])*(d3-L3)
probe = bg2k+p1c+fillc+p1c+trail
ctrl = bg2k+p1c+fillc+bytes(reversed(p1c))+trail
enc_pair("fE_bg2k_L8d4095", probe, ctrl)

# F: random BG 2k + U1 L8/d100
L4, d4 = 8, 100
p1d = P(L4); filld = bytes([0xCC])*(d4-L4)
probe = bg2k+p1d+filld+p1d+trail
ctrl = bg2k+p1d+filld+bytes(reversed(p1d))+trail
enc_pair("fF_bg2k_L8d100", probe, ctrl)

# G: zero BG 2k (highly compressible) + U1 L3/d4095 — control for position/size without randomness
bgzero = bytes([0x00])*2000
probe = bgzero+p1+fill+p1+trail
ctrl = bgzero+p1+fill+bytes(reversed(p1))+trail
enc_pair("fG_zero2k_L3d4095", probe, ctrl)
