#!/usr/bin/env python3
"""Own framing + lane-index + S3.8 header-walk parser. Implements claimed algorithm from allowed docs only."""
import os, struct, sys
from fractions import Fraction

BASE = os.path.dirname(os.path.abspath(__file__))
ENC = os.path.join(BASE, "enc")

def u16le(b, o): return b[o] | (b[o+1] << 8)
def u32le(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def reverse_bits(v, n):
    r = 0
    for _ in range(n):
        r = (r << 1) | (v & 1)
        v >>= 1
    return r

def kraft_fraction(lengths):
    return sum((Fraction(1, 1 << L) for L in lengths if L), Fraction(0))

def kraft10(lengths):
    return sum((1 << (10 - L)) for L in lengths if L)

def build_canonical(lengths):
    """lengths: list per symbol. Returns (max_len, table list of (sym,L) size 2^max_len, first_code dict, ok, detail)."""
    n = len(lengths)
    nz = [L for L in lengths if L]
    if not nz:
        return None
    max_len = max(nz)
    count = [0] * (max_len + 1)
    for L in nz:
        if L > 10:
            return {"error": f"max_len {L} > 10"}
        count[L] += 1
    # S3.7.b recurrence
    first_code = {}
    code = 0
    # count[0] unused; count[len-1] for len=1 uses count[0]=0
    for ln in range(1, max_len + 1):
        code = (code + (count[ln-1] if ln-1 < len(count) else 0)) << 1
        first_code[ln] = code
    next_code = dict(first_code)
    size = 1 << max_len
    table = [None] * size
    for sym in range(n):
        L = lengths[sym]
        if L == 0:
            continue
        c = next_code[L]
        next_code[L] += 1
        idx = reverse_bits(c, L)
        step = 1 << L
        while idx < size:
            table[idx] = (sym, L)
            idx += step
    # check full coverage
    holes = sum(1 for e in table if e is None)
    kf = kraft_fraction(lengths)
    k10 = kraft10(lengths)
    return {"max_len": max_len, "table": table, "holes": holes,
            "kraft_frac": kf, "kraft10": k10, "kraft_ok": (kf == 1),
            "first_code": first_code}

class LaneReader:
    def __init__(self, lane_bytes_list):
        self.lanes = lane_bytes_list  # list of bytes
        self.bitpos = [0] * 8
        self.overrun = [False] * 8
    def bits_left(self, lane):
        return len(self.lanes[lane]) * 8 - self.bitpos[lane]
    def peek(self, lane, n):
        """peek low n bits without consuming; None if overrun."""
        if n == 0:
            return 0
        if self.bitpos[lane] + n > len(self.lanes[lane]) * 8:
            return None
        out = 0
        for k in range(n):
            p = self.bitpos[lane] + k
            byte = self.lanes[lane][p // 8]
            bit = (byte >> (p % 8)) & 1
            out |= (bit << k)
        return out
    def skip(self, lane, n):
        if self.bitpos[lane] + n > len(self.lanes[lane]) * 8:
            self.overrun[lane] = True
            return False
        self.bitpos[lane] += n
        return True
    def read(self, lane, n):
        v = self.peek(lane, n)
        if v is None:
            self.overrun[lane] = True
            return None
        self.bitpos[lane] += n
        return v
    def decode_one(self, lane, built):
        # Real decoder peeks max_len bits from 64-bit window (8-byte look-ahead
        # into whole source, S3.4.a); table replicated at stride 2^L so high bits
        # beyond lane end don't affect symbol. Model: zero-extend beyond lane.
        max_len = built["max_len"]
        avail = len(self.lanes[lane]) * 8 - self.bitpos[lane]
        if avail <= 0:
            self.overrun[lane] = True
            return None
        take = min(avail, max_len)
        v = self.peek(lane, take)
        # high (max_len-take) bits zero (replication makes them irrelevant)
        ent = built["table"][v]
        if ent is None:
            return ("HOLE", v)
        sym, L = ent
        if L > avail:
            self.overrun[lane] = True
            return None
        self.bitpos[lane] += L
        return sym

def parse_stream(path):
    b = open(path, "rb").read()
    blocks = []
    pos = 0
    n = len(b)
    err = None
    while True:
        if pos >= n:
            err = f"ran out at pos {pos}"
            break
        tag = b[pos]
        if tag == 0xFF:
            blocks.append({"type": "END", "off": pos})
            pos += 1
            break
        elif tag == 0x00:
            if pos + 5 > n:
                err = "trunc raw header"; break
            ds = u32le(b, pos+1)
            blocks.append({"type": "RAW", "off": pos, "decoded": ds, "total": 5+ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n:
                err = "trunc comp header"; break
            ds = u32le(b, pos+1)
            bo = u16le(b, pos+5)
            fo = u16le(b, pos+7)
            blocks.append({"type": "COMP", "off": pos, "decoded": ds,
                           "bitoff": bo, "footoff": fo, "total": fo+10})
            pos += fo + 10
        else:
            err = f"bad tag {tag:#x} at {pos}"
            break
    trailing = n - pos
    return {"bytes": b, "blocks": blocks, "err": err, "trailing": trailing, "total": n}

def parse_comp(block, src):
    off = block["off"]
    ds = block["decoded"]; bo = block["bitoff"]; fo = block["footoff"]
    res = dict(block)
    # constraints C1..C7 quick
    remaining = len(src) - off
    res["C1"] = remaining >= 9
    res["C2"] = ds != 0
    res["C4"] = bo >= 9
    res["C5"] = bo <= fo
    res["C6"] = fo < ds
    res["C7"] = fo + 10 < remaining
    # footer
    fpos = off + fo
    flags = u16le(src, fpos)
    tok_c = u16le(src, fpos+2)
    len_c = u16le(src, fpos+4)
    lit_c = u16le(src, fpos+6)
    dis_c = u16le(src, fpos+8)
    res.update({"flags": flags, "tok_c": tok_c, "len_c": len_c, "lit_c": lit_c, "dis_c": dis_c,
                "mode_lit": flags & 7, "mode_tok": (flags >> 3) & 7,
                "mode_len": (flags >> 6) & 7, "mode_dis": (flags >> 9) & 7,
                "reserved": (flags >> 12) & 0xF})
    # bitstream region
    rstart = off + bo; rend = off + fo
    region = src[rstart:rend]
    rsize = len(region)
    res["region_size"] = rsize
    if rsize == 0:
        res["index_bits"] = None
        res["lanes"] = None
        return res
    ib = src[rend-1] >> 3
    isize = max(4, (7*ib + 12)//8)
    psize = rsize - isize
    res.update({"index_bits": ib, "index_size": isize, "payload_size": psize})
    res["S33a_ok"] = 1 <= ib <= 23
    res["S33b_ok"] = rsize > isize
    if not (1 <= ib <= 23) or not (rsize > isize):
        res["lanes"] = None
        return res
    # parse 7 fields; load u32le from src at index byte offsets (allow reading into footer+)
    lane_lens = []
    ok = True
    for i in range(7):
        bit = i * ib
        bytepos = psize + bit // 8
        abspos = rstart + bytepos
        if abspos + 4 > len(src):
            ok = False; lane_lens.append(None)
            continue
        w = u32le(src, abspos)
        f = (w >> (bit % 8)) & ((1 << ib) - 1) if ib > 0 else 0
        lane_lens.append(f)
    res["lane_lens_0_6"] = lane_lens
    if any(v is None for v in lane_lens):
        res["lanes"] = None
        return res
    s = sum(lane_lens)
    lane7 = psize - s
    res["lane7"] = lane7
    # lane starts check
    starts = []
    acc = 0
    for v in lane_lens:
        starts.append(acc); acc += v
    starts.append(acc)  # lane7 start
    res["lane_starts"] = starts
    res["lanes_ok"] = all(st <= psize for st in starts) and lane7 >= 0
    if not res["lanes_ok"]:
        res["lanes"] = None
        return res
    lanes = []
    for i in range(7):
        lanes.append(region[starts[i]:starts[i]+lane_lens[i]])
    lanes.append(region[starts[7]:starts[7]+lane7])
    # sanity: concat lanes == payload
    res["lanes"] = lanes
    res["payload_len_check"] = sum(len(l) for l in lanes) == psize
    return res

SUBSTREAMS = [(0, "literals", "lit_c", "mode_lit"),
              (1, "tokens", "tok_c", "mode_tok"),
              (2, "lengths", "len_c", "mode_len"),
              (3, "distances", "dis_c", "mode_dis")]

def walk_headers(comp, src, start_lane=0):
    """Walk all HUFFMAN substream headers in decode order with own decoder.
    start_lane: round-robin start lane for packed lengths AND main symbols (hypothesis test).
    Returns list of per-header dicts."""
    if comp["lanes"] is None:
        return {"error": "no lanes", "headers": []}
    lr = LaneReader(comp["lanes"])
    headers = []
    for idx, name, cnt_key, mode_key in SUBSTREAMS:
        cnt = comp[cnt_key]; mode = comp[mode_key]
        if mode != 2:
            headers.append({"substream": name, "mode": mode, "count": cnt, "skipped": True})
            continue
        h = {"substream": name, "mode": 2, "count": cnt, "lane0_bitpos_before": lr.bitpos[0]}
        # read 11x3 meta lengths from lane 0
        meta = []
        fail = False
        for k in range(11):
            v = lr.read(0, 3)
            if v is None:
                fail = True; break
            meta.append(v)
        h["meta_lengths"] = meta
        h["meta_overrun"] = fail
        if fail:
            h["verdict"] = "META-OVERRUN"
            headers.append(h)
            break
        # group bitmap 32 bits from lane 0
        gb = lr.read(0, 32)
        if gb is None:
            h["verdict"] = "BITMAP-OVERRUN"
            headers.append(h)
            break
        h["group_bitmap"] = gb
        h["popcount"] = bin(gb).count("1")
        h["used_claimed"] = 8 * h["popcount"]
        h["lane0_bitpos_after_hdr"] = lr.bitpos[0]
        # build meta table
        mb = build_canonical(meta)
        if mb is None or "error" in mb:
            h["meta_build"] = mb
            h["verdict"] = "META-BUILD-FAIL"
            headers.append(h)
            break
        h["meta_max"] = mb["max_len"]
        h["meta_kraft_frac"] = str(mb["kraft_frac"])
        h["meta_kraft10"] = mb["kraft10"]
        h["meta_kraft_ok"] = mb["kraft_ok"]
        h["meta_holes"] = mb["holes"]
        h["meta_distinct_nz"] = len(set(v for v in meta if v != 0))
        h["meta_nzcount"] = sum(1 for v in meta if v != 0)
        if not mb["kraft_ok"]:
            h["verdict"] = "META-KRAFT-FAIL"
            headers.append(h)
            # continue? stop this block walk since lanes desync
            break
        # decode used symbols round-robin start_lane.. (symbol j from lane (start_lane+j)%8)
        used = h["used_claimed"]
        if gb == 0:
            h["verdict"] = "BITMAP-ZERO"
            headers.append(h)
            break
        pk = []
        pk_fail = None
        for j in range(used):
            lane = (start_lane + j) % 8
            s = lr.decode_one(lane, mb)
            if s is None:
                pk_fail = f"overrun j={j} lane={lane}"
                break
            if isinstance(s, tuple):
                pk_fail = f"hole j={j} lane={lane} idx={s[1]}"
                break
            pk.append(s)
        h["packed"] = pk
        h["packed_fail"] = pk_fail
        h["packed_len"] = len(pk)
        h["packed_range"] = (min(pk), max(pk)) if pk else (None, None)
        h["packed_bad"] = [v for v in pk if v < 0 or v > 10]
        if pk_fail:
            h["verdict"] = "PACKED-FAIL:" + pk_fail
            headers.append(h)
            break
        if h["packed_bad"]:
            h["verdict"] = f"PACKED-RANGE-FAIL bad={h['packed_bad'][:5]}"
            headers.append(h)
            break
        # scatter
        lengths = [0]*256
        p = 0
        for g in range(32):
            if (gb >> g) & 1:
                for k in range(8):
                    lengths[8*g+k] = pk[p]; p += 1
        h["scatter_consumed"] = p
        # build main table
        tb = build_canonical(lengths)
        if tb is None or "error" in tb:
            h["main_build"] = tb
            h["verdict"] = "MAIN-BUILD-FAIL"
            headers.append(h)
            break
        h["main_max"] = tb["max_len"]
        h["main_kraft_frac"] = str(tb["kraft_frac"])
        h["main_kraft10"] = tb["kraft10"]
        h["main_kraft_ok"] = tb["kraft_ok"]
        h["main_holes"] = tb["holes"]
        h["main_nz"] = sum(1 for v in lengths if v != 0)
        if not tb["kraft_ok"]:
            h["verdict"] = "MAIN-KRAFT-FAIL"
            headers.append(h)
            break
        # decode count symbols round-robin start_lane
        syms = []
        sym_fail = None
        for j in range(cnt):
            lane = (start_lane + j) % 8
            s = lr.decode_one(lane, tb)
            if s is None:
                sym_fail = f"overrun j={j} lane={lane}"
                break
            if isinstance(s, tuple):
                sym_fail = f"hole j={j} lane={lane}"
                break
            syms.append(s)
        h["syms_decoded"] = len(syms)
        h["syms_fail"] = sym_fail
        h["syms_distinct"] = len(set(syms)) if syms else 0
        if sym_fail:
            h["verdict"] = "SYMS-FAIL:" + sym_fail
            headers.append(h)
            break
        h["verdict"] = "OK"
        h["lane_bitpos_after"] = list(lr.bitpos)
        headers.append(h)
    return {"headers": headers, "final_bitpos": lr.bitpos, "overruns": lr.overrun}

def main():
    import glob
    files = sorted(glob.glob(os.path.join(ENC, "*.lzmesh")))
    print(f"files={len(files)}")
    for path in files:
        name = os.path.basename(path)
        ps = parse_stream(path)
        b = ps["bytes"]
        ncomp = sum(1 for bl in ps["blocks"] if bl["type"] == "COMP")
        nraw = sum(1 for bl in ps["blocks"] if bl["type"] == "RAW")
        print(f"\n=== {name} total={ps['total']} blocks={len(ps['blocks'])} comp={ncomp} raw={nraw} err={ps['err']} trailing={ps['trailing']}")
        for bl in ps["blocks"]:
            if bl["type"] != "COMP":
                continue
            c = parse_comp(bl, b)
            print(f"  COMP off={bl['off']} dec={c['decoded']} bitoff={c['bitoff']} footoff={c['footoff']} flags={c['flags']:#06x} modes=L{c['mode_lit']}T{c['mode_tok']}N{c['mode_len']}D{c['mode_dis']} rsv={c['reserved']} counts=T{c['tok_c']}N{c['len_c']}L{c['lit_c']}D{c['dis_c']} region={c['region_size']} ib={c.get('index_bits')} isz={c.get('index_size')} psz={c.get('payload_size')} lanes0-6={c.get('lane_lens_0_6')} lane7={c.get('lane7')} lanes_ok={c.get('lanes_ok')} C={int(c['C1'])}{int(c['C2'])}{int(c['C4'])}{int(c['C5'])}{int(c['C6'])}{int(c['C7'])}")

if __name__ == "__main__":
    main()
