#!/usr/bin/env python3
"""insweep: nested prefixes (2-block regime) to walk remainder-block savings
through per-block and step-4 boundaries. Reports D_IN, structure per IN."""
import os, subprocess, random, sys, re
HERE = os.path.dirname(os.path.abspath(__file__))
IND = os.path.join(HERE, "inputs_insweep")
os.makedirs(IND, exist_ok=True)

def run(sel, data: bytes, tag):
    p = os.path.join(IND, tag + ".bin")
    open(p, "wb").write(data)
    r = subprocess.run([os.path.join(HERE, "enc_probe"), sel, p, tag],
                       capture_output=True, text=True)
    return r.stdout.strip()

A = int(sys.argv[1]) if len(sys.argv) > 1 else 251
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 6
SEL = sys.argv[3] if len(sys.argv) > 3 else "e00"
LO = int(sys.argv[4]) if len(sys.argv) > 4 else 25000
HI = int(sys.argv[5]) if len(sys.argv) > 5 else 49153
STEP = int(sys.argv[6]) if len(sys.argv) > 6 else 500

rnd = random.Random(1000 + A * 77 + SEED)
full = bytes(rnd.randrange(A) for _ in range(HI))
print(f"# A={A} seed={SEED} sel={SEL} IN={LO}..{HI} step={STEP} (nested prefixes)")
for n in range(LO, HI + 1, STEP):
    line = run(SEL, full[:n], f"pre{n}")
    m = re.search(r"ENC=(\d+) D_IN=(-?\d+) D_RAW1=(-?\d+) NB=(\d+) .*SINGLERAW=(\d).*BLOCKS=(\[.*\])", line)
    enc, din, draw1, nb, sr, bl = m.groups()
    # shorten blocks: R(ds,bl) / C(ds,bl)
    bls = re.findall(r"([RC])\(ds=(\d+),bl=(\d+)", bl)
    bshort = "+".join(f"{t}{ds}>{b}" for t, ds, b in bls)
    print(f"IN={n} ENC={enc} D_IN={din} D_RAW1={draw1} NB={nb} SR={sr} {bshort}")
