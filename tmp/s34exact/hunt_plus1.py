#!/usr/bin/env python3
"""hunt_plus1: search for KEPT outputs with D_IN in +1..+6 (2-block and 3-block).
If found, threshold t>=that. If never found across broad search, t=0 likely."""
import os, subprocess, random, sys, re
HERE = os.path.dirname(os.path.abspath(__file__))
IND = os.path.join(HERE, "inputs_hunt")
os.makedirs(IND, exist_ok=True)

def run(sel, data: bytes, tag):
    p = os.path.join(IND, tag + ".bin")
    open(p, "wb").write(data)
    r = subprocess.run([os.path.join(HERE, "enc_probe"), sel, p, tag],
                       capture_output=True, text=True)
    return r.stdout.strip()

A = int(sys.argv[1]) if len(sys.argv) > 1 else 251
SELS = sys.argv[2].split(",") if len(sys.argv) > 2 else ["e00"]
NSEED = int(sys.argv[3]) if len(sys.argv) > 3 else 10
LO = int(sys.argv[4]) if len(sys.argv) > 4 else 44000
HI = int(sys.argv[5]) if len(sys.argv) > 5 else 45000
STEP = int(sys.argv[6]) if len(sys.argv) > 6 else 100

maxkept = -999999
maxkept_lines = []
n_kept_pos = 0
for sel in SELS:
    for seed in range(NSEED):
        rnd = random.Random(1000 + A * 77 + seed)
        full = bytes(rnd.randrange(A) for _ in range(HI))
        for n in range(LO, HI + 1, STEP):
            line = run(sel, full[:n], f"h_{sel}_{seed}_{n}")
            m = re.search(r"ENC=(\d+) D_IN=(-?\d+).*NB=(\d+) .*SINGLERAW=(\d)", line)
            enc, din, nb, sr = map(int, m.groups())
            if sr == 0 and nb >= 2 and din > maxkept:
                maxkept = din
                maxkept_lines = [line]
            elif sr == 0 and nb >= 2 and din == maxkept:
                maxkept_lines.append(line)
            if sr == 0 and nb >= 2 and din >= 1:
                n_kept_pos += 1
                print("KEPT-POS:", line[:300])
print(f"# A={A} sels={SELS} seeds=0..{NSEED-1} IN={LO}..{HI} step={STEP}")
print(f"# max_kept_multi_D_IN={maxkept} kept_pos_count={n_kept_pos}")
for l in maxkept_lines[:5]:
    print("MAXKEPT:", l[:400])
