#!/usr/bin/env python3
"""caldeep — calibration L3/d4095 + L2 minlen + deep-neg variants."""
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
    print(f"{name}: src={len(probe)} enc_p={sp} enc_c={sc} gain={sc-sp:+d} | {rp.stdout.strip()} | {rc.stdout.strip()}")
    for tag, lz in (("P",pl),("C",cl)):
        r = subprocess.run([sys.executable, PARSE, lz], capture_output=True, text=True)
        print(f"--- {name}{tag}")
        print(r.stdout.strip())

def P(L, base=0xA0): return bytes(base+i for i in range(L))

# CAL L3/d4095 isolated, two controls
L, d = 3, 4095
p1 = P(L)
fill = bytes([0xCC])*(d-L)
trail = bytes([0xDD])*200
probe = p1+fill+p1+trail
ctrl_rev = p1+fill+bytes(reversed(p1))+trail
ctrl_flip1 = p1+fill+p1[:2]+bytes([0xE2])+trail
enc_pair("cal_L3d4095_rev", probe, ctrl_rev)
enc_pair("cal_L3d4095_flip1", probe, ctrl_flip1)

# L2/d100 minlen probe
L, d = 2, 100
p1 = P(L)
fill = bytes([0xCC])*(d-L)
trail = bytes([0xDD])*200
probe = p1+fill+p1+trail
ctrl = p1+fill+bytes(reversed(p1))+trail
enc_pair("minlen_L2d100", probe, ctrl)

# DN1 random BG 2000B + U1 L3/d4095
rng = random.Random(12345)
bg_rand = bytes(rng.randrange(256) for _ in range(2000))
L, d = 3, 4095
p1 = P(L)
fill = bytes([0xCC])*(d-L)
trail = bytes([0xDD])*200
probe = bg_rand+p1+fill+p1+trail
ctrl = bg_rand+p1+fill+bytes(reversed(p1))+trail
enc_pair("dn1_rand2k_L3d4095", probe, ctrl)

# DN2 alphabet-16 BG 2000B (values 0x40..0x4F, compressible, many symbols)
rng2 = random.Random(999)
bg_a16 = bytes(0x40+rng2.randrange(16) for _ in range(2000))
probe = bg_a16+p1+fill+p1+trail
ctrl = bg_a16+p1+fill+bytes(reversed(p1))+trail
enc_pair("dn2_a16_L3d4095", probe, ctrl)

# DN3 runs BG N=10 (AMORTCOST style) + U1
runs = b""
for i in range(10):
    Bi = 0x10 + i % 0x50
    Li = 12 + (i*7) % 30
    runs += bytes([Bi])*Li
probe = runs+p1+fill+p1+trail
ctrl = runs+p1+fill+bytes(reversed(p1))+trail
enc_pair("dn3_runs10_L3d4095", probe, ctrl)
