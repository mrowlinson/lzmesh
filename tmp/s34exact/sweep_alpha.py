#!/usr/bin/env python3
"""sweep_alpha: fixed IN, sweep alphabet size x seeds x selectors.
Goal: find kept (non-single-raw) outputs with D_IN near/above 0."""
import os, subprocess, random, sys
HERE = os.path.dirname(os.path.abspath(__file__))
IN = os.path.join(HERE, "inputs_alpha")
os.makedirs(IN, exist_ok=True)

def run(sel_hex, data: bytes, tag):
    p = os.path.join(IN, tag + ".bin")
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
SEEDS = range(3)
SELS = ["e00", "e01", "e05", "e09"]

print(f"# IN={IN_SIZE} alphas={ALPHAS}")
for A in ALPHAS:
    for seed in SEEDS:
        rnd = random.Random(1000 + A * 77 + seed)
        data = bytes(rnd.randrange(A) for _ in range(IN_SIZE))
        for sel in SELS:
            tag = f"a{A}_s{seed}_{sel}"
            line = run(sel, data, tag)
            d = parse(line)
            # print only interesting: kept non-single-raw with D_IN >= -30, or any with NB>1
            try:
                din = int(d.get("D_IN", -999999))
                sr = d.get("SINGLERAW", "?")
                nb = d.get("NB", "?")
            except Exception:
                print(line); continue
            if sr == "0" and din >= -30:
                print(line)
            elif sr == "1" and IN_SIZE >= 20000:
                # large single-raw is evidence of fallback; print one per alpha
                pass
print("# done sweep_alpha", file=sys.stderr)
