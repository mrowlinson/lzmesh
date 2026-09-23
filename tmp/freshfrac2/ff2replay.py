#!/usr/bin/env python3
"""ff2replay.py — full stream replay from parsed substreams (own code).
Handles RAW/REPEAT symbol substreams; HUFFMAN -> opaque (raise).
Resolves sb>0 distances via lane suffix (S3.6b/S3.11) when no HUFFMAN symbols.
Returns per-token events with output spans + distances.
"""
import struct, sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2")
from ff2parse import walk, split_byteregion, tok_fields, decode_len, dist_from_parts, lane_geometry, lane_read_bits

def decode_distances(enc, b, sp):
    """returns list[int] distances. Raises if HUFFMAN symbols present."""
    dsyms = sp["dist"]
    if dsyms is None: raise ValueError("dist HUFFMAN opaque")
    need_suffix = any(((s >> 3) & 0x1F) > 0 for s in dsyms)
    suffixes = [0] * len(dsyms)
    if need_suffix:
        if any(m == 2 for m in b["modes"][:4]):
            # symbols Huffman present: suffix start unknown
            raise ValueError("suffix+HUFFMAN opaque")
        geo = lane_geometry(enc, b)
        if geo.get("empty"): raise ValueError("suffix needed but lanes empty")
        # suffix pass: batches of 16, lane i%8, starting bit0 (no prior lane use)
        for i, s in enumerate(dsyms):
            sb = (s >> 3) & 0x1F
            lane = i % 8
            suffixes[i] = lane_read_bits(geo, lane, 0, sb)
    return [dist_from_parts(s, su) for s, su in zip(dsyms, suffixes)]

def replay_stream(enc):
    """returns (outlen, blocks_events, status). events per comp block:
    list of dicts: {ti, tok, lit_run, match_len, dist, new, rep, out_lit0, out_m0}
    out_* = output offsets (lit run start, match start)."""
    blocks, st = walk(enc)
    if st not in ("ok", "trailing"): return 0, [], f"walk:{st}"
    recent = [1, 1, 1, 1]
    outlen = 0
    all_ev = []
    for bi, b in enumerate(blocks):
        if b["tag"] == 0xFF: continue
        if b["tag"] == 0x00:
            outlen += b["ds"]; all_ev.append(("raw", b["ds"])); continue
        sp = split_byteregion(enc, b)
        for nm in ["lit", "tok", "len", "dist"]:
            if sp[nm] is None:
                return outlen, all_ev, f"b{bi}:{nm}-HUFFMAN-opaque"
        lit, tok, Lb = sp["lit"], sp["tok"], sp["len"]
        try:
            dists = decode_distances(enc, b, sp)
        except ValueError as e:
            return outlen, all_ev, f"b{bi}:{e}"
        litcur = 0; lencur = 0; distcur = 0
        evs = []
        if outlen == 0:
            if len(lit) < 1: return outlen, all_ev, f"b{bi}:firstbyte-nolit"
            litcur = 1; outlen = 1
            evs.append({"first": lit[0]})
        for ti, t in enumerate(tok):
            f = tok_fields(t)
            lr, lencur = decode_len(f["lit"], 3, Lb, lencur)
            mc, lencur = decode_len(f["ls"], f["lim"], Lb, lencur)
            ml = mc + 2
            if f["new"]:
                if distcur >= len(dists): return outlen, all_ev, f"b{bi}:dist-exhaust"
                d = dists[distcur]; distcur += 1; sel = 4
            else:
                d = recent[f["rep"]]; sel = f["rep"]
            # move-to-front
            for j in range(min(sel, 3), 0, -1): recent[j] = recent[j - 1]
            recent[0] = d
            ev = {"ti": ti, "tok": f"{t:02x}", "lit_run": lr, "match_len": ml,
                  "dist": d, "new": f["new"], "rep": f["rep"],
                  "out_lit0": outlen, "out_m0": outlen + lr}
            outlen += lr + ml
            litcur += lr
            evs.append(ev)
        # terminator check: last token ml==2 @rep0?
        all_ev.append((f"comp{bi}", evs, {"litc": len(lit), "litused": litcur,
                      "lenc": len(Lb), "lenused": lencur, "distc": len(dists),
                      "distused": distcur, "ds": b["ds"],
                      "written": outlen}))
    return outlen, all_ev, "ok"

if __name__ == "__main__":
    enc = open(sys.argv[1], "rb").read()
    outlen, evs, st = replay_stream(enc)
    print(f"replay {sys.argv[1]} status={st} outlen={outlen}")
    for e in evs:
        if e[0] == "raw": print(f"  raw ds={e[1]}"); continue
        name, toks, tail = e
        print(f"  {name} tail={tail}")
        for t in toks:
            print(f"    {t}")
