#!/usr/bin/env python3
"""Degenerate-meta + limits + start-lane matrix analysis. Own decoder."""
import os, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parse import parse_stream, parse_comp, walk_headers

BASE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(BASE, "enc")

def collect(start_lane=0):
    files = sorted(glob.glob(os.path.join(ENC, "*.lzmesh")))
    out = []
    for path in files:
        name = os.path.basename(path)
        ps = parse_stream(path)
        b = ps["bytes"]
        for bi, bl in enumerate(ps["blocks"]):
            if bl["type"] != "COMP":
                continue
            c = parse_comp(bl, b)
            if c["lanes"] is None:
                continue
            if not any(c[k] == 2 for k in ("mode_lit","mode_tok","mode_len","mode_dis")):
                continue
            w = walk_headers(c, b, start_lane=start_lane)
            for h in w["headers"]:
                if h.get("skipped"):
                    continue
                out.append((name, bi, c, h))
                if h.get("verdict") != "OK":
                    break
    return out

def main():
    rows = collect(0)
    print(f"headers_walked={len(rows)}")
    # meta length stats
    allmeta = []
    for _, _, _, h in rows:
        if h.get("meta_lengths") and len(h["meta_lengths"]) == 11:
            allmeta.extend(h["meta_lengths"])
    from collections import Counter
    print("meta_value_hist=", dict(sorted(Counter(allmeta).items())))
    print("meta_min=", min(allmeta), "meta_max=", max(allmeta),
          "nz_min=", min(v for v in allmeta if v), "count_total=", len(allmeta))
    over5 = sum(1 for v in allmeta if v > 5)
    over7 = sum(1 for v in allmeta if v > 7)
    print(f"meta_gt5={over5} meta_gt7={over7} (field cap 7, encoder-claimed cap 5)")
    # degenerate: meta nz==2 and both len 1 (two-symbol 1-bit)
    print("\n--- degenerate candidates (meta nz==2, max==1) ---")
    n_deg = 0
    for name, bi, c, h in rows:
        m = h.get("meta_lengths")
        if not m or len(m) != 11:
            continue
        nz = [i for i, v in enumerate(m) if v != 0]
        if len(nz) == 2 and all(m[i] == 1 for i in nz):
            n_deg += 1
            pk = h.get("packed", [])
            uniq = sorted(set(pk))
            print(f"{name} blk{bi} {h['substream']:9s} pair={nz} packed_uniq={uniq} "
                  f"packed_n={len(pk)} mainMax={h.get('main_max')} mainNz={h.get('main_nz')} "
                  f"gb={h.get('group_bitmap'):08x} verdict={h.get('verdict')}")
    print(f"degenerate_two_symbol_1bit={n_deg}")
    # single-packed-value headers
    print("\n--- single-packed-value headers (all packed identical) ---")
    n_single = 0
    for name, bi, c, h in rows:
        pk = h.get("packed", [])
        if pk and len(set(pk)) == 1:
            n_single += 1
            m = h["meta_lengths"]
            nz = [i for i, v in enumerate(m) if v != 0]
            print(f"{name} blk{bi} {h['substream']:9s} value={pk[0]} n={len(pk)} meta_nz={nz} "
                  f"meta={m} mainNz={h.get('main_nz')} verdict={h.get('verdict')}")
    print(f"single_packed={n_single}")
    # group bitmap stats
    print("\n--- group_bitmap ---")
    pcs = [h["popcount"] for _, _, _, h in rows if "popcount" in h]
    print(f"pc_min={min(pcs)} pc_max={max(pcs)} pc_zero_count={sum(1 for p in pcs if p==0)}")
    # main max stats
    mm = [h["main_max"] for _, _, _, h in rows if "main_max" in h]
    print(f"main_max_min={min(mm)} main_max_max={max(mm)} main_gt10={sum(1 for v in mm if v>10)}")

if __name__ == "__main__":
    main()
