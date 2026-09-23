#!/usr/bin/env python3
"""Per-header packed0-vs-packed1 compare + used-offset replay test."""
import os, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parse import parse_stream, parse_comp, build_canonical, LaneReader

BASE = os.path.dirname(os.path.abspath(__file__))

def packed_for(comp, src, upto_substream, packed_start):
    """Decode packed values for substream index upto_substream (0..3). Replay preceding substreams fully."""
    lr = LaneReader(comp["lanes"])
    order = [("lit", comp["lit_c"], comp["mode_lit"]), ("tok", comp["tok_c"], comp["mode_tok"]),
             ("len", comp["len_c"], comp["mode_len"]), ("dis", comp["dis_c"], comp["mode_dis"])]
    for si, (name, cnt, mode) in enumerate(order):
        if mode != 2:
            if si == upto_substream: return None
            continue
        meta = [lr.read(0, 3) for _ in range(11)]
        gb = lr.read(0, 32)
        mb = build_canonical(meta)
        used = 8 * bin(gb).count("1")
        pk = [lr.decode_one((packed_start + j) % 8, mb) for j in range(used)]
        if si == upto_substream:
            return pk
        # consume main symbols to advance lanes (packed_start irrelevant here; use sym 0)
        lengths = [0]*256; p = 0
        for g in range(32):
            if (gb >> g) & 1:
                for k in range(8): lengths[8*g+k] = pk[p]; p += 1
        tb = build_canonical(lengths)
        for j in range(cnt):
            lr.decode_one(j % 8, tb)
    return None

def main():
    files = sorted(glob.glob(os.path.join(BASE, "enc", "*.lzmesh")))
    n_same = n_diff = 0
    diff_rows = []
    for path in files:
        name = os.path.basename(path)
        ps = parse_stream(path); b = ps["bytes"]
        for bi, bl in enumerate(ps["blocks"]):
            if bl["type"] != "COMP": continue
            c = parse_comp(bl, b)
            if c["lanes"] is None: continue
            order = [("lit", c["mode_lit"]), ("tok", c["mode_tok"]), ("len", c["mode_len"]), ("dis", c["mode_dis"])]
            for si, (sname, mode) in enumerate(order):
                if mode != 2: continue
                p0 = packed_for(c, b, si, 0)
                p1 = packed_for(c, b, si, 1)
                if p0 == p1:
                    n_same += 1
                    uniq = sorted(set(p0))
                    print(f"SAME {name} blk{bi} {sname} n={len(p0)} uniq={uniq}")
                else:
                    n_diff += 1
                    diff_rows.append(f"{name} blk{bi} {sname}")
    print(f"\npacked start0==start1: same={n_same} differ={n_diff} total={n_same+n_diff}")
    print("differ headers:", diff_rows)

if __name__ == "__main__":
    main()
