#!/usr/bin/env python3
"""ff2full.py — full decode: RAW/REPEAT/HUFFMAN substreams + replay + verify.
Usage: ff2full.py <enc> [<orig>] [--join|--split]
"""
import struct, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2")
import ff2huff
from ff2parse import walk, split_byteregion, tok_fields, decode_len, dist_from_parts, lane_geometry
from ff2huff import Lanes, decode_huffman_stream, decode_dist_suffixes

def full_substreams(enc, b):
    sp = split_byteregion(enc, b)
    counts = [b["litc"], b["tokc"], b["lenc"], b["distc"]]
    names = ["lit", "tok", "len", "dist"]
    need_h = any(sp[nm] is None for nm in names)
    lanes = None
    if need_h:
        geo = lane_geometry(enc, b)
        if geo.get("empty"): raise ValueError("HUFFMAN+empty-lanes")
        lanes = Lanes(geo)
    out = {}
    dist_syms = None
    for nm, c in zip(names, counts):
        v = sp[nm]
        if v is not None:
            out[nm] = v
        else:
            out[nm] = bytes(decode_huffman_stream(lanes, c))
    # suffix pass if any sb>0
    syms = out["dist"]
    if any(((s >> 3) & 0x1F) > 0 for s in syms):
        if lanes is None:
            geo = lane_geometry(enc, b)
            if geo.get("empty"): raise ValueError("suffix+empty-lanes")
            lanes = Lanes(geo)
        sufs = decode_dist_suffixes(lanes, syms)
    else:
        sufs = [0] * len(syms)
    out["dists"] = [dist_from_parts(s, su) for s, su in zip(syms, sufs)]
    return out

def replay_full(enc):
    blocks, st = walk(enc)
    if st not in ("ok", "trailing"): return None, f"walk:{st}"
    recent = [1, 1, 1, 1]
    out = bytearray()
    info = []
    for bi, b in enumerate(blocks):
        if b["tag"] == 0xFF: continue
        if b["tag"] == 0x00:
            base = b["off"]
            out += enc[base + 5: base + 5 + b["ds"]]
            info.append(("raw", b["ds"])); continue
        try:
            fs = full_substreams(enc, b)
        except ValueError as e:
            return None, f"b{bi}:{e}"
        lit, tok, Lb, dists = fs["lit"], fs["tok"], fs["len"], fs["dists"]
        litcur = 0; lencur = 0; distcur = 0
        evs = []
        bstart = len(out); bend = bstart + b["ds"]
        if len(out) == 0:
            if len(lit) < 1: return None, f"b{bi}:firstbyte-nolit"
            out.append(lit[0]); litcur = 1
            evs.append({"first": lit[0]})
        for ti, t in enumerate(tok):
            f = tok_fields(t)
            lr, lencur = decode_len(f["lit"], 3, Lb, lencur)
            mc, lencur = decode_len(f["ls"], f["lim"], Lb, lencur)
            ml = mc + 2
            if f["new"]:
                if distcur >= len(dists): return None, f"b{bi}:dist-exhaust"
                d = dists[distcur]; distcur += 1; sel = 4
            else:
                d = recent[f["rep"]]; sel = f["rep"]
            for j in range(min(sel, 3), 0, -1): recent[j] = recent[j - 1]
            recent[0] = d
            ev = {"ti": ti, "tok": f"{t:02x}", "lit_run": lr, "match_len": ml,
                  "dist": d, "new": f["new"], "rep": f["rep"],
                  "out_lit0": len(out), "out_m0": len(out) + lr}
            for _ in range(lr):
                if len(out) >= bend: break  # OVER terminator: clamp to ds
                if litcur >= len(lit): return None, f"b{bi}:lit-exhaust"
                out.append(lit[litcur]); litcur += 1
            if d < 1 or d > len(out): return None, f"b{bi}:C13 d={d} w={len(out)}"
            for _ in range(ml):
                if len(out) >= bend: break
                out.append(out[len(out) - d])
            ev["out_end"] = len(out)
            evs.append(ev)
            if len(out) >= bend: break
        info.append((f"comp{bi}", evs, {"lit": f"{litcur}/{len(lit)}",
                    "len": f"{lencur}/{len(Lb)}", "dist": f"{distcur}/{len(dists)}",
                    "ds": b["ds"]}))
    return bytes(out), info

if __name__ == "__main__":
    if "--join" in sys.argv: ff2huff.LENPACK_JOIN = True
    enc = open(sys.argv[1], "rb").read()
    out, info = replay_full(enc)
    if out is None:
        print(f"FAIL {info}"); sys.exit(1)
    print(f"ok outlen={len(out)}")
    if len(sys.argv) >= 3 and not sys.argv[2].startswith("--"):
        orig = open(sys.argv[2], "rb").read()
        print("VERIFY:", "EXACT" if out == orig else f"MISMATCH orig={len(orig)}")
    for e in info:
        if e[0] == "raw": print(f"  raw ds={e[1]}"); continue
        print(f"  {e[0]} tail={e[2]} ntok={len([t for t in e[1] if 'ti' in t])}")
