#!/usr/bin/env python3
"""parse_lz.py — minimal LZMESH parser for repmtf cells.
Container walk, footer, RAW/REPEAT substreams, lane suffix bits, token replay.
Fails loudly on HUFFMAN (cells designed all-RAW) or any constraint breach."""
import struct, sys

class NeedsHuffman(Exception):
    pass

class BadBlock(Exception):
    pass

def u16(b, o):
    return b[o] | (b[o + 1] << 8)

def u32(b, o):
    return b[o] | (b[o + 1] << 8) | (b[o + 2] << 16) | (b[o + 3] << 24)

def walk(b):
    """Returns (blocks, endpos). blocks: list of (tag, pos, extra)."""
    pos, out = 0, []
    n = len(b)
    while True:
        if pos >= n:
            raise BadBlock("walk off end")
        tag = b[pos]
        if tag == 0xFF:
            return out, pos
        elif tag == 0x00:
            if pos + 5 > n:
                raise BadBlock("raw hdr trunc")
            sz = u32(b, pos + 1)
            out.append(("raw", pos, sz))
            pos += 5 + sz
        elif tag == 0x01:
            if pos + 9 > n:
                raise BadBlock("comp hdr trunc")
            ds = u32(b, pos + 1)
            bo = u16(b, pos + 5)
            fo = u16(b, pos + 7)
            out.append(("comp", pos, (ds, bo, fo)))
            pos += fo + 10
        else:
            raise BadBlock(f"bad tag {tag:#x} at {pos}")

def lane_lengths(region):
    """Returns (lane_bytes_list, index_bits, index_size, payload_size)."""
    rs = len(region)
    if rs == 0:
        return [b""] * 8, None, 0, 0
    ib = region[-1] >> 3
    if not (1 <= ib <= 23):
        raise BadBlock(f"index_bits {ib}")
    isize = max(4, (7 * ib + 12) // 8)
    if not (rs > isize):
        raise BadBlock("region<=index")
    ps = rs - isize
    lens = []
    for i in range(7):
        bit = i * ib
        byte = ps + bit // 8
        if byte + 4 > rs:
            raise BadBlock("index load oob")
        v = u32(region, byte) >> (bit % 8)
        lens.append(v & ((1 << ib) - 1))
    lens.append(ps - sum(lens))
    if lens[7] < 0:
        raise BadBlock("lane7 neg")
    lanes, st = [], 0
    for L in lens:
        lanes.append(bytes(region[st:st + L]))
        st += L
    if st != ps:
        raise BadBlock("lane sum != payload")
    return lanes, ib, isize, ps

class BitLane:
    def __init__(self, data):
        self.d = data
        self.bit = 0
    def read(self, n):
        v = 0
        for i in range(n):
            by = self.bit // 8
            if by >= len(self.d):
                raise BadBlock("lane read oob")
            b = (self.d[by] >> (self.bit % 8)) & 1
            v |= b << i
            self.bit += 1
        return v

def parse_comp(b, pos):
    ds = u32(b, pos + 1)
    bo = u16(b, pos + 5)
    fo = u16(b, pos + 7)
    fpos = pos + fo
    flags = u16(b, fpos)
    tcnt, lecnt, licnt, dcnt = u16(b, fpos + 2), u16(b, fpos + 4), u16(b, fpos + 6), u16(b, fpos + 8)
    modes = [(flags >> (3 * i)) & 7 for i in range(4)]
    counts = [licnt, tcnt, lecnt, dcnt]
    names = ["lit", "tok", "len", "dist"]
    # byte region
    cur, end = pos + 9, pos + bo
    subs = {}
    for i in range(4):
        m, c = modes[i], counts[i]
        if m == 0:  # RAW
            subs[names[i]] = bytes(b[cur:cur + c])
            cur += c
        elif m == 1:  # REPEAT
            if c == 0:
                subs[names[i]] = b""
            else:
                v = b[cur]
                cur += 1
                subs[names[i]] = bytes([v]) * c
        elif m == 2:
            raise NeedsHuffman(f"{names[i]} HUFFMAN cnt={c}")
        else:
            raise BadBlock(f"mode {m} on {names[i]}")
    if cur != end:
        raise BadBlock(f"bytecursor {cur - pos} != bitstream {bo}")
    region = bytes(b[pos + bo:pos + fo])
    lanes, ib, isize, ps = lane_lengths(region)
    # distance suffixes
    syms = subs["dist"]
    if len(syms) != dcnt:
        raise BadBlock("dist len")
    readers = [BitLane(L) for L in lanes]
    dists = []
    for i in range(dcnt):
        sb = syms[i] >> 3
        low3 = syms[i] & 7
        suf = readers[i % 8].read(sb) if sb else 0
        dists.append((8 << sb) + low3 + 8 * suf - 7)
    lane_bits = [r.bit for r in readers]
    return dict(tagpos=pos, ds=ds, bo=bo, fo=fo, flags=flags,
                 counts=dict(zip(names, counts)), modes=dict(zip(names, modes)),
                 subs=subs, dists=dists, syms=syms,
                 region_len=len(region), ib=ib, isize=isize, ps=ps,
                 lane_lens=[len(L) for L in lanes], lane_bits=lane_bits)

def replay(comp, first_block=True, gstart=0):
    """Token replay. Returns token records + checks."""
    toks = comp["subs"]["tok"]
    lens = comp["subs"]["len"]
    licnt = comp["counts"]["lit"]
    tcnt = comp["counts"]["tok"]
    dists = comp["dists"]
    if len(toks) != tcnt:
        raise BadBlock("tok len")
    lc, dc, litc = 0, 0, 0
    out = gstart
    if first_block and gstart == 0:
        if licnt == 0:
            raise BadBlock("firstbyte with 0 lit")
        litc, out = 1, 1
    recent = [1, 1, 1, 1]
    recs = []
    for ti, t in enumerate(toks):
        lit_s = (t >> 6) & 3
        new = (t >> 5) & 1
        if new:
            len_s = t & 0x1F
            limit = 31
            rep = None
        else:
            rep = (t >> 3) & 3
            len_s = t & 7
            limit = 7
        # literal run
        if lit_s != 3:
            lit_run = lit_s
        else:
            if lc >= len(lens):
                raise BadBlock("len oob lit")
            e = lens[lc]
            lc += 1
            if e == 255:
                if lc + 4 > len(lens):
                    raise BadBlock("len u32 oob")
                e = u32(lens, lc)
                lc += 4
            lit_run = 3 + e
        # match len
        if len_s != limit:
            code = len_s
        else:
            if lc >= len(lens):
                raise BadBlock("len oob match")
            e = lens[lc]
            lc += 1
            if e == 255:
                if lc + 4 > len(lens):
                    raise BadBlock("len u32 oob")
                e = u32(lens, lc)
                lc += 4
            code = limit + e
        mlen = code + 2
        if new:
            if dc >= len(dists):
                raise BadBlock("dist oob")
            d = dists[dc]
            dc += 1
            sel = 4
        else:
            d = recent[rep]
            sel = rep
        moff = out + lit_run
        recs.append(dict(i=ti, tok=t, lit=lit_run, new=bool(new), rep=rep,
                         code=code, mlen=mlen, dist=d, sel=sel, moff=moff,
                         out_before=out))
        # MTF-4 update
        for j in range(min(sel, 3), 0, -1):
            recent[j] = recent[j - 1]
        recent[0] = d
        out += lit_run + mlen
        litc += lit_run
    checks = dict(out_end=out, ds_ok=(out - gstart == comp["ds"]),
                  lit_used=litc, lit_ok=(litc == licnt),
                  dist_used=dc, dist_ok=(dc == len(dists)),
                  len_used=lc, len_ok=(lc == len(lens)),
                  recent_end=list(recent))
    return recs, checks

def parse_stream(path):
    b = open(path, "rb").read()
    blocks, endpos = walk(b)
    if endpos != len(b) - 1:
        raise BadBlock("trailing bytes")
    comps = []
    g = 0
    for k, (tag, pos, ex) in enumerate(blocks):
        if tag == "raw":
            g += ex
            comps.append(None)
        else:
            c = parse_comp(b, pos)
            recs, checks = replay(c, first_block=(k == 0), gstart=g)
            c["recs"], c["checks"] = recs, checks
            g += c["ds"]
            comps.append(c)
    return dict(blocks=blocks, comps=comps, total=g, nbytes=len(b))

if __name__ == "__main__":
    r = parse_stream(sys.argv[1])
    print(f"bytes={r['nbytes']} total={r['total']} nblocks={len(r['blocks'])}")
    for k, (tag, pos, ex) in enumerate(r["blocks"]):
        if tag == "raw":
            print(f"  blk{k}: RAW pos={pos} size={ex}")
        else:
            c = r["comps"][k]
            print(f"  blk{k}: COMP pos={pos} ds={c['ds']} bo={c['bo']} fo={c['fo']} "
                  f"flags={c['flags']:#06x} modes={c['modes']} counts={c['counts']}")
            print(f"    region={c['region_len']} ib={c['ib']} lanes={c['lane_lens']} lanebits={c['lane_bits']}")
            print(f"    syms={c['syms'].hex()} dists={c['dists']}")
            print(f"    toks={c['subs']['tok'].hex()} lens={c['subs']['len'].hex()}")
            for t in c["recs"]:
                tag2 = f"new d={t['dist']}" if t["new"] else f"rep{t['rep']} d={t['dist']}"
                print(f"    t{t['i']}: tok={t['tok']:#04x} lit={t['lit']} {tag2} len={t['mlen']} moff={t['moff']}")
            print(f"    checks={c['checks']}")
