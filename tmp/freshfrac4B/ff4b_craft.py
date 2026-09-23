#!/usr/bin/env python3
"""ff4b_craft: hand-crafted blocks for decoder policy tests (task a).
From 02 S2/S3 windows. Terse.
"""
import struct

def dsym_for_d(d):
    v = d + 7
    sb = v.bit_length() - 1 - 3  # floor(log2(v))-3
    low3 = v & 7
    # suffix = (v>>3) - 2^sb
    vv = v >> 3
    suf = vv - (1 << sb) if sb >= 0 else 0
    dsym = ((sb & 31) << 3) | low3
    return {"sb": sb, "low3": low3, "suf": suf, "dsym": dsym, "v": v}

def build_region_single_suffix(sb, suf):
    """Returns region bytes for single distance suffix (lane0 only)."""
    if sb == 0:
        # no bits needed; empty region? But need index? If no suffix bits and no Huffman, region may be empty.
        # For sb==0 single dist, suffix 0 bits, no lane data needed. Return empty.
        return b""
    n = (sb + 7)//8  # lane0 bytes
    # pack suf LSB-first into n bytes
    payload = bytes([(suf >> (8*i)) & 0xFF for i in range(n)])
    ib = n.bit_length()  # floor(log2(n))+1
    if ib < 1: ib = 1
    if ib > 23: raise ValueError("ib too large")
    index_size = max(4, (7*ib + 12)//8)
    # fields f0=n, f1..f6=0
    idx_low = n  # only f0
    idx = bytearray(index_size)
    for i in range(index_size):
        idx[i] = (idx_low >> (8*i)) & 0xFF
    # OR ib into top 5 bits of last byte
    # check no overlap
    if (idx[-1] & 0xF8) != 0:
        # fields extend into top bits; need larger index? Shouldn't happen for small ib.
        raise ValueError(f"index overlap ib={ib} n={n} idx={idx.hex()}")
    idx[-1] |= (ib << 3)
    # sanity: last>>3 == ib
    assert (idx[-1] >> 3) == ib
    return bytes(payload) + bytes(idx)

def build_compressed_block_test_match(L, d, trailing_ml=50):
    """2-token block: t0=test L/d (lit0 new), t1=rep1 lit0 len-esc trailing.
    Returns (block_bytes, expected_block_output, info).
    P = 0xA0.. distinct L bytes. Trailing = last_byte * trailing_ml.
    """
    assert 2 <= L <= 32, "L range for single-byte len (no esc)"
    assert trailing_ml >= 9 and trailing_ml - 9 < 255 and trailing_ml - 9 != 255, "single-byte extra"
    # P
    P = bytes([0xA0 + i for i in range(L)])
    last = P[-1]
    # t0
    mc0 = L - 2
    assert 0 <= mc0 <= 30
    t0 = (0 << 6) | (1 << 5) | mc0
    # t1 rep1 lit0 escape
    t1 = (0 << 6) | (0 << 5) | (1 << 3) | 7
    extra = trailing_ml - 9  # since esc 7 + extra = mc, ml=mc+2 => ml=9+extra
    assert 0 <= extra <= 254
    # distance
    di = dsym_for_d(d)
    dsym = di["dsym"]; sb = di["sb"]; suf = di["suf"]
    # substreams
    toks = bytes([t0, t1])
    lenb = bytes([extra])
    dists = bytes([dsym])
    lits = b""
    tc, lc, litc, dc = 2, 1, 0, 1
    # modes all RAW
    flags = 0x0000
    # byte region: lit(0) + tok(2) + len(1) + dist(1)
    bytereg = toks + lenb + dists
    assert len(bytereg) == 4
    bo = 9 + len(bytereg)
    region = build_region_single_suffix(sb, suf)
    fo = bo + len(region)
    ds = L + trailing_ml
    # checks C6, etc.
    assert fo < ds, f"C6 fail fo={fo} ds={ds}"
    # header
    hdr = struct.pack("<B I H H", 0x01, ds, bo, fo)
    # footer: flags, tc, lc, litc, dc
    ftr = struct.pack("<H H H H H", flags, tc, lc, litc, dc)
    block = hdr + bytereg + region + ftr
    assert len(block) == fo + 10
    # expected output
    blk_out = P + bytes([last])*trailing_ml
    assert len(blk_out) == ds
    info = {"t0": t0, "t1": t1, "extra": extra, "dsym": dsym, "sb": sb, "suf": suf,
            "bo": bo, "fo": fo, "ds": ds, "region": region.hex(), "bytereg": bytereg.hex(),
            "P": P.hex()}
    return (block, blk_out, info)

def build_raw_block(data):
    ds = len(data)
    assert ds != 0
    hdr = struct.pack("<B I", 0x00, ds)
    return hdr + data

def build_stream_for_decoder_test(L, d, trailing_ml=50):
    """Raw(d) + comp(L/d + trailing) + FF. Returns (stream, expected_out, info)."""
    P = bytes([0xA0 + i for i in range(L)])
    raw_data = P + bytes([0xCC])*(d - L)
    assert len(raw_data) == d
    raw_blk = build_raw_block(raw_data)
    comp_blk, comp_out, cinfo = build_compressed_block_test_match(L, d, trailing_ml)
    stream = raw_blk + comp_blk + bytes([0xFF])
    expected = raw_data + comp_out
    info = {"L": L, "d": d, "trailing": trailing_ml, "raw_len": d, "comp_len": len(comp_blk),
            "stream_len": len(stream), "expected_len": len(expected), "cinfo": cinfo}
    return (stream, expected, info)

if __name__ == "__main__":
    import sys
    # smoke: L3/d4096
    for L, d in [(3, 4096), (4, 65536), (5, 1048576)]:
        s, e, info = build_stream_for_decoder_test(L, d, 50)
        print(f"L{L}/d{d}: stream={len(s)} exp={len(e)} cinfo={info['cinfo']}")
