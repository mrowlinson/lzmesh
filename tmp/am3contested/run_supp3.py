#!/usr/bin/env python3
"""run_supp3.py — seed sweep (chance vs systematic), fine pos, far-short, d1/d2, clean@5000.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_grid2 as R
from cell_builder import build_cell, mlen
from gen_contested import lcg_fill
import json

HERE = os.path.dirname(os.path.abspath(__file__))

def seedsweep():
    # SAME contest-span bytes (from seed0), DIFFERENT filler (seeds 1..8). Tests collision-chance.
    base0, m0 = build_cell(300, 200, [12, 40], 12, seed=0x1234)
    span = sorted(m0["contest_span"])
    lo, hi = span[0], span[-1] + 1
    spanbytes = bytes(base0[lo:hi])
    # N=300 P=200 (near regime): expect stable near?
    for s in range(1, 9):
        b, m = build_cell(300, 200, [12, 40], 12, seed=0x1000 + s)
        b[lo:hi] = spanbytes
        # re-verify contest intact
        assert mlen(b, 200, 12) >= 12 and mlen(b, 200, 40) >= 12, (s, mlen(b,200,12), mlen(b,200,40))
        R.do_cell(f"s4-seed300-{s}-d12-40-L12", b, 200, [12, 40], 12, "supp3-seed", m, 0x1000+s)
    # N=8000 P=1200 (pos1000 block, far regime): same block bytes except filler seeds
    for s in range(1, 9):
        b300, m300 = build_cell(300, 200, [12, 40], 12, seed=0x2000 + s)
        b300[lo:hi] = spanbytes
        big = bytearray(lcg_fill(8000, 0x3000 + s))
        big[1000:1300] = bytes(b300[0:300])
        P = 1200
        meta = {"helpers": [(h+1000, dh, Lh) for (h, dh, Lh) in m300["helpers"]],
                "contest_span": [c+1000 for c in m300["contest_span"]]}
        assert mlen(big, P, 12) >= 12 and mlen(big, P, 40) >= 12
        R.do_cell(f"s4-seed1k-{s}-d12-40-L12", big, P, [12, 40], 12, "supp3-seed", meta, 0x3000+s)

def finepos():
    base, m0 = build_cell(300, 200, [12, 40], 12)
    for off in [200, 400, 600, 800]:
        big = bytearray(lcg_fill(8000, 0x777))
        big[off:off+300] = bytes(base[0:300])
        P = off + 200
        meta = {"helpers": [(h+off, dh, Lh) for (h, dh, Lh) in m0["helpers"]],
                "contest_span": [c+off for c in m0["contest_span"]]}
        R.do_cell(f"s4-fpos{off}-d12-40-L12", big, P, [12, 40], 12, "supp3-fpos", meta, 0x1234)

def farshort():
    for d in [64, 256, 1024]:
        for L in [3, 9]:
            N = 300 if d < 200 else 1500
            P = 200 if d < 200 else 1200
            b, m = build_cell(N, P, [d], L)
            R.do_cell(f"s4-far-d{d}-L{L:02d}", b, P, [d], L, "supp3-far", m, 0x1234)

def d1d2short():
    # single-distance d=1,2 with L>d (overlap/run) — coverage counts as found.
    from cell_builder import ties_at
    for d in [1, 2]:
        for L in [2, 3, 4, 5]:
            b, m = build_cell(300, 200, [d], L)
            R.do_cell(f"s4-short-d{d:02d}-L{L:02d}", b, 200, [d], L, "supp3-short", m, 0x1234)

def clean5000():
    for (d1, d2) in [(12, 40), (16, 48)]:
        b, m = build_cell(8000, 5000, [d1, d2], 12)
        R.do_cell(f"s4-clean5k-d{d1}-{d2}-L12", b, 5000, [d1, d2], 12, "supp3-5k", m, 0x1234)

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "seed"): seedsweep()
    if which in ("all", "fpos"): finepos()
    if which in ("all", "far"): farshort()
    if which in ("all", "short"): d1d2short()
    if which in ("all", "c5k"): clean5000()
    json.dump(R.results, open(os.path.join(HERE, f"results2_supp3_{which}.json"), "w"), indent=1)
    for r in R.results:
        print(f"{r['cell']} enc={r.get('enc_len')} {r.get('accept')} rt={r.get('roundtrip')} "
              f"solved={r.get('solved')} winner={r.get('winner_at_P')} ties9={r.get('ties_at_9')}")
    R.RAWLOG.close()
