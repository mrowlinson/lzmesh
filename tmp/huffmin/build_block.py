#!/usr/bin/env python3
"""build_block.py — hand-built compressed-block crafter for huffmin probe.
Wall: clean-room. Spec source: docs/02 S2/S3 (lines 1-1001 window only).
Black-box Apple decoder only. All artifacts local tmp/huffmin/.
Terse fragments. Depth max.
"""
import struct, math, sys

def reverse_bits(c, L):
    r = 0
    for i in range(L):
        r = (r << 1) | ((c >> i) & 1)
    # above builds MSB-first? need proper reverse: bit i of c -> bit L-1-i of r
    # redo cleanly:
    r = 0
    for i in range(L):
        if (c >> i) & 1:
            r |= 1 << (L - 1 - i)
    return r

def kraft_sum_1024(lengths):
    s = 0
    for L in lengths:
        if L:
            if L > 10:
                return None  # invalid length
            s += 1 << (10 - L)
    return s

def canonical_codes(lengths, max_len=None):
    """Return dict sym->(code, L) or (None, err). S3.7.b recurrence."""
    n = len(lengths)
    if max_len is None:
        max_len = max(lengths) if max(lengths) > 0 else 0
    count = [0] * (max_len + 1)
    for L in lengths:
        if L:
            if L > max_len:
                return None, f"len {L} > max {max_len}"
            count[L] += 1
    first = {}
    code = 0
    for ln in range(1, max_len + 1):
        code = (code + (count[ln-1] if ln-1 < len(count) else 0)) << 1
        if code + count[ln] > (1 << ln):
            return None, f"over-subscribed at len {ln}: code={code} cnt={count[ln]}"
        first[ln] = code
    nxt = dict(first)
    out = {}
    for sym in range(n):
        L = lengths[sym]
        if L:
            c = nxt[L]
            nxt[L] += 1
            out[sym] = (c, L)
    # under-subscribed allowed here (caller checks Kraft); codes still valid
    return out, None

def craft_meta_lengths(used_vals):
    """Given list of used length-values (0..10), return meta_lengths[11] Kraft-complete.
    Generic splitting method. Most-frequent gets shortest.
    """
    from collections import Counter
    distinct = sorted(set(used_vals))
    for v in distinct:
        assert 0 <= v <= 10, f"used val {v} out of meta alphabet"
    m = [0]*11
    nd = len(distinct)
    if nd == 0:
        # no used symbols (bitmap 0): still need valid meta? use degenerate [1,1] for 0,1
        m[0] = 1; m[1] = 1
        return m
    if nd == 1:
        v = distinct[0]
        m[v] = 1
        extra = 1 if v == 0 else 0
        m[extra] = 1
        return m
    # n>=2: generate n lengths via splitting
    lens = [1, 1]
    while len(lens) < nd:
        mn = min(lens)
        lens.remove(mn)
        lens.append(mn+1); lens.append(mn+1)
    lens.sort()
    freq = Counter(used_vals)
    # most frequent -> shortest
    order = sorted(distinct, key=lambda v: (-freq[v], v))
    for v, L in zip(order, lens):
        m[v] = L
    return m

class LaneWriter:
    def __init__(self):
        self.bits = [ [] for _ in range(8) ]  # list of bit ints LSB-first order
    def write(self, lane, value, nbits):
        for i in range(nbits):
            self.bits[lane].append((value >> i) & 1)
    def write_rev_code(self, lane, code, L):
        r = reverse_bits(code, L)
        self.write(lane, r, L)
    def flush(self):
        out = []
        for lane in range(8):
            b = self.bits[lane]
            nb = (len(b) + 7)//8
            arr = bytearray(nb)
            for i, bit in enumerate(b):
                if bit:
                    arr[i//8] |= 1 << (i % 8)
            # padding zeros already
            out.append(bytes(arr))
        return out

def build_bitstream_region(lane_bytes_list):
    """Given 8 lane byte-strings, build region per S3.3/S5.6. Returns region bytes, ib, isz, pay."""
    lens = [len(b) for b in lane_bytes_list]
    mx = max(lens)
    assert mx > 0, "HUFFMAN requires non-empty bitstream"
    ib = mx.bit_length()  # floor(log2(mx))+1
    assert 1 <= ib <= 23, f"index_bits {ib} out of range"
    isz = max(4, (7*ib + 12)//8)
    pay = sum(lens)
    # pack index
    idx = bytearray(isz)
    for i in range(7):
        v = lens[i]
        assert v < (1 << ib), f"lane{i} len {v} needs >{ib} bits"
        for b in range(ib):
            if (v >> b) & 1:
                pos = i*ib + b
                idx[pos//8] |= 1 << (pos % 8)
    # padding bits between 7*ib and 8*isz-5 must be zero (already)
    # OR index_bits into top 5 of last byte
    assert (idx[-1] >> 3) == 0, f"index last byte top bits nonzero before OR: {idx[-1]:02x}"
    idx[-1] |= (ib << 3) & 0xFF
    region = b"".join(lane_bytes_list) + bytes(idx)
    # verify
    assert (region[-1] >> 3) == ib
    return bytes(region), ib, isz, pay

def encode_huffman_substream(lw, lengths, payload, lane_start=0, verbose=False):
    """Encode one HUFFMAN substream into LaneWriter lw (appends).
    lengths: 256 list 0..10. payload: bytes/list of symbols.
    Returns dict with kraft, meta, codes, over_err.
    Header (meta 33b + bitmap 32b) -> lane0 only. used + payload round-robin from lane0.
    """
    assert len(lengths) == 256
    # groups
    gbits = 0
    for g in range(32):
        seg = lengths[8*g:8*g+8]
        if any(seg):
            gbits |= 1 << g
    # allow forced bitmap override via lengths attr? caller handles separate func for bitmap0
    return encode_huffman_substream_with_bitmap(lw, lengths, payload, gbits, verbose)

def encode_huffman_substream_with_bitmap(lw, lengths, payload, gbits, verbose=False):
    ks = kraft_sum_1024(lengths)
    # meta
    used = []
    for g in range(32):
        if (gbits >> g) & 1:
            used.extend(lengths[8*g:8*g+8])
    meta = craft_meta_lengths(used)
    mks = kraft_sum_1024(meta)
    # write meta 11x3 to lane0
    for v in meta:
        assert 0 <= v <= 7, f"meta len {v} >7"
        lw.write(0, v, 3)
    lw.write(0, gbits & 0xFFFFFFFF, 32)
    # meta codes
    mcodes, merr = canonical_codes(meta, max_len=max(meta) if max(meta)>0 else 0)
    assert merr is None, f"meta over-subscribed (bug): {merr}"
    # encode used round-robin
    for j, sym in enumerate(used):
        lane = j % 8
        assert sym in mcodes, f"used sym {sym} missing meta code (meta={meta})"
        c, L = mcodes[sym]
        lw.write_rev_code(lane, c, L)
    # main codes
    ml = max(lengths) if max(lengths)>0 else 0
    codes, err = canonical_codes(lengths, max_len=ml if ml>0 else 0)
    over = err is not None
    if not over and codes is not None:
        for i, sym in enumerate(payload):
            lane = i % 8
            if sym not in codes:
                # symbol with length 0 in table: cannot encode; write single 0 bit dummy
                # record; decoder would never produce this symbol from valid table
                lw.write(lane, 0, 1)
            else:
                c, L = codes[sym]
                lw.write_rev_code(lane, c, L)
    else:
        # over-subscribed or empty: dummy payload (1 zero bit per symbol) to keep framing
        for i in range(len(payload)):
            lw.write(i % 8, 0, 1)
    return {"kraft": ks, "meta": meta, "mks": mks, "gbits": gbits, "used": used,
            "over": over, "over_err": err, "max_len": ml}

def build_block(decoded_size, lit_payload, lit_lengths, token_byte, length_bytes,
                dist_count=0, dist_payload=b"", dist_lengths=None,
                tok_mode=1, len_mode=0, dist_mode=0, lit_mode=2,
                force_gbits=None, extra_lanes=None):
    """Build single compressed block + END. Returns stream bytes + info dict.
    lit_payload: bytes for literals substream (count=len).
    lit_lengths: 256-list or None if lit_mode !=2.
    token_byte: single byte value (for REPEAT tok) or bytes (for RAW).
    length_bytes: bytes for lengths substream.
    Only literals HUFFMAN supported here (others RAW/REPEAT in byte_region).
    force_gbits: override group_bitmap for literals header (for bitmap0 test).
    """
    lit_count = len(lit_payload)
    if tok_mode == 1:
        tok_count = 1  # REPEAT single token; token_byte is int
        tok_bytes = bytes([token_byte]) if isinstance(token_byte, int) else bytes(token_byte[:1])
    elif tok_mode == 0:
        tok_bytes = bytes(token_byte) if isinstance(token_byte, (bytes, bytearray, list)) else bytes([token_byte])
        tok_count = len(tok_bytes)
    else:
        raise ValueError("tokens HUFFMAN not supported in this builder (keep REPEAT/RAW)")
    len_count = len(length_bytes)
    # byte_region in substream order 0..3
    # literals HUFFMAN -> 0 bytes; else RAW/REPEAT
    if lit_mode == 2:
        lit_br = b""
    elif lit_mode == 0:
        lit_br = bytes(lit_payload)
    elif lit_mode == 1:
        assert lit_count > 0
        lit_br = bytes([lit_payload[0]])
    else:
        raise ValueError("bad lit_mode")
    if tok_mode == 0:
        tok_br = tok_bytes
    elif tok_mode == 1:
        tok_br = tok_bytes  # 1 byte
    else:
        raise ValueError
    if len_mode == 0:
        len_br = bytes(length_bytes)
    elif len_mode == 1:
        assert len_count > 0
        len_br = bytes([length_bytes[0]])
    else:
        raise ValueError("lengths HUFFMAN not supported here")
    if dist_mode == 0:
        dist_br = bytes(dist_payload)
        assert len(dist_br) == dist_count
    elif dist_mode == 1:
        assert dist_count > 0
        dist_br = bytes([dist_payload[0]])
    else:
        raise ValueError
    byte_region = lit_br + tok_br + len_br + dist_br
    # lanes
    lw = LaneWriter()
    hinfo = None
    if lit_mode == 2:
        assert lit_lengths is not None and len(lit_lengths) == 256
        if force_gbits is None:
            hinfo = encode_huffman_substream(lw, lit_lengths, list(lit_payload))
        else:
            hinfo = encode_huffman_substream_with_bitmap(lw, lit_lengths, list(lit_payload), force_gbits)
    # extra_lanes: allow appending dummy? not needed
    lane_bytes = lw.flush()
    if lit_mode == 2:
        region, ib, isz, pay = build_bitstream_region(lane_bytes)
    else:
        region, ib, isz, pay = b"", 0, 0, 0
    bo = 9 + len(byte_region)
    fo = bo + len(region)
    flags = (lit_mode & 7) | ((tok_mode & 7) << 3) | ((len_mode & 7) << 6) | ((dist_mode & 7) << 9)
    hdr = struct.pack("<B I H H", 0x01, decoded_size, bo, fo)
    footer = struct.pack("<H H H H H", flags, tok_count if tok_mode in (0,1) else 0,
                         len_count, lit_count, dist_count)
    # tok_count for REPEAT: need actual count (1)? For REPEAT, count is token_count from footer,
    # payload 1 byte repeated count times. Our tok_count=1 above. But replay needs token_count=1.
    # Good. For RAW, count=len.
    block = hdr + byte_region + region + footer
    assert len(block) == fo + 10
    stream = block + b"\xFF"
    info = {"ds": decoded_size, "bo": bo, "fo": fo, "blen": len(block),
            "flags": flags, "tok_count": tok_count, "len_count": len_count,
            "lit_count": lit_count, "dist_count": dist_count,
            "byte_region_len": len(byte_region), "region_len": len(region),
            "ib": ib, "isz": isz, "pay": pay, "lane_lens": [len(b) for b in lane_bytes],
            "hinfo": hinfo}
    return stream, info

def hexdump(b, n=256):
    h = b[:n].hex()
    return " ".join(h[i:i+2] for i in range(0, len(h), 2))

if __name__ == "__main__":
    print("import me")
