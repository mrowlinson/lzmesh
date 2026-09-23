#!/usr/bin/env python3
"""ff2huff.py — Huffman/lane decoder from allowed spec S3.3-S3.8 (own code).
Hypothesis flag: LENPACK_JOIN (True: step10 lane idx continues after step7).
"""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/freshfrac2")
from ff2parse import lane_geometry

LENPACK_JOIN = False  # payload lane-phase joins length-pack sequence if True

def reverse_bits(c, L):
    r = 0
    for i in range(L):
        r |= ((c >> i) & 1) << (L - 1 - i)
    return r

def build_table(lengths):
    """lengths: list per symbol. returns (table list of (sym, length), max_len).
    S3.7.b/d. Raises on Kraft violation."""
    mx = max(lengths)
    if mx == 0: raise ValueError("empty table")
    if mx > 10: raise ValueError(f"maxlen {mx} > 10")
    kraft = sum(1 << (10 - L) for L in lengths if L)
    if kraft != 1024: raise ValueError(f"kraft {kraft} != 1024")
    cnt = [0] * (mx + 1)
    for L in lengths:
        if L: cnt[L] += 1
    first = {}
    code = 0
    for ln in range(1, mx + 1):
        code = (code + cnt[ln - 1]) << 1
        first[ln] = code
    nxt = dict(first)
    table = [None] * (1 << mx)
    for sym, L in enumerate(lengths):
        if not L: continue
        idx = reverse_bits(nxt[L], L); nxt[L] += 1
        st = 1 << L
        v = (sym, L)
        i = idx
        while i < len(table):
            table[i] = v
            i += st
    return table, mx

class Lanes:
    def __init__(self, geo):
        self.g = geo
        self.reg = geo["reg"]
        self.pos = [0] * 8  # bit positions per lane
        self.paybits = geo["pay"] * 8

    def _bit(self, absbyte, absbit):
        if absbyte >= len(self.reg): return 0
        return (self.reg[absbyte] >> absbit) & 1

    def read(self, lane, n):
        # consumed bits must lie within payload (S3.4.b); peek may not.
        if n == 0: return 0
        base = self.g["starts"][lane]
        p = self.pos[lane]
        if (base * 8 + p + n) > self.paybits:
            raise ValueError(f"lane{lane} consume overrun @{p}+{n}")
        v = 0
        for i in range(n):
            q = p + i
            v |= self._bit(base + q // 8, q % 8) << i
        self.pos[lane] = p + n
        return v

    def sym(self, lane, table, mx):
        # peek mx bits (may look past lane end into following bytes, like the
        # real 8-byte refill); only the consumed code length must be in-lane.
        base = self.g["starts"][lane]; llen = self.g["lens"][lane]
        p = self.pos[lane]
        idx = 0
        for i in range(mx):
            q = p + i
            idx |= self._bit(base + q // 8, q % 8) << i
        e = table[idx]
        if e is None: raise ValueError(f"hole @lane{lane} idx{idx}")
        if p + e[1] > llen * 8:
            raise ValueError(f"lane{lane} consume overrun @{p}+{e[1]}")
        self.pos[lane] = p + e[1]
        return e[0]

def decode_huffman_stream(lanes, count):
    """one HUFFMAN substream: header (lane0) + lengths + count symbols."""
    meta = [lanes.read(0, 3) for _ in range(11)]
    mt, mmx = build_table(meta)
    bitmap = lanes.read(0, 32)
    if bitmap == 0: raise ValueError("group_bitmap 0")
    used = 8 * bin(bitmap).count("1")
    lens_seq = [lanes.sym(i % 8, mt, mmx) for i in range(used)]
    lengths = [0] * 256
    k = 0
    for g in range(32):
        if (bitmap >> g) & 1:
            for j in range(8):
                lengths[8 * g + j] = lens_seq[k]; k += 1
    t, mx = build_table(lengths)
    off = used if LENPACK_JOIN else 0
    return [lanes.sym((off + i) % 8, t, mx) for i in range(count)]

def decode_dist_suffixes(lanes, syms):
    out = []
    for i, s in enumerate(syms):
        sb = (s >> 3) & 0x1F
        out.append(lanes.read(i % 8, sb))
    return out
