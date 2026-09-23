#!/usr/bin/env python3
"""ff2parse.py — own container parser from allowed spec S2/S3 window.
 Parses Apple LZMESH output: walk, footer, byte-region split (RAW/REPEAT),
 token fields (S3.9), length escapes (S3.10), distance symbols (S3.11, sb=0
 exact; sb>0 needs lane suffix via --suffix), lane geometry (S3.3).
 No Huffman symbol decode (opaque marker). Usage:
  ff2parse.py <encfile> [--suffix] [--replay <origfile>]
"""
import struct, sys

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

MODES = {0: "RAW", 1: "REPEAT", 2: "HUFFMAN"}

def walk(enc):
    n = len(enc); pos = 0; out = []
    while True:
        if pos >= n: return out, f"trunc@{pos}"
        t = enc[pos]
        if t == 0xFF:
            out.append({"tag": 0xFF, "off": pos})
            return out, ("trailing" if pos != n - 1 else "ok")
        if t == 0x00:
            ds = u32(enc, pos + 1)
            out.append({"tag": 0, "off": pos, "ds": ds, "blen": 5 + ds})
            pos += 5 + ds
        elif t == 0x01:
            ds = u32(enc, pos + 1); bo = u16(enc, pos + 5); fo = u16(enc, pos + 7)
            fpos = pos + fo
            fl = u16(enc, fpos); tc = u16(enc, fpos + 2); lc = u16(enc, fpos + 4)
            lic = u16(enc, fpos + 6); dc = u16(enc, fpos + 8)
            modes = [(fl >> (3 * i)) & 7 for i in range(4)]
            out.append({"tag": 1, "off": pos, "ds": ds, "bo": bo, "fo": fo,
                        "blen": fo + 10, "flags": fl, "tokc": tc, "lenc": lc,
                        "litc": lic, "distc": dc, "modes": modes})
            pos += fo + 10
        else:
            return out, f"badtag {t:#x}@{pos}"

def split_byteregion(enc, b):
    """returns dict substream->bytes or None if HUFFMAN(opaque)."""
    base = b["off"]; br = enc[base + 9: base + b["bo"]]
    cur = 0; res = {}
    counts = [b["litc"], b["tokc"], b["lenc"], b["distc"]]
    names = ["lit", "tok", "len", "dist"]
    for i, nm in enumerate(names):
        m = b["modes"][i]; c = counts[i]
        if m == 0:  # RAW
            res[nm] = bytes(br[cur:cur + c]); cur += c
        elif m == 1:  # REPEAT
            if c == 0: res[nm] = b""
            else:
                res[nm] = bytes([br[cur]]) * c; cur += 1
        elif m == 2:
            res[nm] = None  # Huffman-coded, in lanes
        else:
            res[nm] = f"RESERVED{m}"
    res["_brlen"] = len(br); res["_brused"] = cur
    return res

def tok_fields(t):
    lit = (t >> 6) & 3; nd = (t >> 5) & 1
    if nd: return {"lit": lit, "new": 1, "rep": None, "ls": t & 0x1F, "lim": 31}
    return {"lit": lit, "new": 0, "rep": (t >> 3) & 3, "ls": t & 7, "lim": 7}

def decode_len(short, esc, Lb, cur):
    if short != esc: return short, cur
    e = Lb[cur]; cur += 1
    if e == 255:
        e = struct.unpack_from("<I", Lb, cur)[0]; cur += 4
    return esc + e, cur

def dist_symbol_info(sym):
    return {"sb": (sym >> 3) & 0x1F, "low3": sym & 7}

def dist_from_parts(sym, suffix):
    sb = (sym >> 3) & 0x1F; lo = sym & 7
    return (8 << sb) + lo + 8 * suffix - 7

def lane_geometry(enc, b):
    base = b["off"]; r0 = base + b["bo"]; r1 = base + b["fo"]
    reg = enc[r0:r1]
    if not reg: return {"empty": True}
    ib = reg[-1] >> 3
    isize = max(4, (7 * ib + 12) // 8)
    pay = len(reg) - isize
    lens = []
    for i in range(7):
        bit = i * ib; by = pay + bit // 8; sh = bit % 8
        word = 0
        for k in range(4):
            if pay + (bit // 8) + k < len(reg):
                word |= reg[pay + (bit // 8) + k] << (8 * k)
        lens.append((word >> sh) & ((1 << ib) - 1) if ib else 0)
    lens.append(pay - sum(lens))
    starts = [0]
    for x in lens[:-1]: starts.append(starts[-1] + x)
    return {"empty": False, "ib": ib, "isize": isize, "pay": pay,
            "lens": lens, "starts": starts, "reg": reg}

def lane_read_bits(geo, lane, bitpos, n):
    """LSB-first read n bits at bitpos within lane payload. returns int."""
    if n == 0: return 0
    reg = geo["reg"]; base = geo["starts"][lane]; llen = geo["lens"][lane]
    val = 0
    for i in range(n):
        p = bitpos + i
        by = base + p // 8; bi = p % 8
        if by >= base + llen: raise IndexError(f"lane{lane} overrun bit {p}")
        val |= ((reg[by] >> bi) & 1) << i
    return val

def replay_block(lit, tok, Lb, dists_syms, dists_full, outbuf, is_first_block, ds):
    """returns (bytes_written_this_block, events[]) using S4 rules.
    dists_full: list of int distances (suffix resolved)."""
    ev = []; w0 = len(outbuf)
    litcur = 0; lencur = [0]; distcur = [0]
    if w0 == 0:
        if not lit: return 0, [("ERR", "first-byte needs lit")]
        outbuf.append(lit[0]); litcur = 1; ev.append(("first", lit[0]))
    for ti, t in enumerate(tok):
        f = tok_fields(t)
        lr, lencur[0] = decode_len(f["lit"], 3, Lb, lencur[0])
        mc, lencur[0] = decode_len(f["ls"], f["lim"], Lb, lencur[0])
        ml = mc + 2
        if f["new"]:
            d = dists_full[distcur[0]]; distcur[0] += 1; sel = f"new{d}"
        else:
            sel = f"rep{f['rep']}"
            d = None  # resolved by caller stream state
        ev.append(("tok", ti, f"{t:02x}", f"lit{lr}", sel, f"ml{ml}"))
        # copy literals
        for _ in range(lr):
            outbuf.append(lit[litcur]); litcur += 1
        ev[-1] += (f"litcur{litcur}",)
        # match (rep distances resolved outside; here placeholder)
    return litcur, ev

def main():
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    enc = open(sys.argv[1], "rb").read()
    blocks, st = walk(enc)
    print(f"file={sys.argv[1]} len={len(enc)} walk={st} nblocks={len(blocks)}")
    for bi, b in enumerate(blocks):
        if b["tag"] == 0xFF:
            print(f"  end @{b['off']}"); continue
        if b["tag"] == 0:
            print(f"  b{bi} RAW ds={b['ds']} blen={b['blen']}"); continue
        ms = [MODES.get(m, f"R{m}") for m in b["modes"]]
        print(f"  b{bi} COMP ds={b['ds']} bo={b['bo']} fo={b['fo']} blen={b['blen']} "
              f"flags={b['flags']:04x} modes={'/'.join(ms)} "
              f"tok={b['tokc']} len={b['lenc']} lit={b['litc']} dist={b['distc']}")
        sp = split_byteregion(enc, b)
        print(f"    brlen={sp['_brlen']} brused={sp['_brused']}")
        for nm in ["lit", "tok", "len", "dist"]:
            v = sp[nm]
            if v is None: print(f"    {nm}: HUFFMAN(opaque)"); continue
            if isinstance(v, str): print(f"    {nm}: {v}"); continue
            hx = v[:32].hex(" ") + ("..." if len(v) > 32 else "")
            print(f"    {nm}[{len(v)}]: {hx}")
        # token field decode
        if isinstance(sp["tok"], bytes) and isinstance(sp["len"], bytes):
            Lb = sp["len"]; cur = 0
            dsyms = sp["dist"]
            for ti, t in enumerate(sp["tok"][:16]):
                f = tok_fields(t)
                lr, cur = decode_len(f["lit"], 3, Lb, cur)
                mc, cur = decode_len(f["ls"], f["lim"], Lb, cur)
                ml = mc + 2
                if f["new"]: sel = "new"
                else: sel = f"rep{f['rep']}"
                print(f"    t{ti}={t:02x} lit_short={f['lit']}->{lr} {sel} "
                      f"ls={f['ls']}(lim{f['lim']})->mc{mc} ml{ml}")
            print(f"    lencur_end={cur}/{len(Lb)}")
            if isinstance(dsyms, bytes):
                for di, s in enumerate(dsyms[:16]):
                    si = dist_symbol_info(s)
                    if si["sb"] == 0:
                        print(f"    d{di} sym={s:02x} sb=0 low3={si['low3']} -> dist={1 + si['low3']}")
                    else:
                        print(f"    d{di} sym={s:02x} sb={si['sb']} low3={si['low3']} needs suffix")
        if "--suffix" in sys.argv and isinstance(sp["dist"], bytes):
            geo = lane_geometry(enc, b)
            if geo.get("empty"): print("    lanes: empty")
            else:
                print(f"    lanes ib={geo['ib']} pay={geo['pay']} lens={geo['lens']}")
                # suffix pass starts at bit0 if no HUFFMAN symbols consumed
                any_huff = any(m == 2 for m in b["modes"])
                if any_huff:
                    print("    suffix: HUFFMAN present, start pos unknown (skip)")
                else:
                    for di, s in enumerate(sp["dist"][:16]):
                        si = dist_symbol_info(s)
                        lane = di % 8
                        suf = lane_read_bits(geo, lane, 0, si["sb"])
                        print(f"    d{di} lane{lane} sufbits={si['sb']} suf={suf} "
                              f"-> dist={dist_from_parts(s, suf)}")

if __name__ == "__main__":
    main()
