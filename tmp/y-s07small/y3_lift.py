#!/usr/bin/env python3
"""y3: exhaustive port lift-scan KO@[0,1263) — which KOs reveal take@1263? pool."""
import sys, os, multiprocessing as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
Q = 1263

def arm(pos):
    try:
        v = ko_vals(d, pos, 1)[0]
        dd = bytearray(d); dd[pos] = v
        pp = enc(PB, bytes(dd))
        btt, _ = mb_takes(pp)
        t = has_take(btt, Q)
        if t is not None:
            return (pos, v, t[:4], len(pp), len(btt))
        return None
    except Exception as e:
        return (pos, -1, str(e)[:60], 0, 0)

if __name__ == "__main__":
    with mp.Pool(8) as pool:
        res = pool.map(arm, range(0, Q), chunksize=32)
    hits = [r for r in res if r]
    errs = [r for r in hits if r[1] == -1]
    lifts = [r for r in hits if r[1] != -1]
    print(f"scanned=1263 hits={len(lifts)} errs={len(errs)}")
    for (pos, v, t, ln, nt) in lifts:
        print(f"  lift KO@{pos}={v:#x}: take@1263={t} blen={ln} ntakes={nt}")
    for r in errs:
        print(f"  ERR {r}")
