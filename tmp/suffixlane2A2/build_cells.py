#!/usr/bin/env python3
"""suffixlane2A2 cell builder — 3 cells ONLY. RAW modes, minimal 8-lane bitstream for suffix.
Spec: Part A S2/S3/S4 (allowed). No other inputs.
Cells: d17, d103-after103, d1000. All sval!=0.
"""
import struct, os, hashlib

OUT = os.path.dirname(os.path.abspath(__file__))

def enc_distance(d):
    v = d + 7
    import math
    sb = v.bit_length() - 1 - 3  # floor(log2(v))-3
    low3 = v & 7
    suffix = (v >> 3) & ((1 << sb) - 1) if sb > 0 else 0
    sym = (sb << 3) | low3
    # verify
    rec = (8 << sb) + low3 + 8 * suffix - 7 if sb >= 0 else None
    assert rec == d, f"d={d} rec={rec} sb={sb} low3={low3} suf={suffix}"
    return sb, low3, suffix, sym

def rev_bits(x, n):
    r = 0
    for i in range(n):
        if (x >> i) & 1:
            r |= 1 << (n - 1 - i)
    return r

def build_cell(name, n_lits, d, L):
    sb, low3, suffix, sym = enc_distance(d)
    assert suffix != 0, f"{name} sval==0"
    lit_run = n_lits - 1
    # token
    if lit_run < 3:
        lit_short = lit_run
        len_bytes = bytearray()
    else:
        lit_short = 3
        extra = lit_run - 3
        len_bytes = bytearray()
        if extra < 255:
            len_bytes.append(extra)
        else:
            len_bytes.append(0xFF)
            len_bytes += struct.pack('<I', extra)
    mcode = L - 2
    assert 0 <= mcode <= 30, f"L={L} needs escape, keep simple"
    len_short = mcode
    token = (lit_short << 6) | (1 << 5) | len_short
    lits = bytes((i % 256 for i in range(n_lits)))
    toks = bytes([token])
    dists = bytes([sym])
    # counts
    literal_count = n_lits
    token_count = 1
    length_count = len(len_bytes)
    distance_count = 1
    decoded_size = n_lits + L
    byte_region = lits + toks + bytes(len_bytes) + dists
    bitstream_offset = 9 + len(byte_region)
    # bitstream: lane0 1 byte = suffix (LSB-first, pad zero), index 01 00 00 08
    assert sb <= 8 and suffix < 256
    lane0 = bytes([suffix & 0xFF])
    index = bytes([0x01, 0x00, 0x00, 0x08])
    bitstream = lane0 + index
    assert len(bitstream) == 5
    footer_offset = bitstream_offset + len(bitstream)
    flags = 0  # all RAW
    footer = struct.pack('<HHHHH', flags, token_count, length_count, literal_count, distance_count)
    blk = struct.pack('<B', 0x01) + struct.pack('<I', decoded_size) + struct.pack('<H', bitstream_offset) + struct.pack('<H', footer_offset) + byte_region + bitstream + footer
    assert len(blk) == footer_offset + 10
    stream = blk + bytes([0xFF])
    # constraints
    assert footer_offset < decoded_size, f"C6 fail {footer_offset} < {decoded_size}"
    assert footer_offset + 10 < len(stream), "C7 fail"
    # expected exact output
    out = bytearray(lits)
    # match copy byte-by-byte forward from distance d
    pos = len(out)
    for k in range(L):
        out.append(out[pos + k - d])
    assert len(out) == decoded_size
    # naiveB: d-1
    d_b = d - 1
    out_b = bytearray(lits)
    pos_b = len(out_b)
    for k in range(L):
        out_b.append(out_b[pos_b + k - d_b])
    # naiveC: MSB-first (reversed suffix)
    suf_rev = rev_bits(suffix, sb) if sb > 0 else 0
    d_c = (8 << sb) + low3 + 8 * suf_rev - 7
    out_c = None
    if 1 <= d_c <= n_lits:
        out_c = bytearray(lits)
        for k in range(L):
            out_c.append(out_c[pos + k - d_c])
    # naiveA: d+7 (missing bias) -> reject since > written
    d_a = d + 7
    return {
        'name': name, 'n_lits': n_lits, 'd': d, 'L': L,
        'sb': sb, 'low3': low3, 'suffix': suffix, 'sym': sym,
        'token': token, 'lit_run': lit_run, 'len_bytes': bytes(len_bytes),
        'decoded_size': decoded_size, 'bitstream_offset': bitstream_offset,
        'footer_offset': footer_offset, 'blk_len': len(blk), 'stream_len': len(stream),
        'stream': stream, 'expected': bytes(out),
        'd_a': d_a, 'd_b': d_b, 'expected_b': bytes(out_b),
        'suf_rev': suf_rev, 'd_c': d_c, 'expected_c': bytes(out_c) if out_c else None,
    }

cells = [
    build_cell('d17', 17, 17, 20),
    build_cell('d103-after103', 103, 103, 20),
    build_cell('d1000', 1000, 1000, 32),
]

for c in cells:
    p = os.path.join(OUT, f"cell-{c['name']}.bin")
    open(p, 'wb').write(c['stream'])
    pe = os.path.join(OUT, f"cell-{c['name']}.expected.bin")
    open(pe, 'wb').write(c['expected'])
    peb = os.path.join(OUT, f"cell-{c['name']}.naiveB_dminus1.bin")
    open(peb, 'wb').write(c['expected_b'])
    if c['expected_c']:
        pec = os.path.join(OUT, f"cell-{c['name']}.naiveC_msbfirst.bin")
        open(pec, 'wb').write(c['expected_c'])
    print(f"CELL {c['name']}: n_lits={c['n_lits']} d={c['d']} L={c['L']} "
          f"sb={c['sb']} low3={c['low3']} sval={c['suffix']} sym=0x{c['sym']:02x} "
          f"token=0x{c['token']:02x} lit_run={c['lit_run']} len_bytes={c['len_bytes'].hex()} "
          f"decoded={c['decoded_size']} bsoff={c['bitstream_offset']} ftoff={c['footer_offset']} "
          f"blk={c['blk_len']} stream={c['stream_len']} sha={hashlib.sha256(c['stream']).hexdigest()[:16]} "
          f"dA(reject)={c['d_a']} dB={c['d_b']} suf_rev={c['suf_rev']} dC={c['d_c']}")
print("built 3 cells ONLY")
