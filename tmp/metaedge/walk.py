#!/usr/bin/env python3
"""Walk S3.8 headers on all encodes with own decoder. Reports per-header match/mismatch."""
import os, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parse import parse_stream, parse_comp, walk_headers

BASE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(BASE, "enc")

def run(start_lane=0, verbose=True):
    files = sorted(glob.glob(os.path.join(ENC, "*.lzmesh")))
    total_h = 0
    ok_h = 0
    rows = []
    for path in files:
        name = os.path.basename(path)
        ps = parse_stream(path)
        b = ps["bytes"]
        for bi, bl in enumerate(ps["blocks"]):
            if bl["type"] != "COMP":
                continue
            c = parse_comp(bl, b)
            n_huff = sum(1 for k in ("mode_lit","mode_tok","mode_len","mode_dis") if c[k] == 2)
            if n_huff == 0:
                continue
            w = walk_headers(c, b, start_lane=start_lane)
            for h in w["headers"]:
                if h.get("skipped"):
                    continue
                total_h += 1
                v = h.get("verdict")
                if v == "OK":
                    ok_h += 1
                rows.append((name, bi, h))
                if verbose:
                    print(f"{name} blk{bi} {h['substream']:9s} cnt={h['count']:6d} "
                          f"meta={h.get('meta_lengths')} max={h.get('meta_max')} "
                          f"kr={h.get('meta_kraft_frac')} k10={h.get('meta_kraft10')} "
                          f"gb={h.get('group_bitmap'):08x} pc={h.get('popcount')} used={h.get('used_claimed')} "
                          f"nz={h.get('meta_nzcount')} dist={h.get('meta_distinct_nz')} "
                          f"pkR={h.get('packed_range')} mainMax={h.get('main_max')} mainKr={h.get('main_kraft_frac')} "
                          f"mainNz={h.get('main_nz')} syms={h.get('syms_decoded')}/{h['count']} distinct={h.get('syms_distinct')} "
                          f"VERDICT={v}")
    print(f"\nstart_lane={start_lane}: headers_total={total_h} ok={ok_h} fail={total_h-ok_h}")
    return rows

if __name__ == "__main__":
    sl = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    run(start_lane=sl)
