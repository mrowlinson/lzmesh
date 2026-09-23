#!/usr/bin/env python3
"""Alternative-used + start-lane matrix tests with own decoder."""
import os, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parse import parse_stream, parse_comp, walk_headers, SUBSTREAMS, build_canonical, LaneReader

BASE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(BASE, "enc")

def walk_used_alt(comp, src, used_fn):
    """Same as walk_headers but used computed by used_fn(popcount). start_lane=0."""
    if comp["lanes"] is None:
        return {"headers": []}
    lr = LaneReader(comp["lanes"])
    headers = []
    for idx, name, cnt_key, mode_key in SUBSTREAMS:
        cnt = comp[cnt_key]; mode = comp[mode_key]
        if mode != 2:
            continue
        h = {"substream": name, "count": cnt}
        meta = []
        for k in range(11):
            v = lr.read(0, 3)
            if v is None:
                h["verdict"] = "META-OVERRUN"; headers.append(h); break
            meta.append(v)
        else:
            gb = lr.read(0, 32)
            if gb is None:
                h["verdict"] = "BITMAP-OVERRUN"; headers.append(h); break
            h["gb"] = gb
            pc = bin(gb).count("1")
            used = used_fn(pc)
            h["used"] = used
            mb = build_canonical(meta)
            if mb is None or "error" in mb or not mb["kraft_ok"]:
                h["verdict"] = "META-KRAFT-FAIL"; headers.append(h); break
            pk = []
            fail = None
            for j in range(used):
                s = lr.decode_one((0 + j) % 8, mb)
                if s is None: fail = f"overrun j={j}"; break
                if isinstance(s, tuple): fail = f"hole j={j}"; break
                pk.append(s)
            if fail: h["verdict"] = "PACKED-FAIL:" + fail; headers.append(h); break
            if any(v < 0 or v > 10 for v in pk):
                h["verdict"] = "PACKED-RANGE-FAIL"; headers.append(h); break
            lengths = [0]*256
            p = 0
            # scatter needs exactly 8 per set group; if used != 8*pc this mismatches
            need = 8 * pc
            if used < need:
                h["verdict"] = f"SCATTER-SHORT used={used} need={need}"; headers.append(h); break
            for g in range(32):
                if (gb >> g) & 1:
                    for k in range(8):
                        lengths[8*g+k] = pk[p]; p += 1
            # leftover packed symbols ignored (used > need)
            tb = build_canonical(lengths)
            if tb is None or "error" in tb or not tb["kraft_ok"]:
                h["verdict"] = "MAIN-KRAFT-FAIL"; headers.append(h); break
            syms = 0
            for j in range(cnt):
                s = lr.decode_one(j % 8, tb)
                if s is None or isinstance(s, tuple):
                    fail = f"sym j={j}"; break
                syms += 1
            else:
                h["verdict"] = "OK"; headers.append(h); continue
            h["verdict"] = "SYMS-FAIL:" + fail; headers.append(h); break
            continue
        break
    return {"headers": headers}

def test_used():
    files = sorted(glob.glob(os.path.join(ENC, "*.lzmesh")))
    alts = {
        "used=8*pc (claimed)": lambda pc: 8*pc,
        "used=pc": lambda pc: pc,
        "used=256": lambda pc: 256,
        "used=8*pc+8": lambda pc: 8*pc+8,
        "used=8*pc-8": lambda pc: 8*pc-8,
    }
    for aname, fn in alts.items():
        tot = ok = 0
        first_fails = []
        for path in files:
            ps = parse_stream(path); b = ps["bytes"]
            for bl in ps["blocks"]:
                if bl["type"] != "COMP": continue
                c = parse_comp(bl, b)
                if c["lanes"] is None: continue
                if not any(c[k] == 2 for k in ("mode_lit","mode_tok","mode_len","mode_dis")): continue
                w = walk_used_alt(c, b, fn)
                for h in w["headers"]:
                    tot += 1
                    if h.get("verdict") == "OK": ok += 1
                    elif len(first_fails) < 3:
                        first_fails.append(f"{os.path.basename(path)}:{h['substream']}:{h.get('verdict')}")
                # walk_used_alt breaks per block on fail; count only walked
        print(f"{aname:22s} walked={tot} ok={ok} fail={tot-ok} e.g.{first_fails}")

def walk_split_lane(comp, src, packed_start, sym_start):
    """Vary packed vs symbol start lanes independently."""
    if comp["lanes"] is None:
        return {"headers": []}
    lr = LaneReader(comp["lanes"])
    headers = []
    for idx, name, cnt_key, mode_key in SUBSTREAMS:
        cnt = comp[cnt_key]; mode = comp[mode_key]
        if mode != 2:
            continue
        h = {"substream": name, "count": cnt}
        meta = []
        for k in range(11):
            v = lr.read(0, 3)
            if v is None: h["verdict"]="META-OVERRUN"; headers.append(h); break
            meta.append(v)
        else:
            gb = lr.read(0, 32)
            if gb is None: h["verdict"]="BITMAP-OVERRUN"; headers.append(h); break
            mb = build_canonical(meta)
            if mb is None or "error" in mb or not mb["kraft_ok"]:
                h["verdict"]="META-KRAFT-FAIL"; headers.append(h); break
            used = 8*bin(gb).count("1")
            if gb == 0: h["verdict"]="BITMAP-ZERO"; headers.append(h); break
            pk=[]; fail=None
            for j in range(used):
                s = lr.decode_one((packed_start+j)%8, mb)
                if s is None: fail=f"overrun j={j}"; break
                if isinstance(s, tuple): fail=f"hole j={j}"; break
                pk.append(s)
            if fail: h["verdict"]="PACKED-FAIL:"+fail; headers.append(h); break
            if any(v<0 or v>10 for v in pk): h["verdict"]="PACKED-RANGE-FAIL"; headers.append(h); break
            lengths=[0]*256; p=0
            for g in range(32):
                if (gb>>g)&1:
                    for k in range(8): lengths[8*g+k]=pk[p]; p+=1
            tb = build_canonical(lengths)
            if tb is None or "error" in tb or not tb["kraft_ok"]:
                h["verdict"]="MAIN-KRAFT-FAIL"; headers.append(h); break
            for j in range(cnt):
                s = lr.decode_one((sym_start+j)%8, tb)
                if s is None or isinstance(s, tuple): fail=f"sym j={j}"; break
            else:
                h["verdict"]="OK"; headers.append(h); continue
            h["verdict"]="SYMS-FAIL:"+fail; headers.append(h); break
            continue
        break
    return {"headers": headers}

def test_matrix():
    files = sorted(glob.glob(os.path.join(ENC, "*.lzmesh")))
    print("packed_start x sym_start -> ok/walked (fail detail for first block)")
    for ps_ in [0, 1]:
        for ss in [0, 1]:
            tot=ok=0
            for path in files:
                p = parse_stream(path); b = p["bytes"]
                for bl in p["blocks"]:
                    if bl["type"]!="COMP": continue
                    c = parse_comp(bl,b)
                    if c["lanes"] is None: continue
                    if not any(c[k]==2 for k in ("mode_lit","mode_tok","mode_len","mode_dis")): continue
                    w = walk_split_lane(c,b,ps_,ss)
                    for h in w["headers"]:
                        tot+=1
                        if h.get("verdict")=="OK": ok+=1
            print(f"packed={ps_} sym={ss}: ok={ok} walked={tot} fail={tot-ok}")

if __name__ == "__main__":
    print("== used alternatives ==")
    test_used()
    print("\n== lane matrix ==")
    test_matrix()
