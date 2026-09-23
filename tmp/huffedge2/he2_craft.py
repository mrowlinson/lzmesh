#!/usr/bin/env python3
"""huffedge2 crafter — build LZMESH compressed blocks with custom Huffman tables.
Spec basis: S1-S5 (lines 1-1001), S3.3/S3.4/S3.5/S3.6/S3.7/S3.8/S3.9/S3.10/S3.11.
Single-HUFFMAN-substream blocks only (isolate lengths OR distances).
"""
import struct, subprocess, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
HE2 = os.path.join(HERE, "he2_decode")

def reverse_bits(v, L):
    r = 0
    for i in range(L):
        r = (r << 1) | ((v >> i) & 1)
    return r

def canonical_codes(lengths):
    """lengths: list indexed by symbol. Returns dict sym->(code,L), max_len. count[0]:=0."""
    max_len = max(lengths) if lengths else 0
    count = [0]*(max_len+1)
    for L in lengths:
        if L: count[L]+=1
    code = 0
    first = {}
    for ln in range(1, max_len+1):
        prev = count[ln-1] if ln-1 < len(count) else 0
        if ln == 1: prev = 0  # count[0] defined 0, unused excluded
        code = (code + prev) << 1
        first[ln] = code
    nxt = dict(first)
    out = {}
    for sym in sorted(range(len(lengths))):
        L = lengths[sym]
        if L:
            out[sym] = (nxt[L], L)
            nxt[L]+=1
    return out, max_len

def kraft10(lengths):
    return sum(1 << (10-L) for L in lengths if L)

def kraftM(lengths):
    m = max(lengths) if any(lengths) else 0
    if m == 0: return 0
    return sum(1 << (m-L) for L in lengths if L), 1 << m

class LaneWriter:
    def __init__(self): self.bits = []  # list of 0/1, index=bit position
    def write(self, val, n):
        for i in range(n):
            self.bits.append((val >> i) & 1)
    def write_rev(self, code, L):
        self.write(reverse_bits(code, L), L)
    def nbits(self): return len(self.bits)
    def nbytes(self): return (len(self.bits)+7)//8
    def flush(self):
        nb = self.nbytes()
        out = bytearray(nb)
        for i,b in enumerate(self.bits):
            if b: out[i//8] |= (1 << (i%8))
        return bytes(out)  # zero-padded

def build_bitstream(meta_lengths, group_bitmap, packed, main_lengths, symbols):
    """Returns bitstream bytes. packed/symbols encoded round-robin from lane0.
    meta_lengths: 11 entries 0..7. main_lengths: 256 entries 0..10.
    For Kraft-invalid tables, symbol bits written as zeros (decoder rejects at build)."""
    lanes = [LaneWriter() for _ in range(8)]
    # header to lane0: 11x3 then 32 bitmap, LSB-first
    for m in meta_lengths:
        lanes[0].write(m & 7, 3)
    lanes[0].write(group_bitmap & 0xFFFFFFFF, 32)
    # meta codes
    mcodes, mmax = canonical_codes(meta_lengths)
    # main codes
    maincodes, mainmax = canonical_codes(main_lengths)
    # packed round-robin
    for i, v in enumerate(packed):
        lane = i % 8
        if v in mcodes:
            c,L = mcodes[v]
            lanes[lane].write_rev(c, L)
        else:
            # unassigned meta symbol — write single 0 (invalid stream; decoder will fail)
            lanes[lane].write(0, 1)
    # main symbols round-robin
    for i, s in enumerate(symbols):
        lane = i % 8
        if s in maincodes:
            c,L = maincodes[s]
            # guard overflow codes (over-subscribed): mask to L bits
            lanes[lane].write_rev(c & ((1<<L)-1), L)
        else:
            lanes[lane].write(0, 1)
    # flush
    lane_bytes = [lw.flush() for lw in lanes]
    lens = [len(b) for b in lane_bytes]
    maxb = max(lens)
    assert maxb > 0
    import math
    index_bits = math.floor(math.log2(maxb)) + 1
    assert 1 <= index_bits <= 23
    region_payload = b"".join(lane_bytes)
    payload_size = len(region_payload)
    index_size = max(4, (7*index_bits+12)//8)
    # pack 7 fields LSB-first contiguous
    total_bits = index_size*8
    acc = 0
    for i in range(7):
        acc |= (lens[i] & ((1<<index_bits)-1)) << (i*index_bits)
    # ensure top-5-bits room: index_size guarantees >=5 spare bits
    idx = bytearray(index_size)
    for i in range(index_size):
        idx[i] = (acc >> (8*i)) & 0xFF
    # OR index_bits into top 5 bits of final byte
    idx[-1] |= (index_bits & 0x1F) << 3
    return bytes(region_payload) + bytes(idx), {
        "lane_lens": lens, "lane_bits": [lw.nbits() for lw in lanes],
        "index_bits": index_bits, "index_size": index_size,
        "payload_size": payload_size, "mmax": mmax, "mainmax": mainmax,
    }

def build_block(decoded_size, byte_region, bitstream, flags, tok_c, len_c, lit_c, dist_c):
    bitstream_offset = 9 + len(byte_region)
    footer_offset = bitstream_offset + len(bitstream)
    hdr = struct.pack("<B I H H", 0x01, decoded_size, bitstream_offset, footer_offset)
    footer = struct.pack("<H H H H H", flags, tok_c, len_c, lit_c, dist_c)
    blk = hdr + byte_region + bitstream + footer
    assert len(blk) == footer_offset + 10
    return blk, {"bitstream_offset": bitstream_offset, "footer_offset": footer_offset,
                 "blklen": len(blk)}

def walk_clean(stream):
    """Returns (ok, info). Single/multi-block walk per S2.8."""
    pos = 0; blocks = []
    n = len(stream)
    while True:
        if pos >= n: return False, {"err": "ran off end", "blocks": blocks}
        tag = stream[pos]
        if tag == 0xFF:
            ok = (pos == n-1)
            return ok, {"blocks": blocks, "term_pos": pos, "total": n,
                        "trailing": n-1-pos}
        elif tag == 0x00:
            if pos+5 > n: return False, {"err": "raw hdr trunc"}
            (ds,) = struct.unpack_from("<I", stream, pos+1)
            blocks.append(("raw", pos, ds, 5+ds))
            pos += 5+ds
        elif tag == 0x01:
            if pos+9 > n: return False, {"err": "comp hdr trunc"}
            ds, b_off, f_off = struct.unpack_from("<I H H", stream, pos+1)
            blocks.append(("comp", pos, ds, f_off+10, b_off, f_off))
            pos += f_off+10
        else:
            return False, {"err": f"bad tag {tag:#x} at {pos}"}

def run_decoder(path, dstcap=256, algo=0xE05):
    env = dict(os.environ)
    p = subprocess.run([HE2, path, str(dstcap), str(algo)],
                       capture_output=True, text=True, env=env)
    return p.stdout + p.stderr

def expected_all41(n):
    return bytes([0x41])*n

if __name__ == "__main__":
    print("import me; no direct run")
