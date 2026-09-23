#!/usr/bin/env python3
"""ff4b_parse: S2/S3 parser (RAW/REPEAT symbols + lane suffix). From 02 windows S2/S3.
Terse. No Huffman yet; aborts on HUFFMAN mode.
"""
import struct
import sys

def u16le(b, o): return b[o] | (b[o+1] << 8)
def u32le(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def walk(stream):
    """Return list of blocks: dicts with idx, tag, off, ds, bo, fo, tot."""
    out = []
    pos = 0
    bi = 0
    n = len(stream)
    while pos < n:
        tag = stream[pos]
        if tag == 0xFF:
            out.append({"idx": bi, "tag": 0xFF, "off": pos, "tot": 1})
            break
        elif tag == 0x00:
            if pos + 5 > n: raise ValueError("trunc raw hdr")
            ds = u32le(stream, pos+1)
            tot = 5 + ds
            out.append({"idx": bi, "tag": 0x00, "off": pos, "ds": ds, "tot": tot})
            pos += tot
        elif tag == 0x01:
            if pos + 9 > n: raise ValueError("trunc comp hdr")
            ds = u32le(stream, pos+1)
            bo = u16le(stream, pos+5)
            fo = u16le(stream, pos+7)
            tot = fo + 10
            out.append({"idx": bi, "tag": 0x01, "off": pos, "ds": ds, "bo": bo, "fo": fo, "tot": tot})
            pos += tot
        else:
            raise ValueError(f"badtag 0x{tag:02x} @{pos}")
        bi += 1
        if bi > 100000: raise ValueError("too many blocks")
    return out

class LaneReader:
    def __init__(self, data):
        self.d = bytes(data)
        self.bitpos = 0
    def read(self, n):
        if n == 0: return 0
        v = 0
        for i in range(n):
            byte_i = (self.bitpos + i) // 8
            bit_i = (self.bitpos + i) % 8
            if byte_i >= len(self.d):
                raise ValueError(f"lane overread bitpos={self.bitpos} n={n} len={len(self.d)}")
            bit = (self.d[byte_i] >> bit_i) & 1
            v |= (bit << i)
        self.bitpos += n
        return v

def parse_bitstream_lanes(block_bytes, bo_abs, fo_abs):
    """block_bytes: full block slice (from tag). bo_abs/fo_abs: offsets from block start.
    Returns dict with region, ib, index_size, payload_size, lane_lens[8], lanes[8] bytes, readers[8].
    """
    region = bytes(block_bytes[bo_abs:fo_abs])
    rs = len(region)
    if rs == 0:
        return {"region": b"", "rs": 0, "ib": None, "index_size": 0, "payload_size": 0,
                "lane_lens": [0]*8, "lanes": [b""]*8, "readers": [LaneReader(b"") for _ in range(8)]}
    ib = region[-1] >> 3
    if not (1 <= ib <= 23):
        raise ValueError(f"index_bits {ib} out of range")
    index_size = max(4, (7*ib + 12)//8)
    if rs <= index_size:
        raise ValueError(f"region {rs} <= index {index_size}")
    payload_size = rs - index_size
    payload = region[:payload_size]
    index_b = region[payload_size:]
    # pad index for u32 loads
    padded = bytes(index_b) + b"\x00"*8
    lens = []
    for i in range(7):
        bit_off = i*ib
        byte_off = bit_off//8
        shift = bit_off % 8
        # u32le load
        v32 = padded[byte_off] | (padded[byte_off+1] << 8) | (padded[byte_off+2] << 16) | (padded[byte_off+3] << 24)
        f = (v32 >> shift) & ((1 << ib)-1)
        lens.append(f)
    s67 = sum(lens)
    if s67 > payload_size:
        raise ValueError(f"lane sum {s67} > payload {payload_size}")
    l7 = payload_size - s67
    lens.append(l7)
    # slice payload
    lanes = []
    off = 0
    for i in range(8):
        ln = lens[i]
        lanes.append(bytes(payload[off:off+ln]))
        off += ln
    readers = [LaneReader(x) for x in lanes]
    return {"region": region, "rs": rs, "ib": ib, "index_size": index_size,
            "payload_size": payload_size, "lane_lens": lens, "lanes": lanes, "readers": readers,
            "index_bytes": bytes(index_b)}

def parse_footer(block_bytes, fo_abs):
    f = block_bytes[fo_abs:fo_abs+10]
    if len(f) < 10: raise ValueError("trunc footer")
    flags = u16le(f, 0)
    tc = u16le(f, 2)
    lc = u16le(f, 4)
    litc = u16le(f, 6)
    dc = u16le(f, 8)
    ml = flags & 7
    mt = (flags >> 3) & 7
    mlen = (flags >> 6) & 7
    md = (flags >> 9) & 7
    res = (flags >> 12) & 15
    return {"flags": flags, "tc": tc, "lc": lc, "litc": litc, "dc": dc,
            "ml": ml, "mt": mt, "mlen": mlen, "md": md, "res": res}

def parse_compressed_block(stream, blk):
    """blk from walk(). Returns full parse dict. Aborts on HUFFMAN."""
    off = blk["off"]; ds = blk["ds"]; bo = blk["bo"]; fo = blk["fo"]
    tot = blk["tot"]
    b = bytes(stream[off:off+tot])
    if len(b) < tot: raise ValueError("trunc block")
    footer = parse_footer(b, fo)
    # byte region
    bytereg = bytes(b[9:bo])
    # bitstream lanes
    lanes = parse_bitstream_lanes(b, bo, fo)
    # byte-region cursor in substream order 0,1,2,3
    modes = [footer["ml"], footer["mt"], footer["mlen"], footer["md"]]
    counts = [footer["litc"], footer["tc"], footer["lc"], footer["dc"]]
    names = ["lit", "tok", "len", "dist"]
    for m, c, nm in zip(modes, counts, names):
        if m == 2:
            raise ValueError(f"HUFFMAN mode in {nm} (counts {counts})")
        if m not in (0, 1):
            raise ValueError(f"reserved mode {m} in {nm}")
    # consume byte region
    cur = 0
    subs = {}
    for idx, nm in enumerate(names):
        m = modes[idx]; c = counts[idx]
        if c == 0:
            subs[nm] = b""
            continue
        if m == 0:  # RAW
            if cur + c > len(bytereg): raise ValueError(f"bytereg overread {nm}")
            subs[nm] = bytes(bytereg[cur:cur+c])
            cur += c
        elif m == 1:  # REPEAT
            if cur + 1 > len(bytereg): raise ValueError(f"bytereg overread {nm} repeat")
            v = bytereg[cur]; cur += 1
            subs[nm] = bytes([v])*c
    bref = cur  # bytes consumed
    # distance symbols -> suffixes -> distances (suffix pass from bitpos 0, no Huffman)
    dsyms = list(subs["dist"])
    readers = lanes["readers"]
    dists = []
    sufs = []
    sbs = []
    low3s = []
    for i, dsym in enumerate(dsyms):
        sb = (dsym >> 3) & 31
        low3 = dsym & 7
        lane = i % 8
        suf = readers[lane].read(sb) if sb else 0
        d = (8 << sb) + low3 + 8*suf - 7
        sbs.append(sb); low3s.append(low3); sufs.append(suf); dists.append(d)
    # tokens raw
    toks = list(subs["tok"])
    lits = bytes(subs["lit"])
    lens = bytes(subs["len"])
    return {"blk": blk, "block_bytes": b, "footer": footer, "modes": modes, "counts": counts,
            "bytereg": bytereg, "bref": bref, "lanes": lanes,
            "lits": lits, "toks": toks, "lens": lens, "dsyms": dsyms,
            "sbs": sbs, "low3s": low3s, "sufs": sufs, "dists": dists}

def tok_fields(t):
    lit_short = (t >> 6) & 3
    new_dist = (t >> 5) & 1
    if new_dist == 0:
        rep = (t >> 3) & 3
        ls = t & 7
        lim = 7
    else:
        rep = None
        ls = t & 31
        lim = 31
    return {"t": t, "lit": lit_short, "new": new_dist, "rep": rep, "ls": ls, "lim": lim}

def decode_len_list(short, esc, len_bytes, cursor):
    """Returns (value, new_cursor, bytes_consumed)."""
    if short != esc:
        return (short, cursor, 0)
    if cursor >= len(len_bytes): raise ValueError("len cursor overrun")
    extra = len_bytes[cursor]; cursor += 1
    if extra == 255:
        if cursor + 4 > len(len_bytes): raise ValueError("len u32 overrun")
        extra = u32le(len_bytes, cursor); cursor += 4
        return (esc + extra, cursor, 5)
    return (esc + extra, cursor, 1)

def replay_stream(stream, verbose=False):
    """Replay all blocks. Returns (out_bytes, info). Raises on violation.
    Assumes no Huffman (parse_compressed_block aborts otherwise).
    Length escape order: lit first, then len (assumed; verify via exactness).
    """
    blks = walk(stream)
    out = bytearray()
    recent = [1, 1, 1, 1]
    info_blocks = []
    for blk in blks:
        if blk["tag"] == 0xFF:
            break
        if blk["tag"] == 0x00:
            off = blk["off"]; ds = blk["ds"]
            data = bytes(stream[off+5:off+5+ds])
            if len(data) != ds: raise ValueError("raw trunc")
            out.extend(data)
            info_blocks.append({"blk": blk, "type": "raw"})
        elif blk["tag"] == 0x01:
            p = parse_compressed_block(stream, blk)
            f = p["footer"]
            tc, lc, litc, dc = f["tc"], f["lc"], f["litc"], f["dc"]
            lits = p["lits"]; toks = p["toks"]; lenb = p["lens"]; dists = p["dists"]
            # cursors
            lit_cur = 0; len_cur = 0; dist_cur = 0
            block_start = len(out)
            # first-byte rule
            if len(out) == 0:
                if litc == 0: raise ValueError("C first block litc==0")
                out.append(lits[0]); lit_cur = 1
            # per token
            tok_infos = []
            for ti, t in enumerate(toks):
                tf = tok_fields(t)
                # lit run
                lit_run, len_cur, _ = decode_len_list(tf["lit"], 3, lenb, len_cur)
                # match code
                mc, len_cur, _ = decode_len_list(tf["ls"], tf["lim"], lenb, len_cur)
                ml = mc + 2
                # distance
                if tf["new"] == 1:
                    if dist_cur >= len(dists): raise ValueError("C14 dist exhausted")
                    d = dists[dist_cur]; dist_cur += 1
                    sel = 4
                else:
                    sel = tf["rep"]
                    d = recent[sel]
                # MTF update
                # for j=min(sel,3) down to 1: recent[j]=recent[j-1]; recent[0]=d
                ms = sel if sel < 4 else 3
                # need min(sel,3): if sel==4 -> 3
                if sel == 4: ms = 3
                else: ms = sel
                for j in range(ms, 0, -1):
                    recent[j] = recent[j-1]
                recent[0] = d
                # literal copy
                if lit_cur + lit_run > len(lits):
                    raise ValueError(f"C15 lit overrun tok{ti} t=0x{t:02x} run={lit_run} cur={lit_cur} litc={len(lits)}")
                # clamp to block? No, must fit exactly; but check decoded_size?
                # copy lits
                for k in range(lit_run):
                    out.append(lits[lit_cur]); lit_cur += 1
                # match copy with C13
                total_before_match = len(out)
                if d == 0 or d > total_before_match:
                    raise ValueError(f"C13 d={d} total={total_before_match} tok{ti} t=0x{t:02x}")
                # OVER clamp? For now exact; if match would exceed block decoded_size, clamp?
                # Check: block ds
                # Standard: copy ml bytes, but if block would overflow ds, what? C17 requires exact fill.
                # Implement clamp to block end if overflow (OVER behavior), record.
                remain_block = (block_start + blk["ds"]) - len(out)
                # remain_block should be >=0
                take = ml
                clamped = 0
                if take > remain_block:
                    # OVER clamp hypothesis
                    take = remain_block
                    clamped = ml - take
                for k in range(take):
                    out.append(out[len(out)-d])
                # if clamped, remaining tokens must be none? C21: if block filled exactly and tokens remain, reject.
                # We continue; after loop C17 checks.
                tok_infos.append({"i": ti, "t": t, "tf": tf, "lit_run": lit_run, "ml": ml, "d": d, "sel": sel, "clamped": clamped})
                if clamped:
                    # block filled; if more tokens remain, that's C21 violation? But OVER-terminator may be last token.
                    # Record and continue to let final checks catch.
                    pass
            # end checks C17-C20
            expect_end = block_start + blk["ds"]
            if len(out) != expect_end:
                raise ValueError(f"C17 wrote {len(out)-block_start} != ds {blk['ds']} (lit_cur {lit_cur}/{len(lits)} dist {dist_cur}/{len(dists)} len {len_cur}/{len(lenb)})")
            if lit_cur != len(lits):
                raise ValueError(f"C18 lit {lit_cur} != {len(lits)}")
            if dist_cur != len(dists):
                raise ValueError(f"C19 dist {dist_cur} != {len(dists)}")
            if len_cur != len(lenb):
                raise ValueError(f"C20 len {len_cur} != {len(lenb)}")
            info_blocks.append({"blk": blk, "type": "comp", "parse": p, "toks": tok_infos, "recent_after": list(recent)})
        else:
            raise ValueError("badtag")
    return (bytes(out), {"blocks": info_blocks, "recent": recent})

def fmt_parse(p):
    f = p["footer"]
    L = p["lanes"]
    s = []
    s.append(f"flags=0x{f['flags']:04x} ml={f['ml']} mt={f['mt']} mlen={f['mlen']} md={f['md']} tc={f['tc']} lc={f['lc']} litc={f['litc']} dc={f['dc']}")
    s.append(f"bytereg len={len(p['bytereg'])} consumed={p['bref']} toks={[f'0x{x:02x}' for x in p['toks']]}")
    s.append(f"dsyms={[f'0x{x:02x}' for x in p['dsyms']]} sbs={p['sbs']} sufs={p['sufs']} dists={p['dists']}")
    s.append(f"lanes lens={L['lane_lens']} ib={L['ib']} rs={L['rs']} idx={L.get('index_bytes',b'').hex() if L.get('index_bytes') else ''}")
    return "\n".join(s)

if __name__ == "__main__":
    import sys
    data = open(sys.argv[1], "rb").read()
    blks = walk(data)
    print(f"nblk={len([b for b in blks if b['tag']!=0xFF])} blocks:")
    for b in blks:
        print(b)
        if b["tag"] == 0x01:
            try:
                p = parse_compressed_block(data, b)
                print(fmt_parse(p))
            except Exception as e:
                print(f"  parse fail: {e}")
    try:
        out, info = replay_stream(data)
        print(f"replay ok out={len(out)}")
    except Exception as e:
        print(f"replay fail: {e}")
