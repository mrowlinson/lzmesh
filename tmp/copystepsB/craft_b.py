#!/usr/bin/env python3
"""craft_b.py — copysteps-B stream crafter (local, from allowed spec Part A only).
Builds: raw(N) + compressed(1 token L,d) + FF.
Writes .bin files, no decoding here. Decoder = Apple via mesh_b_probe.
"""
import struct, os, sys

OUT = os.path.dirname(os.path.abspath(__file__))

def u16le(v): return struct.pack('<H', v)
def u32le(v): return struct.pack('<I', v)

def dist_encode(d):
    """S3.11.a inverse. Returns (symbol, suffix_bits, suffix_val)."""
    assert d >= 1
    v = d + 7
    sb = v.bit_length() - 1 - 3  # floor(log2(v))-3
    assert sb >= 0
    low3 = v & 7
    sym = (sb << 3) | low3
    assert 0 <= sym <= 255
    if sb == 0:
        suf = 0
    else:
        suf = (v >> 3) & ((1 << sb) - 1)
    # verify forward S3.11: distance = (8<<sb)+low3+8*suf-7
    chk = (8 << sb) + low3 + 8 * suf - 7
    assert chk == d, f"d={d} v={v} sb={sb} low3={low3} suf={suf} chk={chk}"
    return sym, sb, suf

def token_newdist(lit_run, L):
    """token byte for new_dist=1, lit_short direct (0..2) or escape needed.
    For our grid lit_run=0, L=32 => match_code 30, no escape."""
    mc = L - 2
    assert mc >= 0
    if lit_run <= 2:
        lit_short = lit_run
        need_lit_escape = False
    elif lit_run == 3:
        # ambiguous: 3 is escape, would need length_bytes even for value 3
        lit_short = 3
        need_lit_escape = True
    else:
        lit_short = 3
        need_lit_escape = True
    if mc <= 30:
        len_short = mc
        need_len_escape = False
    else:
        len_short = 31
        need_len_escape = True
    tok = (lit_short << 6) | (1 << 5) | len_short
    return tok, need_lit_escape, need_len_escape

def build_block_match32(d, L=32):
    """Single-match compressed block: lit0, tok1, len0, dist1. decoded_size=L.
    Returns block bytes. L must satisfy C6 (L > footer_offset)."""
    assert L > 16, f"L={L} fails C6 with suffix bitstream"
    tok, ne1, ne2 = token_newdist(0, L)
    assert not ne1 and not ne2, "grid L must avoid escapes"
    sym, sb, suf = dist_encode(d)
    byte_region = bytes([tok, sym])
    assert len(byte_region) == 2
    if sb == 0:
        bitstream = b''
        bit_off = 9 + len(byte_region)
        foot_off = bit_off
    else:
        # minimal 1-byte lane0 + 4-byte index, index_bits=1
        payload = bytes([suf & 0xFF])
        # index: lane0 len=1, lanes1-6 len=0, index_bits=1 in top5 of last byte
        index = bytes([0x01, 0x00, 0x00, 0x08])
        bitstream = payload + index
        assert len(bitstream) == 5
        bit_off = 9 + len(byte_region)
        foot_off = bit_off + len(bitstream)
    # C6 check
    assert foot_off < L, f"C6 fail foot={foot_off} L={L}"
    hdr = bytes([0x01]) + u32le(L) + u16le(bit_off) + u16le(foot_off)
    footer = u16le(0) + u16le(1) + u16le(0) + u16le(0) + u16le(1)
    blk = hdr + byte_region + bitstream + footer
    assert len(blk) == foot_off + 10
    return blk, {"tok": tok, "sym": sym, "sb": sb, "suf": suf,
                 "bit_off": bit_off, "foot_off": foot_off, "L": L, "d": d}

def build_raw(data: bytes):
    assert 1 <= len(data) <= 0x7fffffff
    return bytes([0x00]) + u32le(len(data)) + data

def build_stream(raw_data: bytes, d, L=32):
    blk, meta = build_block_match32(d, L)
    s = build_raw(raw_data) + blk + bytes([0xFF])
    return s, meta

def memmove_match(prefix: bytes, d, L):
    """byte-by-byte forward copy (S4.4.a ground truth). prefix = bytes written so far.
    Returns L match bytes."""
    buf = bytearray(prefix)
    dst_start = len(buf)
    for i in range(L):
        src_idx = dst_start - d + i  # forward, overlapping reads see prior writes
        # C13: src must be >=0
        assert src_idx >= 0, f"src before start d={d} i={i}"
        # src_idx < dst_start+i always (since d>=1), and buf has dst_start+i bytes by now?
        # extend buf as we go
        b = buf[src_idx]
        buf.append(b)
    return bytes(buf[dst_start:])

if __name__ == "__main__":
    # smoke: print dist table 1..40
    for d in range(1, 41):
        sym, sb, suf = dist_encode(d)
        print(f"d={d:2d} sym=0x{sym:02x} sb={sb} suf={suf}");
