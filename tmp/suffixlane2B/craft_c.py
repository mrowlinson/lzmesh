#!/usr/bin/env python3
"""suffixlane2B (c) HUFFMAN distances crafter."""
import struct, hashlib, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
H = os.path.join(D, "dec_harness")
def dist_sym(d):
    v = d + 7
    sb = v.bit_length() - 1 - 3
    low3 = v & 7
    sym = (sb << 3) | low3
    suf = (v >> 3) & ((1 << sb) - 1) if sb > 0 else 0
    return sym, sb, low3, suf
def prefix_pattern(n):
    b = bytearray(n)
    for i in range(min(n, 32)):
        b[i] = i
    for i in range(32, n):
        b[i] = 0x41
    return bytes(b)
class LaneWriter:
    def __init__(self):
        self.bits = [ [] for _ in range(8) ]  # list of 0/1 per lane
    def put(self, lane, val, nbits):
        for i in range(nbits):
            self.bits[lane].append((val >> i) & 1)
    def bytes(self):
        out = []
        for lane in range(8):
            b = self.bits[lane]
            nbytes = (len(b) + 7) // 8
            arr = bytearray(nbytes)
            for i, bit in enumerate(b):
                if bit:
                    arr[i // 8] |= (1 << (i % 8))
            out.append(bytes(arr))
        return out
def build_huff_dist_bitstream(dist_syms, suffixes, suffix_bits_list):
    # dist_syms: list of symbols (len = count). suffixes: list of suf vals. sb list.
    # table: single group containing all symbols? For count1, group of that symbol, 2 syms (first+last).
    # For generality, assume all syms in same group (true for our 6 cells count1).
    assert len(dist_syms) >= 1
    g = dist_syms[0] // 8
    for s in dist_syms:
        assert s // 8 == g, "multi-group not impl"
    a = g * 8
    b = g * 8 + 7
    # main lengths: a->1, b->1, middle 0
    main_lens = {}
    main_lens[a] = 1
    main_lens[b] = 1
    # meta lengths: 0->1,1->1, rest 0
    meta_lens = [1, 1] + [0] * 9
    # meta codes: 0->0,1->1 (1 bit, reverse same)
    # packed values: for group g, symbols a..b in order: 1 if sym in {a,b} else 0
    packed = []
    for s in range(a, b + 1):
        packed.append(1 if s in (a, b) else 0)
    assert len(packed) == 8
    # main codes: a->0, b->1
    def main_code(sym):
        if sym == a: return (0, 1)
        if sym == b: return (1, 1)
        raise AssertionError(f"sym {sym} not in table")
    lw = LaneWriter()
    # header lane0: meta 11x3 bits
    for v in meta_lens:
        lw.put(0, v, 3)
    # bitmap 32 bits
    bitmap = 1 << g
    lw.put(0, bitmap, 32)
    # packed round-robin
    for i, v in enumerate(packed):
        # meta code: v==0 ->0 (1b), v==1->1 (1b)
        lw.put(i % 8, 1 if v == 1 else 0, 1)
    # main symbols round-robin
    for i, s in enumerate(dist_syms):
        code, n = main_code(s)
        lw.put(i % 8, code, n)
    # suffix round-robin
    for i, (suf, sb) in enumerate(zip(suffixes, suffix_bits_list)):
        if sb:
            lw.put(i % 8, suf, sb)
    lane_bytes = lw.bytes()
    lens = [len(x) for x in lane_bytes]
    mx = max(lens)
    ib = mx.bit_length()
    if ib < 1: ib = 1
    while any(L >= (1 << ib) for L in lens[:7]):
        ib += 1
    assert 1 <= ib <= 23
    idx_size = max(4, (7 * ib + 12) // 8)
    payload = b"".join(lane_bytes)
    payload_size = len(payload)
    # index pack L0..L6
    acc = 0
    for i in range(7):
        acc |= (lens[i] & ((1 << ib) - 1)) << (i * ib)
    idx = bytearray(idx_size)
    for i in range(idx_size):
        idx[i] = (acc >> (i * 8)) & 0xFF
    idx[-1] |= (ib << 3) & 0xFF
    assert (idx[-1] >> 3) == ib
    # verify lane7 implicit
    s07 = sum(lens[:7])
    assert s07 <= payload_size
    assert payload_size - s07 == lens[7]
    return bytes(payload + bytes(idx)), {"lens": lens, "ib": ib, "idx_size": idx_size, "group": g, "a": a, "b": b}
def comp_block_huff(decoded_size, tok, lit, lenb, dist_count, bitstream, flags):
    byte_region = lit + tok + lenb  # no dist sym bytes (HUFFMAN)
    boff = 9 + len(byte_region)
    foff = boff + len(bitstream)
    hdr = struct.pack("<BIHH", 0x01, decoded_size, boff, foff)
    tc, lc, lic, dc = len(tok), len(lenb), len(lit), dist_count
    footer = struct.pack("<HHHHH", flags, tc, lc, lic, dc)
    return hdr + byte_region + bitstream + footer
def raw_block(data: bytes):
    return struct.pack("<BI", 0x00, len(data)) + data
def run_cell(name, stream, expected):
    sp = os.path.join(D, name + ".lz")
    ep = os.path.join(D, name + ".expected")
    op = os.path.join(D, name + ".out")
    open(sp, "wb").write(stream)
    open(ep, "wb").write(expected)
    cap = len(expected)
    r = subprocess.run([H, sp, str(cap), op], capture_output=True, text=True)
    out = (r.stdout or "") + (r.stderr or "")
    ret = None
    for tok in out.split():
        if tok.startswith("ret="):
            ret = int(tok[4:])
    got = open(op, "rb").read() if os.path.exists(op) else b""
    sha_got = hashlib.sha256(got).hexdigest()
    sha_exp = hashlib.sha256(expected).hexdigest()
    exact = (got == expected) and (ret == len(expected))
    verdict = "ACCEPT-EXACT" if exact else ("ACCEPT-OTHER" if ret not in (0, None) else "REJECT")
    line = f"{name}: verdict={verdict} ret={ret} cap={cap} srclen={len(stream)} gotlen={len(got)} explen={len(expected)} sha_got={sha_got[:16]} sha_exp={sha_exp[:16]}"
    print(line, flush=True)
    return line, verdict, ret
if __name__ == "__main__":
    cells = []
    # 6 cells: D, suffix0 vs 1
    for d in (8192, 65536, 1048576, 8193, 65537, 1048577):
        sym, sb, low3, suf = dist_sym(d)
        pre = prefix_pattern(d)
        bs, info = build_huff_dist_bitstream([sym], [suf], [sb])
        flags = 0x0400  # dist HUFFMAN
        tok = bytes([0x3F])  # lit0 new1 esc31
        lenb = bytes([31])  # mc62
        blk = comp_block_huff(64, tok, b"", lenb, 1, bs, flags)
        stream = raw_block(pre) + blk + bytes([0xFF])
        exp = pre + pre[0:64]
        name = f"c_huff_d{d}"
        ln, verdict, ret = run_cell(name, stream, exp)
        cells.append(ln + f" sym=0x{sym:02x} g={info['group']} sb={sb} suf={suf} lanes={info['lens']} ib={info['ib']}")
    open(os.path.join(D, "raw_c.log"), "a").write("\n".join(cells) + "\n")
