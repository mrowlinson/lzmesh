#!/usr/bin/env python3
"""Full replay: byte region + lanes + suffix + token grammar -> output bytes.
Value-level verification of own header walk (packed start, used, symbols)."""
import os, glob, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parse import parse_stream, parse_comp, build_canonical, LaneReader, u16le, u32le

BASE = os.path.dirname(os.path.abspath(__file__))

def decode_block(comp, src, packed_start=0, sym_start=0, suffix_start=0, used_extra=0):
    """Decode one compressed block's 4 substreams. Returns dict with symbols or fail."""
    off = comp["off"]
    # byte region cursor
    bstart = off + 9
    bend = off + comp["bitoff"]
    bytereg = src[bstart:bend]
    bcursor = 0
    out = {"byte_region_len": len(bytereg)}
    # lane reader (if any HUFFMAN or suffix needed)
    lanes = comp["lanes"]
    lr = LaneReader(lanes) if lanes is not None else None
    # order: literals(0), tokens(1), lengths(2), distances(3)
    keys = [("lit", comp["lit_c"], comp["mode_lit"]),
            ("tok", comp["tok_c"], comp["mode_tok"]),
            ("len", comp["len_c"], comp["mode_len"]),
            ("dis", comp["dis_c"], comp["mode_dis"])]
    syms = {}
    for name, cnt, mode in keys:
        if mode == 0:  # RAW
            if bcursor + cnt > len(bytereg):
                return {"fail": f"{name} RAW overrun bcursor={bcursor} cnt={cnt} brlen={len(bytereg)}"}
            syms[name] = list(bytereg[bcursor:bcursor+cnt])
            bcursor += cnt
        elif mode == 1:  # REPEAT
            if cnt == 0:
                syms[name] = []
            else:
                if bcursor + 1 > len(bytereg):
                    return {"fail": f"{name} REPEAT overrun"}
                syms[name] = [bytereg[bcursor]] * cnt
                bcursor += 1
        elif mode == 2:  # HUFFMAN
            if lr is None:
                return {"fail": f"{name} HUFFMAN but empty bitstream"}
            meta = []
            for k in range(11):
                v = lr.read(0, 3)
                if v is None:
                    return {"fail": f"{name} meta overrun"}
                meta.append(v)
            gb = lr.read(0, 32)
            if gb is None:
                return {"fail": f"{name} bitmap overrun"}
            if gb == 0:
                return {"fail": f"{name} bitmap zero"}
            mb = build_canonical(meta)
            if mb is None or "error" in mb or not mb["kraft_ok"]:
                return {"fail": f"{name} meta kraft fail"}
            used = 8 * bin(gb).count("1") + used_extra
            pk = []
            for j in range(used):
                s = lr.decode_one((packed_start + j) % 8, mb)
                if s is None or isinstance(s, tuple):
                    return {"fail": f"{name} packed j={j} {s}"}
                pk.append(s)
            if any(v < 0 or v > 10 for v in pk):
                return {"fail": f"{name} packed range"}
            need = 8 * bin(gb).count("1")
            if len(pk) < need:
                return {"fail": f"{name} SCATTER-SHORT used={used} need={need}"}
            lengths = [0]*256
            p = 0
            for g in range(32):
                if (gb >> g) & 1:
                    for k in range(8):
                        lengths[8*g+k] = pk[p]; p += 1
            tb = build_canonical(lengths)
            if tb is None or "error" in tb or not tb["kraft_ok"]:
                return {"fail": f"{name} main kraft fail"}
            ss = []
            for j in range(cnt):
                s = lr.decode_one((sym_start + j) % 8, tb)
                if s is None or isinstance(s, tuple):
                    return {"fail": f"{name} sym j={j}/{cnt} {s}"}
                ss.append(s)
            syms[name] = ss
        else:
            return {"fail": f"{name} reserved mode {mode}"}
    out["syms"] = syms
    out["bcursor_end"] = bcursor
    # distance suffix pass (S3.6.b, S3.11): for each distance symbol in order
    dists = []
    for i, dsym in enumerate(syms["dis"]):
        sb = dsym >> 3
        low3 = dsym & 7
        if sb == 0:
            suffix = 0
        else:
            if lr is None:
                return {"fail": f"suffix need lanes but empty (i={i} sb={sb})"}
            lane = (suffix_start + i) % 8
            # strict read: suffix bits are data, no zero-pad
            v = lr.read(lane, sb)
            if v is None:
                return {"fail": f"suffix overrun i={i} lane={lane} sb={sb}"}
            suffix = v
        d = (8 << sb) + low3 + 8 * suffix - 7
        dists.append(d)
    out["distances"] = dists
    out["lane_bitpos"] = list(lr.bitpos) if lr else None
    return out

def replay_block(comp, dec, recent, outbuf):
    """Replay tokens into outbuf (bytearray). recent: list of 4 (mutated). Returns err or None."""
    syms = dec["syms"]
    lits = syms["lit"]; toks = syms["tok"]; lens = syms["len"]; dists = dec["distances"]
    litpos = 0; lenpos = 0; dispos = 0
    block_start = len(outbuf)
    # first-byte rule
    if len(outbuf) == 0:
        if comp["lit_c"] == 0:
            return "first-byte rule: no literals"
        outbuf.append(lits[0]); litpos = 1
    def decode_len(short, escape):
        nonlocal lenpos
        if short != escape:
            return short
        if lenpos >= len(lens):
            return None
        extra = lens[lenpos]; lenpos += 1
        if extra == 255:
            if lenpos + 4 > len(lens):
                return None
            extra = lens[lenpos] | (lens[lenpos+1] << 8) | (lens[lenpos+2] << 16) | (lens[lenpos+3] << 24)
            lenpos += 4
        return escape + extra
    for ti, tok in enumerate(toks):
        lit_short = (tok >> 6) & 3
        new_dist = (tok >> 5) & 1
        if new_dist:
            len_short = tok & 0x1F
            len_limit = 31
        else:
            rep_index = (tok >> 3) & 3
            len_short = tok & 7
            len_limit = 7
        lr = decode_len(lit_short, 3)
        if lr is None:
            return f"tok{ti}: lit escape overrun"
        mc = decode_len(len_short, len_limit)
        if mc is None:
            return f"tok{ti}: len escape overrun"
        ml = mc + 2
        # literal copy (clamped to block end; cursor still advances fully)
        if litpos + lr > len(lits):
            return f"tok{ti}: C15 lit overrun need={lr} have={len(lits)-litpos}"
        room = (block_start + comp["decoded"]) - len(outbuf)
        outbuf.extend(lits[litpos:litpos+lr][:max(0, room)])
        litpos += lr
        # distance
        if new_dist:
            if dispos >= len(dists):
                return f"tok{ti}: C14 dist exhausted"
            d = dists[dispos]; dispos += 1
            sel = 4
        else:
            d = recent[rep_index]
            sel = rep_index
        # C13
        if d == 0 or d > len(outbuf):
            return f"tok{ti}: C13 d={d} written={len(outbuf)}"
        # MTF update
        for j in range(min(sel, 3), 0, -1):
            recent[j] = recent[j-1]
        recent[0] = d
        # match copy byte-by-byte (clamped to block end)
        room = (block_start + comp["decoded"]) - len(outbuf)
        for k in range(min(ml, max(0, room))):
            outbuf.append(outbuf[len(outbuf) - d])
    # end checks C17-C20
    if len(outbuf) != block_start + comp["decoded"]:
        return f"C17 written={len(outbuf)-block_start} decoded={comp['decoded']}"
    if litpos != len(lits):
        return f"C18 litpos={litpos} litn={len(lits)}"
    if dispos != len(dists):
        return f"C19 dispos={dispos} disn={len(dists)}"
    if lenpos != len(lens):
        return f"C20 lenpos={lenpos} lenn={len(lens)}"
    return None

def replay_stream(enc_path, packed_start=0, sym_start=0, suffix_start=0, used_extra=0):
    ps = parse_stream(enc_path)
    b = ps["bytes"]
    if ps["err"]:
        return {"fail": ps["err"]}
    out = bytearray()
    recent = [1, 1, 1, 1]
    for bl in ps["blocks"]:
        if bl["type"] == "END":
            break
        if bl["type"] == "RAW":
            start = bl["off"] + 5
            out.extend(b[start:start+bl["decoded"]])
            continue
        c = parse_comp(bl, b)
        dec = decode_block(c, b, packed_start, sym_start, suffix_start, used_extra)
        if "fail" in dec:
            return {"fail": f"blk@{bl['off']}: {dec['fail']}", "out": bytes(out)}
        err = replay_block(c, dec, recent, out)
        if err:
            return {"fail": f"blk@{bl['off']}: {err}", "out": bytes(out)}
    return {"out": bytes(out), "blocks": len(ps["blocks"])}

def main():
    import glob
    enc_files = sorted(glob.glob(os.path.join(BASE, "enc", "*.lzmesh")))
    inp_dir = os.path.join(BASE, "inputs")
    import sys as _sys
    _only = _sys.argv[1:] if len(_sys.argv) > 1 else None
    combos = [(0,0,0,0),(1,0,0,0),(2,0,0,0),(3,0,0,0),(4,0,0,0),(5,0,0,0),(6,0,0,0),(7,0,0,0),
              (0,1,0,0),(0,0,1,0),(0,0,0,8),(0,0,0,-8)]
    if _only:
        combos = [c for c in combos if str(c[0])+str(c[1])+str(c[2])+str(c[3]) in _only or str(c[3]) in _only]
    for ps_, ss, xs, ue in combos:
        n_ok = n_fail = 0
        fails = []
        for ef in enc_files:
            name = os.path.basename(ef).replace(".lzmesh", ".bin")
            ip = os.path.join(inp_dir, name)
            if not os.path.exists(ip):
                continue
            expect = open(ip, "rb").read()
            r = replay_stream(ef, ps_, ss, xs, ue)
            if "fail" in r:
                n_fail += 1
                if len(fails) < 4:
                    fails.append(f"{name}:{r['fail'][:90]}")
            elif r["out"] == expect:
                n_ok += 1
            else:
                n_fail += 1
                if len(fails) < 4:
                    fails.append(f"{name}:MISMATCH outlen={len(r['out'])} expect={len(expect)}")
        print(f"packed={ps_} sym={ss} suffix={xs} usedx={ue}: REPLAY-OK={n_ok} FAIL={n_fail} e.g.{fails}")

if __name__ == "__main__":
    main()
