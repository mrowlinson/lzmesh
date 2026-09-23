#!/usr/bin/env python3
"""gapf4_parse.py — own block parser, RAW/REPEAT + suffix-only lanes. No Huffman (flag INVALID if HUFFMAN)."""
import struct

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def walk(buf):
    """S2.8 walk. Returns (blocks list, ok, err). blocks: (tag, pos, ds, bo, fo) for COMP; (tag,pos,ds) RAW."""
    pos, n = 0, len(buf)
    blocks = []
    while True:
        if pos >= n: return blocks, False, "no-end"
        tag = buf[pos]
        if tag == 0xFF:
            if pos != n - 1: return blocks, False, f"trailing {n-1-pos}"
            return blocks, True, ""
        elif tag == 0x00:
            if pos + 5 > n: return blocks, False, "raw-trunc"
            ds = u32(buf, pos + 1)
            if ds == 0: return blocks, False, "raw-ds0"
            nxt = pos + 5 + ds
            if nxt > n: return blocks, False, "raw-overrun"
            blocks.append(("raw", pos, ds))
            pos = nxt
        elif tag == 0x01:
            if pos + 9 > n: return blocks, False, "comp-trunc"
            ds = u32(buf, pos + 1); bo = u16(buf, pos + 5); fo = u16(buf, pos + 7)
            # C1-C7 checks (S2.4)
            rem = n - pos
            if not (fo + 10 < rem or (fo + 10 == rem and False)):
                # strict < : fo+10 < rem (at least 1 byte follows). If EQUAL (no follow) => reject per C7.
                # But our walk allows? Apple rejects. Mark invalid.
                pass
            nxt = pos + fo + 10
            if nxt > n: return blocks, False, "comp-overrun"
            blocks.append(("comp", pos, ds, bo, fo))
            pos = nxt
        else:
            return blocks, False, f"badtag {tag:#x} at {pos}"

def parse_comp(buf, pos, ds, bo, fo):
    """Parse one COMP block at pos. Returns dict with footer, modes, counts, byte_region, bitstream, lanes, substreams (RAW/REPEAT only)."""
    n = len(buf)
    fpos = pos + fo
    flags = u16(buf, fpos); tc = u16(buf, fpos+2); lc = u16(buf, fpos+4)
    litc = u16(buf, fpos+6); dc = u16(buf, fpos+8)
    modes = [(flags >> (3*i)) & 7 for i in range(4)]  # lit,tok,len,dist
    # byte region
    bstart, bend = pos + 9, pos + bo
    bregion = bytes(buf[bstart:bend])
    # bitstream region
    rstart, rend = pos + bo, pos + fo
    region = bytes(buf[rstart:rend])
    out = {"pos": pos, "ds": ds, "bo": bo, "fo": fo, "flags": flags, "modes": modes,
           "tc": tc, "lc": lc, "litc": litc, "dc": dc, "bregion": bregion, "region": region}
    # substreams RAW/REPEAT from byte region (order lit,tok,len,dist)
    counts = [litc, tc, lc, dc]
    cur = 0
    subs = []
    huffman = False
    for i in range(4):
        m, c = modes[i], counts[i]
        if m == 0:  # RAW
            need = c
            if cur + need > len(bregion): return {**out, "ok": False, "err": f"sub{i} raw overrun"}
            subs.append(bytes(bregion[cur:cur+need])); cur += need
        elif m == 1:  # REPEAT
            if c == 0:
                # decoder requires 1 byte even if count0? Per CR-080 bonus: REPEAT+count0->reject. But parse: need 1?
                # S3.2.d: REPEAT emits one byte count times. If count0, consumes 0 or 1? CR-216: REPEAT exactly1 cnt0/1/2 all1 (decoder requires 1). Hmm. For parsing Apple output, REPEAT count0 never emitted (Test1 count0->RAW). So if REPEAT count0, invalid. Mark.
                return {**out, "ok": False, "err": f"sub{i} repeat count0"}
            if cur + 1 > len(bregion): return {**out, "ok": False, "err": f"sub{i} rep overrun"}
            subs.append(bytes([bregion[cur]]) * c); cur += 1
        elif m == 2:
            huffman = True
            subs.append(None)
        else:
            return {**out, "ok": False, "err": f"sub{i} reserved mode {m}"}
    out["subs"] = subs  # lit,tok,len,dist(syms or None)
    out["bcursor_end"] = cur
    out["bend_len"] = len(bregion)
    out["huffman"] = huffman
    # lane index (S3.3) if region non-empty
    if len(region) == 0:
        out["lanes"] = None; out["ib"] = None
        out["ok"] = True
        return out
    ib = region[-1] >> 3
    out["ib"] = ib
    if not (1 <= ib <= 23):
        out["ok"] = False; out["err"] = f"ib {ib} range"
        return out
    isz = max(4, (7 * ib + 12) // 8)
    if len(region) <= isz:
        out["ok"] = False; out["err"] = "region<=isz"
        return out
    pay = len(region) - isz
    # 7 fields LSB-first
    lens = []
    for i in range(7):
        bit = i * ib
        byte = pay + bit // 8
        # load u32le at byte (needs 4 bytes available in region? S3.3.f available=remaining source, use region+footer? Simplify: need byte+4<=len(region)? For suffix-only small regions, index at end, load may read into footer? Per CR-070 CORRECT available=remaining source. Our region slice excludes footer, but load may exceed region (into footer). To avoid, read from buf (full stream) at rstart+byte.
        off = rstart + byte
        if off + 4 > len(buf):
            out["ok"] = False; out["err"] = "index load oob"
            return out
        v = u32(buf, off)
        v >>= (bit % 8)
        v &= (1 << ib) - 1 if ib < 32 else 0xFFFFFFFF
        lens.append(v)
    # lane7 implicit
    s = sum(lens)
    lane7 = pay - s
    lens.append(lane7)
    # starts
    starts = []
    acc = 0
    for L in lens:
        starts.append(acc); acc += L
    out["lane_lens"] = lens; out["lane_starts"] = starts; out["pay"] = pay; out["isz"] = isz
    # validate starts<=pay
    for st in starts:
        if st > pay:
            out["ok"] = False; out["err"] = "lane start>pay"
            return out
    out["ok"] = True
    return out

def lane_bits(buf, comp, lane, nbits, bitpos):
    """Read nbits LSB-first from lane payload at bitpos. Returns int. Payload = region[0:pay]."""
    region = comp["region"]; pay = comp["pay"]
    starts = comp["lane_starts"]; lens = comp["lane_lens"]
    base = starts[lane]
    # bitpos is bit offset within lane (0..len*8). Byte = base + (bitpos//8), shift = bitpos%8.
    val = 0
    for i in range(nbits):
        bpos = bitpos + i
        byte_idx = base + bpos // 8
        if byte_idx >= pay:
            raise IndexError("lane overrun")
        bit = (region[byte_idx] >> (bpos % 8)) & 1
        val |= (bit << i)
    return val

def dist_suffixes(buf, comp):
    """Extract suffix values for dist substream (separate pass after symbols, S3.6.b, i%8 lane, S3.5.b batches of 16? positions matter only via cumulative sb per lane? For suffix-only (no Huffman symbols), suffix pass starts at bit0.
    Returns list of suffix ints (len dc). Raises if Huffman (positions depend on prior symbol decode)."""
    dc = comp["dc"]
    if dc == 0: return []
    if comp["huffman"]:
        raise ValueError("huffman suffix positions need full decode")
    # dist syms (from byte region, RAW/REPEAT). Need sb per dist.
    dist_syms = comp["subs"][3]
    if dist_syms is None: raise ValueError("dist huffman")
    if len(dist_syms) != dc: raise ValueError("dist count mismatch")
    # suffix bits: for dist i, lane=i%8, bitpos = sum sb of prior dists in same lane (advance sb, per CR-159).
    # sb from sym: sb = sym>>3.
    sbs = [(s >> 3) for s in dist_syms]
    # cumulative per lane
    cum = [0]*8
    sufs = []
    for i in range(dc):
        lane = i % 8
        sb = sbs[i]
        if sb == 0:
            sufs.append(0)
            # advance 0? Per CR-947 all-slots rule: slot advances over ALL distances incl sb=0? For LANE BITPOS, sb=0 advances 0 bits (reads nothing). Slot advances (i%8) but bitpos unchanged. Good.
        else:
            if comp.get("lane_lens") is None:
                raise ValueError("suffix needs lanes but region empty")
            v = lane_bits(buf, comp, lane, sb, cum[lane])
            sufs.append(v)
            cum[lane] += sb
    return sufs

def dists_decode(dist_syms, sufs):
    """S3.11: d=(8<<sb)+low3+8*suf-7."""
    out = []
    for sym, suf in zip(dist_syms, sufs):
        sb = sym >> 3; low3 = sym & 7
        d = (8 << sb) + low3 + 8 * suf - 7
        out.append(d)
    return out

def tokens_replay(comp, sufs=None):
    """Replay tokens (S3.9/3.10/3.12 + S4.1 first-byte). Returns (toks list, err). Each tok: (lit_run, new, rep, match_len, dist_or_None).
    Requires dists (syms+sufs) for new_dist. Len cursor from len substream. Lit cursor (counts only, not values needed for decision? lit values needed for MOK? No, decision needs dist+len only. But verify C15/C18? Skip full verify, just decode structure.)
    """
    lit, tok, lenb, dsym = comp["subs"]
    if tok is None or lenb is None or dsym is None:
        return None, "huffman tok/len/dist"
    dc = comp["dc"]
    if sufs is None:
        # suffixes need buf+comp; caller passes. Here sufs passed explicitly? Change signature: caller computes sufs via dist_suffixes(buf,comp) then passes.
        return None, "sufs none"
    dists = dists_decode(dsym, sufs)
    # cursors
    li = 0  # lit consumed? First-byte: lit[0] emitted before tokens if global offset0 (single-block first block, offset0). Our cells single-block, first block, offset0. So first-byte consumes lit[0]. li=1 after.
    # Actually S4.1: emit lit[0] before tokens. So li starts 1.
    lencur = 0
    distcur = 0
    rec = [1, 1, 1, 1]
    toks = []
    first = True  # global offset0?
    # li after first-byte
    if comp.get("is_first_block", True):
        # need litc>=1 else reject (S4.1.b). Our cells litc>=1.
        li = 1
    else:
        li = 0
    for ti, t in enumerate(tok):
        lit_short = (t >> 6) & 3
        new = (t >> 5) & 1
        if new == 0:
            rep = (t >> 3) & 3
            len_short = t & 7
            len_lim = 7
        else:
            rep = None
            len_short = t & 0x1F
            len_lim = 31
        # decode lit_run
        if lit_short != 3:
            lit_run = lit_short
        else:
            if lencur >= len(lenb): return None, "len overrun lit"
            e = lenb[lencur]; lencur += 1
            if e == 255:
                if lencur + 4 > len(lenb): return None, "len u32 overrun"
                e = u32(lenb, lencur); lencur += 4
            lit_run = 3 + e
        # decode match
        if len_short != len_lim:
            mc = len_short
        else:
            if lencur >= len(lenb): return None, "len overrun match"
            e = lenb[lencur]; lencur += 1
            if e == 255:
                if lencur + 4 > len(lenb): return None, "len u32 overrun2"
                e = u32(lenb, lencur); lencur += 4
            mc = len_lim + e
        mlen = mc + 2
        # dist
        if new == 1:
            if distcur >= len(dists): return None, "dist overrun"
            d = dists[distcur]; distcur += 1
            sel = 4
        else:
            d = rec[rep]
            sel = rep
        # MTF update
        # for j=min(sel,3) down to 1: rec[j]=rec[j-1]; rec[0]=d
        m = sel if sel < 3 else 3
        for j in range(m, 0, -1):
            rec[j] = rec[j-1]
        rec[0] = d
        toks.append({"idx": ti, "byte": t, "lit_run": lit_run, "new": new, "rep": rep,
                     "len_short": len_short, "mc": mc, "mlen": mlen, "dist": d, "sel": sel})
        li += lit_run
        # C15: lit exceed? li<=litc? Check later.
    # leftover checks (C18-C20)? Caller verifies.
    info = {"toks": toks, "lencur": lencur, "len_total": len(lenb), "distcur": distcur,
            "dc": dc, "lit_used": li, "litc": comp["litc"], "rec_end": rec}
    return info, ""

if __name__ == "__main__":
    import sys
    b = open(sys.argv[1], "rb").read()
    blocks, ok, err = walk(b)
    print("walk", ok, err, blocks)
    for bl in blocks:
        if bl[0] == "comp":
            _, pos, ds, bo, fo = bl
            c = parse_comp(b, pos, ds, bo, fo)
            print("comp", pos, ds, bo, fo, "flags", hex(c["flags"]), "modes", c["modes"],
                  "tc/lc/litc/dc", c["tc"], c["lc"], c["litc"], c["dc"],
                  "huff", c["huffman"], "ib", c.get("ib"), "lanes", c.get("lane_lens"), "ok", c.get("ok"), c.get("err", ""))
