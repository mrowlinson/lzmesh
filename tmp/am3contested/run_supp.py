#!/usr/bin/env python3
"""run_supp.py — supplemental cells: clean window, clean tradeoffs, size/pos, short-scan.
Reuses run_grid2.do_cell + cell_builder.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_grid2 as R
from cell_builder import build_cell, plant_equalities, mlen
from gen_contested import lcg_fill
import json

HERE = os.path.dirname(os.path.abspath(__file__))

def aux2():
    # clean window L<=d1 (+boundary L=d1+1)
    for (d1, d2) in [(10, 40), (14, 44), (20, 60)]:
        for L in sorted(set([9, d1 - 1, d1, d1 + 1, min(20, d1 + 4)])):
            if L < 9 or L > 32: continue
            b, m = build_cell(300, 200, [d1, d2], L)
            R.do_cell(f"s2-clean-d{d1}-{d2}-L{L:02d}", b, 200, [d1, d2], L, "supp-clean", m, 0x1234)

def tradeoff_clean():
    # near=16 far=48, Lmax<=16 (disjoint)
    for (Ln, Lf) in [(16,9),(9,16),(16,12),(12,16),(14,10),(10,14),(16,16),(13,11)]:
        b, m = R.build_tradeoff_cell(300, 200, 16, Ln, 48, Lf)
        R.do_cell(f"s2-trade-n16x{Ln}-f48x{Lf}", b, 200, [16, 48], f"{Ln}v{Lf}", "supp-trade", m, 0x1234)
    for (Ln, Lf) in [(20,12),(12,20),(20,16),(16,20)]:
        b, m = R.build_tradeoff_cell(300, 200, 20, Ln, 60, Lf)
        R.do_cell(f"s2-trade-n20x{Ln}-f60x{Lf}", b, 200, [20, 60], f"{Ln}v{Lf}", "supp-trade", m, 0x1234)

def start_clean():
    # clean-window start: (16,48) L12 at P=49 (earliest P=d2+1)
    b, m = build_cell(300, 49, [16, 48], 12)
    R.do_cell("s2-startclean-d16-48-L12-P49", b, 49, [16, 48], 12, "supp-start", m, 0x1234)
    b, m = build_cell(300, 41, [12, 40], 12)
    R.do_cell("s2-startclean-d12-40-L12-P41", b, 41, [12, 40], 12, "supp-start", m, 0x1234)

def size_experiment():
    # SAME prefix bytes 0..299 (contest at 200), different total N -> hash_bits effect?
    base, m0 = build_cell(300, 200, [12, 40], 12)
    # N=300 already run (x-clean-d12-40-L12). Now N=8000 with identical first 300 bytes:
    big = bytearray(lcg_fill(8000, 0x1234))
    # NOTE lcg_fill(8000) first 300 bytes == lcg_fill(300) bytes (same seed, prefix) -> rebuild contest identically:
    # easiest: copy base[0:300] into big[0:300] (contest+helpers identical), rest filler (lcg continues? big already lcg; overwrite prefix)
    big[0:300] = bytes(base[0:300])
    # helpers in base at ~ (225+?) inside prefix; big has no extra helpers beyond 300 (fine, prefix helpers force COMP? 8000B mostly random + 300B prefix with matches -> COMP? block1 will include matches; check)
    meta = {"helpers": m0["helpers"], "contest_span": m0["contest_span"]}
    R.do_cell("s2-size-N8000-P200-d12-40-L12", big, 200, [12, 40], 12, "supp-size", meta, 0x1234)
    # also (4,20) L12 at P200 N8000 vs N300 (a-d4-20-L12): does winner/coverage change with N?
    base2, m2 = build_cell(300, 200, [4, 20], 12)
    big2 = bytearray(lcg_fill(8000, 0x1234))
    big2[0:300] = bytes(base2[0:300])
    meta2 = {"helpers": m2["helpers"], "contest_span": m2["contest_span"]}
    R.do_cell("s2-size-N8000-P200-d4-20-L12", big2, 200, [4, 20], 12, "supp-size", meta2, 0x1234)

def short_scan():
    # single-match discovery: one planted match (d,L), L<=d (fresh, no cover), measure START vs LIT at P
    for d in [1, 2, 3, 4, 5, 6, 7, 8, 12, 16, 24, 32]:
        Ls = [L for L in [2, 3, 4, 5, 6, 7, 8, 9, 10] if L <= d]
        if d >= 9:
            Ls += [12, 16]
        for L in Ls:
            # single distance contest (dlist=[d]) at P=200 N=300 + helpers
            b, m = build_cell(300, 200, [d], L)
            R.do_cell(f"s2-short-d{d:02d}-L{L:02d}", b, 200, [d], L, "supp-short", m, 0x1234)

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "clean"): aux2()
    if which in ("all", "trade"): tradeoff_clean()
    if which in ("all", "start"): start_clean()
    if which in ("all", "size"): size_experiment()
    if which in ("all", "short"): short_scan()
    json.dump(R.results, open(os.path.join(HERE, f"results2_supp_{which}.json"), "w"), indent=1)
    for r in R.results:
        print(f"{r['cell']} enc={r.get('enc_len')} {r.get('accept')} rt={r.get('roundtrip')} "
              f"blk={r.get('blocks')} solved={r.get('solved')} winner={r.get('winner_at_P')} ties9={r.get('ties_at_9')}")
    R.RAWLOG.close()
