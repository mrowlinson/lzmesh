#!/usr/bin/env python3
"""Extract token/match choices from all-RAW/REPEAT compressed blocks.
Own decoder for tokens+lengths+distances(symbols); lane reader for suffix bits.
Fails loudly on any HUFFMAN substream (lanes would hold Huffman data)."""
import struct, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from walk import walk, parse_footer

class LaneReader:
    def __init__(self, data):
        self.d = data
        self.bitpos = 0
    def read(self, n):
        v = 0
        for k in range(n):
            bi = self.bitpos
            if bi // 8 >= len(self.d):
                raise ValueError(f"lane-overrun bitpos={bi} len={len(self.d)} n={n}")
            bit = (self.d[bi // 8] >> (bi % 8)) & 1
            v |= (bit << k)
            self.bitpos += 1
        return v

def parse_lanes(region):
    """Returns list of 8 lane byte-strings. region = bitstream bytes."""
    if len(region) == 0:
        return [b""] * 8, dict(index_bits=0, index_size=0,
                               payload_size=0, lens=[0]*8)
    index_bits = region[-1] >> 3
    if not (1 <= index_bits <= 23):
        raise ValueError(f"index_bits={index_bits} out of range")
    index_size = max(4, (7 * index_bits + 12) // 8)
    if len(region) <= index_size:
        raise ValueError(f"region {len(region)} <= index {index_size}")
    payload_size = len(region) - index_size
    payload = region[:payload_size]
    index_bytes = region[payload_size:]
    idx = int.from_bytes(index_bytes, 'little')
    lens = [(idx >> (i * index_bits)) & ((1 << index_bits) - 1) for i in range(7)]
    if sum(lens) > payload_size:
        raise ValueError(f"lane lens {lens} exceed payload {payload_size}")
    lens.append(payload_size - sum(lens))
    lanes = []
    off = 0
    for L in lens:
        lanes.append(payload[off:off+L])
        off += L
    return lanes, dict(index_bits=index_bits, index_size=index_size,
                       payload_size=payload_size, lens=lens)

def extract_block(enc, b, global_out, recent):
    """Decode one compressed block. Returns (tokens_info, new_global_out, new_recent, debug).
    tokens_info: list of dicts per token."""
    f = parse_footer(enc, b)
    modes = f['modes']
    if any(m == 2 for m in modes):
        raise ValueError(f"HUFFMAN present modes={modes} -- skip")
    if any(m not in (0, 1) for m in modes):
        raise ValueError(f"reserved mode {modes}")
    base = b['pos']
    byte_region = enc[base+9:base+b['bo']]
    cur = 0
    def take(count, mode, name):
        nonlocal cur
        if mode == 0:
            if cur + count > len(byte_region):
                raise ValueError(f"{name} overrun {cur}+{count}>{len(byte_region)}")
            v = byte_region[cur:cur+count]
            cur += count
            return bytes(v)
        else:  # REPEAT
            if count == 0:
                return b""
            if cur + 1 > len(byte_region):
                raise ValueError(f"{name} repeat overrun")
            v = bytes([byte_region[cur]]) * count
            cur += 1
            return v
    lits = take(f['literal_count'], modes[0], 'lit')
    toks = take(f['token_count'], modes[1], 'tok')
    lens = take(f['length_count'], modes[2], 'len')
    dsyms = take(f['distance_count'], modes[3], 'dist')
    bit_region = enc[base+b['bo']:base+b['fo']]
    lanes, linfo = parse_lanes(bytes(bit_region))
    readers = [LaneReader(l) for l in lanes]
    # replay
    out = global_out
    lit_cur = 0
    len_cur = 0
    dist_cur = 0
    infos = []
    if out == 0:
        if len(lits) < 1:
            raise ValueError("first-byte rule but litc==0")
        out += 1
        lit_cur += 1
    def decode_len(short, escape):
        nonlocal len_cur
        if short != escape:
            return short
        if len_cur >= len(lens):
            raise ValueError("length cursor overrun")
        extra = lens[len_cur]; len_cur += 1
        if extra == 255:
            if len_cur + 4 > len(lens):
                raise ValueError("u32 length overrun")
            (extra,) = struct.unpack_from('<I', lens, len_cur)
            len_cur += 4
        return escape + extra
    for ti, t in enumerate(toks):
        lit_short = (t >> 6) & 3
        new_dist = (t >> 5) & 1
        if new_dist:
            len_short = t & 0x1F
            len_limit = 31
            sel = 4
        else:
            rep_index = (t >> 3) & 3
            len_short = t & 7
            len_limit = 7
            sel = rep_index
        lit_run = decode_len(lit_short, 3)
        match_code = decode_len(len_short, len_limit)
        match_len = match_code + 2
        if new_dist:
            if dist_cur >= len(dsyms):
                raise ValueError("dist overrun")
            sym = dsyms[dist_cur]
            sb = sym >> 3
            low3 = sym & 7
            suffix = readers[dist_cur % 8].read(sb) if sb else 0
            distance = (8 << sb) + low3 + 8 * suffix - 7
            dist_idx = dist_cur
            dist_cur += 1
        else:
            distance = recent[sel]
            sym, sb, suffix, dist_idx = None, None, None, None
        match_pos = out + lit_run
        infos.append(dict(ti=ti, tok=f"0x{t:02x}", lit_run=lit_run, match_len=match_len,
                          match_pos=match_pos, new_dist=new_dist, sel=sel,
                          distance=distance, sym=(f"0x{sym:02x}" if sym is not None else None),
                          sb=sb, suffix=suffix, dist_idx=dist_idx))
        # recent update
        for j in range(min(sel, 3), 0, -1):
            recent[j] = recent[j-1]
        recent[0] = distance
        out += lit_run + match_len
        lit_cur += lit_run
    dbg = dict(lits=len(lits), toks=len(toks), lens=len(lens), dsyms=len(dsyms),
               byte_region=len(byte_region), consumed=cur, bit_region=len(bit_region),
               linfo=linfo, lit_cur=lit_cur, len_cur=len_cur, dist_cur=dist_cur,
               out=out, expect=global_out + b['decoded_size'])
    return infos, out, recent, dbg, f

def extract_stream(encfile):
    enc = open(encfile, 'rb').read()
    blocks, tpos, ok, msg = walk(enc)
    assert ok, msg
    recent = [1, 1, 1, 1]
    gout = 0
    allinfos = []
    for b in blocks:
        if b['tag'] == 0:
            gout += b['decoded_size']
            # raw block: recent unchanged (S3.12.c hypothesis)
        else:
            infos, gout, recent, dbg, f = extract_block(enc, b, gout, recent)
            allinfos.append((b, f, infos, dbg))
    return allinfos, gout, recent

if __name__ == "__main__":
    allinfos, gout, recent = extract_stream(sys.argv[1])
    print(f"stream out={gout} final_recent={recent}")
    for b, f, infos, dbg in allinfos:
        print(f"block pos={b['pos']} ds={b['decoded_size']} flags=0x{f['flags']:04x} modes={f['modes']} tc={f['token_count']} lc={f['length_count']} litc={f['literal_count']} dc={f['distance_count']}")
        print(f"  dbg={dbg}")
        for i in infos:
            print(f"  t{i['ti']} tok={i['tok']} litrun={i['lit_run']} mlen={i['match_len']} mpos={i['match_pos']} newd={i['new_dist']} sel={i['sel']} dist={i['distance']} sym={i['sym']} sb={i['sb']} suf={i['suffix']}")
