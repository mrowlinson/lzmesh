#!/usr/bin/env python3
"""y8: oracle lift-scan KO@[0,1918) — can oracle serve take@1918? pool."""
import sys, os, multiprocessing as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
Q = 1918

def arm(pos):
    try:
        v = ko_vals(d, pos, 1)[0]
        dd = bytearray(d); dd[pos] = v
        oo = enc(OP, bytes(dd))
        ott, _ = mb_takes(oo)
        t = has_take(ott, Q)
        if t is not None:
            return (pos, v, t[:4], len(oo), len(ott))
        return None
    except Exception as e:
        return (pos, -1, str(e)[:60], 0, 0)

if __name__ == "__main__":
    with mp.Pool(8) as pool:
        res = pool.map(arm, range(0, Q), chunksize=32)
    hits = [r for r in res if r]
    errs = [r for r in hits if r[1] == -1]
    lifts = [r for r in hits if r[1] != -1]
    print(f"scanned=1918 hits={len(lifts)} errs={len(errs)}")
    for (pos, v, t, ln, nt) in lifts:
        print(f"  lift KO@{pos}={v:#x}: o-take@1918={t} olen={ln} ontakes={nt}")
    for r in errs:
        print(f"  ERR {r}")
