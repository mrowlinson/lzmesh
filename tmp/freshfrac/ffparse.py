#!/usr/bin/env python3
"""ffparse.py — minimal LZMESH container/footer/token parser for freshfrac.
Spec basis: 02 S2/S3 (allowed window L1-1001). RAW/REPEAT only; HUFFMAN->None.
No sibling mechanics. Local tmp use only.
"""
import struct
import sys


def u16(b, o):
    return b[o] | (b[o + 1] << 8)


def u32(b, o):
    return b[o] | (b[o + 1] << 8) | (b[o + 2] << 16) | (b[o + 3] << 24)


def walk(data):
    """Return (blocks, end_off, err). blocks: list of dicts."""
    blocks = []
    pos = 0
    n = len(data)
    while pos < n:
        tag = data[pos]
        if tag == 0xFF:
            return blocks, pos, None
        elif tag == 0x00:
            if pos + 5 > n:
                return blocks, pos, "raw-trunc"
            ds = u32(data, pos + 1)
            blen = 5 + ds
            blocks.append({"tag": 0, "off": pos, "ds": ds, "blen": blen})
            pos += blen
        elif tag == 0x01:
            if pos + 9 > n:
                return blocks, pos, "comp-trunc"
            ds = u32(data, pos + 1)
            bo = u16(data, pos + 5)
            fo = u16(data, pos + 7)
            blen = fo + 10
            blocks.append(
                {"tag": 1, "off": pos, "ds": ds, "bo": bo, "fo": fo,
                 "blen": blen})
            pos += blen
        else:
            return blocks, pos, f"badtag-{tag:02x}"
    return blocks, pos, "no-end"


def parse_comp(data, blk):
    """Parse one compressed block. Returns dict with footer/modes/streams."""
    off = blk["off"]
    bo = blk["bo"]
    fo = blk["fo"]
    ds = blk["ds"]
    r = {"off": off, "ds": ds, "bo": bo, "fo": fo}
    r["byte_region"] = bytes(data[off + 9: off + bo])
    r["bitstream"] = bytes(data[off + bo: off + fo])
    fbase = off + fo
    flags = u16(data, fbase)
    tokc = u16(data, fbase + 2)
    lenc = u16(data, fbase + 4)
    litc = u16(data, fbase + 6)
    distc = u16(data, fbase + 8)
    r.update({"flags": flags, "tokc": tokc, "lenc": lenc, "litc": litc,
              "distc": distc})
    modes = [(flags >> (3 * i)) & 7 for i in range(4)]
    r["modes"] = modes  # lit,tok,len,dist
    # byte-region cursor in substream order 0..3
    br = r["byte_region"]
    cur = 0
    streams = {}
    counts = [litc, tokc, lenc, distc]
    names = ["lit", "tok", "len", "dist"]
    ok = True
    err = None
    for i in range(4):
        m = modes[i]
        c = counts[i]
        nm = names[i]
        if m == 0:  # RAW
            if cur + c > len(br):
                ok = False
                err = f"{nm}-raw-overrun"
                streams[nm] = None
                break
            streams[nm] = bytes(br[cur: cur + c])
            cur += c
        elif m == 1:  # REPEAT
            if c == 0:
                streams[nm] = b""
            else:
                if cur + 1 > len(br):
                    ok = False
                    err = f"{nm}-rep-overrun"
                    streams[nm] = None
                    break
                streams[nm] = bytes([br[cur]]) * c
                cur += 1
        elif m == 2:  # HUFFMAN
            streams[nm] = None
        else:
            ok = False
            err = f"{nm}-badmode-{m}"
            streams[nm] = None
    r["streams"] = streams
    r["br_used"] = cur
    r["br_len"] = len(br)
    r["ok"] = ok
    r["err"] = err
    return r


def dec_tok(t):
    lit_short = (t >> 6) & 3
    new = (t >> 5) & 1
    if new == 0:
        rep = (t >> 3) & 3
        len_short = t & 7
        limit = 7
    else:
        rep = None
        len_short = t & 0x1F
        limit = 31
    return {"byte": t, "lit_short": lit_short, "new": new, "rep": rep,
            "len_short": len_short, "limit": limit}


def decode_len_seq(short, esc, lb, cur):
    """lb: bytes or None. Returns (value, newcur, ok)."""
    if short != esc:
        return short, cur, True
    if lb is None:
        return None, cur, False
    if cur >= len(lb):
        return None, cur, False
    extra = lb[cur]
    cur += 1
    if extra == 255:
        if cur + 4 > len(lb):
            return None, cur, False
        extra = u32(lb, cur)
        cur += 4
    return esc + extra, cur, True


def replay_tokens(pb, base_off=0):
    """Replay tokens using RAW/REPEAT length bytes. Returns (rows, info).
    rows: per-token dict(lit_run, match_len, lit_start, match_start, new, rep,
          tok_byte, dist_index_or_None).
    info: dict with ok/err/lit_used/len_used/dist_used/out_end.
    """
    toks = pb["streams"].get("tok")
    lb = pb["streams"].get("len")
    litc = pb["litc"]
    distc = pb["distc"]
    ds = pb["ds"]
    info = {}
    if toks is None:
        info.update({"ok": False, "err": "tok-huffman"})
        return None, info
    if pb["lenc"] > 0 and lb is None:
        info.update({"ok": False, "err": "len-huffman"})
        return None, info
    if lb is None:
        lb = b""
    rows = []
    lcur = 0
    dist_used = 0
    # first-byte rule
    out = base_off
    lit_used = 0
    if base_off == 0:
        if litc == 0:
            info.update({"ok": False, "err": "firstbyte-lit0"})
            return None, info
        out = 1
        lit_used = 1
    for i, tb in enumerate(toks):
        d = dec_tok(tb)
        lr, lcur, ok1 = decode_len_seq(d["lit_short"], 3, lb, lcur)
        if not ok1:
            info.update({"ok": False, "err": f"tok{i}-lit-esc",
                         "lit_used": lit_used, "len_used": lcur})
            return rows, info
        mc, lcur, ok2 = decode_len_seq(d["len_short"], d["limit"], lb, lcur)
        if not ok2:
            info.update({"ok": False, "err": f"tok{i}-len-esc"})
            return rows, info
        ml = mc + 2
        lit_start = out
        out += lr
        lit_used += lr
        match_start = out
        out += ml
        di = None
        if d["new"] == 1:
            di = dist_used
            dist_used += 1
        rows.append({"i": i, "tok": tb, "lit_run": lr, "match_len": ml,
                     "lit_start": lit_start, "match_start": match_start,
                     "new": d["new"], "rep": d["rep"],
                     "len_short": d["len_short"], "dist_i": di,
                     "lit_short": d["lit_short"]})
    info.update({"ok": True, "err": None, "lit_used": lit_used,
                 "len_used": lcur, "len_total": len(lb),
                 "dist_used": dist_used, "distc": distc, "litc": litc,
                 "out_end": out, "expect_end": base_off + ds})
    return rows, info


def dist_from_sym(sym):
    """Fresh distance base from symbol byte when suffix_bits==0 only.
    Full formula S3.11 needs suffix bits from lanes otherwise."""
    sb = (sym >> 3) & 0x1F
    low3 = sym & 7
    if sb == 0:
        return 1 + low3, True
    return None, False


if __name__ == "__main__":
    # smoke: parse file given
    p = sys.argv[1]
    data = open(p, "rb").read()
    blocks, epos, err = walk(data)
    print(f"walk err={err} end={epos} nblocks={len(blocks)} size={len(data)}")
    for b in blocks:
        print(f"  blk {b}")
        if b["tag"] == 1:
            pb = parse_comp(data, b)
            print(f"    flags=0x{pb['flags']:04x} modes={pb['modes']} "
                  f"tok={pb['tokc']} len={pb['lenc']} lit={pb['litc']} "
                  f"dist={pb['distc']} br={pb['br_used']}/{pb['br_len']} "
                  f"bs={len(pb['bitstream'])} ok={pb['ok']} err={pb['err']}")
            if pb["streams"].get("tok") is not None:
                print("    toks=" + " ".join(
                    f"{t:02x}" for t in pb["streams"]["tok"][:16]))
            if pb["streams"].get("len") is not None:
                print("    lens=" + " ".join(
                    f"{t:02x}" for t in pb["streams"]["len"][:16]))
            if pb["streams"].get("dist") is not None:
                print("    dists=" + " ".join(
                    f"{t:02x}" for t in pb["streams"]["dist"][:16]))
