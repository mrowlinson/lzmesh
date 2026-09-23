#!/usr/bin/env python3
"""econrun — gain sweep INSIDE filter d=100 L in {3,4,5,6,8,12,16,24} + deep-neg.
planted-vs-control, reverse-P control (same symbols, max match 1).
"""
import os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(HERE, "econenc")
PARSE = os.path.join(HERE, "econparse.py")
SEL = "0xE05"

def P_bytes(L, base=0xA0):
    return bytes(base+i for i in range(L))

def build_pair(L, d=100, trail_len=200, fill_byte=0xCC, trail_byte=0xDD):
    assert d >= L, f"d{d}<L{L}"
    p1 = P_bytes(L)
    fill = bytes([fill_byte])*(d-L)
    p2_probe = p1
    p2_ctrl = bytes(reversed(p1))
    trail = bytes([trail_byte])*trail_len
    probe = p1+fill+p2_probe+trail
    ctrl = p1+fill+p2_ctrl+trail
    return probe, ctrl, p1, p2_ctrl

def run_enc(inp, outp, sel=SEL):
    r = subprocess.run([ENC, inp, outp, sel], capture_output=True, text=True)
    return r

def enc_size(path):
    return os.path.getsize(path)

cells = [3,4,5,6,8,12,16,24]
d = 100
print(f"# econgate sweep d={d} L={cells} sel={SEL}")
for L in cells:
    probe, ctrl, p1, p2c = build_pair(L, d=d)
    base = os.path.join(HERE, f"e_d{d}_L{L}")
    pp, cp = base+"_p.bin", base+"_c.bin"
    pl, cl = base+"_p.lz", base+"_c.lz"
    open(pp,'wb').write(probe); open(cp,'wb').write(ctrl)
    rp = run_enc(pp, pl); rc = run_enc(cp, cl)
    if rp.returncode!=0 or rc.returncode!=0:
        print(f"L{L}: ENCFAIL probe_rc={rp.returncode} {rp.stderr.strip()} ctrl_rc={rc.returncode} {rc.stderr.strip()}")
        continue
    sp, sc = enc_size(pl), enc_size(cl)
    gain = sc-sp
    print(f"L{L}: src={len(probe)} enc_p={sp} enc_c={sc} gain={gain:+d} | {rp.stdout.strip()} | {rc.stdout.strip()}")
    # parse both
    for tag, lz in (("P",pl),("C",cl)):
        r = subprocess.run([sys.executable, PARSE, lz], capture_output=True, text=True)
        print(f"--- L{L}{tag} {os.path.basename(lz)}")
        print(r.stdout.strip())
