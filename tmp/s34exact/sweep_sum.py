#!/usr/bin/env python3
"""sweep_sum: compact summary per (alpha,sel): D_IN, NB, SINGLERAW for each seed."""
import os, subprocess, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
IND = os.path.join(HERE, "inputs_sum")
os.makedirs(IND, exist_ok=True)

def run(sel_hex, data: bytes, tag):
    p = os.path.join(IND, tag + ".bin")
    open(p, "wb").write(data)
    r = subprocess.run([os.path.join(HERE, "enc_probe"), sel_hex, p, tag],
                       capture_output=True, text=True)
    return r.stdout.strip()

def parse(line):
    d = {}
    for tok in line.split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            d[k] = v
    return d

IN_SIZE = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
ALPHAS = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else [32,64,96,128,160,192,224,256]
NSEED = int(sys.argv[3]) if len(sys.argv) > 3 else 2
SELS = ["e00", "e05"]

for A in ALPHAS:
    for sel in SELS:
        outs = []
        for seed in range(NSEED):
            rnd = random.Random(1000 + A * 77 + seed)
            data = bytes(rnd.randrange(A) for _ in range(IN_SIZE))
            line = run(sel, data, f"s{IN_SIZE}_a{A}_{sel}_{seed}")
            d = parse(line)
            outs.append(f"D_IN={d.get('D_IN')} NB={d.get('NB')} SR={d.get('SINGLERAW')} ENC={d.get('ENC')}")
        print(f"IN={IN_SIZE} A={A} SEL={sel} :: {' | '.join(outs)}")
