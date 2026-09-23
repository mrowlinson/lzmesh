#!/usr/bin/env python3
"""own edge bisector. usage: sweep.py <alph> <seed> <level> <lo> <hi> <step>
scans nblocks across range, prints transitions. nblocks = count of b-lines.
singleRAW flagged when enc==n+6 and b0 RAW."""
import random, subprocess, sys, os, re

D = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(D, "probe")

def gen(alph, seed, n, path):
    r = random.Random(seed)
    with open(path, "wb") as f:
        f.write(bytes(r.randrange(alph) for _ in range(n)))

def probe(level, path):
    lz = path + ".lz"
    p = subprocess.run([PROBE, str(level), path, lz], capture_output=True, text=True)
    out = p.stdout
    nblocks = len(re.findall(r"^b\d+ ", out, re.M))
    m = re.search(r"n=(\d+) level=\d+ enc=(\d+)", out)
    n, enc = int(m.group(1)), int(m.group(2))
    raw0 = bool(re.search(r"^b0 RAW", out, re.M))
    single_raw = (nblocks == 1 and raw0 and enc == n + 6)
    overs = re.findall(r"over b\d+ ci(\d+) sum=(\d+) budget=(\d+) over=([+-]\d+) (\w+)", out)
    dss = re.findall(r"^b\d+ (?:COMP ds=(\d+)|RAW ds=(\d+))", out, re.M)
    ds = [int(a or b) for a, b in dss]
    return {"n": n, "enc": enc, "nb": nblocks, "sr": single_raw,
            "over": [(int(c), int(s), int(bg), o, k) for c, s, bg, o, k in overs],
            "ds": ds, "raw": p.returncode, "out": out}

def main():
    alph, seed, level = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    lo, hi, step = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    tmp = os.path.join(D, "sweep.bin")
    prev = None
    n = lo
    while n <= hi:
        gen(alph, seed, n, tmp)
        c = probe(level, tmp)
        tag = "SR" if c["sr"] else ""
        line = f"n={n} nb={c['nb']}{tag} ds={c['ds']} over={[(o[3],o[4]) for o in c['over']]}"
        if prev is None or (c["nb"], c["sr"]) != (prev["nb"], prev["sr"]):
            print("EDGE " + line, flush=True)
        prev = c
        n += step
    # fine bisect each coarse transition is manual second pass
if __name__ == "__main__":
    main()
