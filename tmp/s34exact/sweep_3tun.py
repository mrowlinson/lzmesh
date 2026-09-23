#!/usr/bin/env python3
"""sweep_3tun: 3-block R+R+C with tunable third block.
First 49153 bytes: A=256 (force first two blocks raw).
Remainder: A=251 (marginal third block, S3 tuned by rem size).
Sweep IN (rem size) to cross D=+1/+2."""
import os, subprocess, random, sys, re
HERE = os.path.dirname(os.path.abspath(__file__))
IND = os.path.join(HERE, "inputs_3tun")
os.makedirs(IND, exist_ok=True)

def run(sel, data: bytes, tag):
    p = os.path.join(IND, tag + ".bin")
    open(p, "wb").write(data)
    r = subprocess.run([os.path.join(HERE, "enc_probe"), sel, p, tag],
                       capture_output=True, text=True)
    return r.stdout.strip()

SEL = sys.argv[1] if len(sys.argv) > 1 else "e00"
LO = int(sys.argv[2]) if len(sys.argv) > 2 else 75000
HI = int(sys.argv[3]) if len(sys.argv) > 3 else 85000
STEP = int(sys.argv[4]) if len(sys.argv) > 4 else 500
SEED = 77

r1 = random.Random(SEED)
pre = bytes(r1.randrange(256) for _ in range(49153))
r2 = random.Random(SEED + 1)
tail = bytes(r2.randrange(251) for _ in range(HI - 49153))
print(f"# sel={SEL} IN={LO}..{HI} step={STEP} (R+R+Ctun)")
for n in range(LO, HI + 1, STEP):
    data = pre + tail[:n - 49153]
    line = run(SEL, data, f"t3_{n}")
    m = re.search(r"ENC=(\d+) D_IN=(-?\d+).*NB=(\d+) .*SINGLERAW=(\d).*BLOCKS=(\[.*\])", line)
    enc, din, nb, sr, bl = m.groups()
    bls = re.findall(r"([RC])\(ds=(\d+),bl=(\d+)", bl)
    bshort = "+".join(f"{t}{ds}>{b}" for t, ds, b in bls)
    print(f"IN={n} ENC={enc} D_IN={din} NB={nb} SR={sr} {bshort}")
