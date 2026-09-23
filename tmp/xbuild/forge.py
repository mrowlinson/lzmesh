#!/usr/bin/env python3
"""forge.py — own LZMESH vector forger, derived from 02 Part A (S2/S3/S4).
Builds decode-probe vectors for xbuild cells (a),(b),(d),(e) + expected outputs.
Writes vec/*.bin + vec/*.expected + vec/MANIFEST.txt. No sibling reads, no Apple bytes.
"""
import hashlib
import os
import struct
import sys

XB = os.path.dirname(os.path.abspath(__file__))
VEC = os.path.join(XB, "vec")
os.makedirs(VEC, exist_ok=True)


def rev_bits(c, ln):
    r = 0
    for _ in range(ln):
        r = (r << 1) | (c & 1)
        c >>= 1
    return r


def canon_codes(lengths):
    """lengths: list indexed by symbol. Returns {sym: (code, len)} canonical MSB-first."""
    maxl = max(lengths)
    count = [0] * (maxl + 1)
    for L in lengths:
        if L:
            count[L] += 1
    code = 0
    first = {}
    for ln in range(1, maxl + 1):
        code = (code + count[ln - 1]) << 1
        first[ln] = code
    nxt = dict(first)
    out = {}
    for sym, L in enumerate(lengths):
        if L:
            out[sym] = (nxt[L], L)
            nxt[L] += 1
    return out


def bits_of_val(v, n):
    return [(v >> i) & 1 for i in range(n)]  # LSB-first


class LaneWriter:
    def __init__(self):
        self.lanes = [[] for _ in range(8)]

    def put_lane0(self, bits):
        self.lanes[0].extend(bits)

    def put_rr(self, seq_of_bitlists, start=0):
        """seq j -> lane (start+j)%8"""
        for j, bl in enumerate(seq_of_bitlists):
            self.lanes[(start + j) % 8].extend(bl)

    def build(self):
        lane_bytes = []
        for b in self.lanes:
            nby = (len(b) + 7) // 8
            v = 0
            for i, bit in enumerate(b):
                v |= bit << i
            lane_bytes.append(v.to_bytes(nby, "little"))
        maxlane = max(len(x) for x in lane_bytes)
        ib = maxlane.bit_length() if maxlane else 1
        if ib < 1:
            ib = 1
        isz = max(4, (7 * ib + 12) // 8)
        idxv = 0
        for i in range(7):
            idxv |= len(lane_bytes[i]) << (i * ib)
        idx = bytearray(idxv.to_bytes(isz, "little"))
        assert idxv < (1 << (7 * ib)), "index overflow"
        # top 5 bits of final byte must be free for ib
        assert 7 * ib <= isz * 8 - 5, f"no spare bits ib={ib} isz={isz}"
        idx[-1] |= ib << 3
        payload = b"".join(lane_bytes)
        return bytes(payload + bytes(idx)), ib, [len(x) for x in lane_bytes]


def huffman_header(lw, main_lengths, group_order_syms):
    """Writes one HUFFMAN substream header + packed lengths into LaneWriter.
    main_lengths: 256-list. Returns nothing. Caller writes data symbols after."""
    # group bitmap
    gb = 0
    for g in range(32):
        if any(main_lengths[8 * g + k] for k in range(8)):
            gb |= 1 << g
    # meta lengths: distinct values used? encoder rule: lengths of meta alphabet 0..10.
    # Caller supplies full meta length list via convention: derive minimal valid:
    # collect used values, assign canonical-ish small lengths. Here: explicit map below.
    raise NotImplementedError


def write_huffman_substream(main_lengths, meta_lengths, data_syms):
    """Full HUFFMAN substream bits. Returns (region_bytes, ib, lanelens)."""
    lw = LaneWriter()
    # 1. meta lengths 11x3 bits lane0
    mb = []
    for L in meta_lengths:
        mb.extend(bits_of_val(L, 3))
    lw.put_lane0(mb)
    # 2. group bitmap 32 bits lane0
    gb = 0
    for g in range(32):
        if any(main_lengths[8 * g + k] for k in range(8)):
            gb |= 1 << g
    lw.put_lane0(bits_of_val(gb, 32))
    # 3. packed lengths round-robin from lane0
    meta_codes = canon_codes(meta_lengths)
    packed = []
    for g in range(32):
        if gb & (1 << g):
            for k in range(8):
                L = main_lengths[8 * g + k]
                c, ln = meta_codes[L]
                packed.append(bits_of_val(rev_bits(c, ln), ln))
    lw.put_rr(packed, start=0)
    # 4. data symbols, continuing round-robin
    main_codes = canon_codes(main_lengths)
    data = []
    for s in data_syms:
        c, ln = main_codes[s]
        data.append(bits_of_val(rev_bits(c, ln), ln))
    lw.put_rr(data, start=len(packed) % 8)
    return lw.build()


def assemble_block(ds, byteregion, bitstream, flags, tok_c, len_c, lit_c, dist_c):
    bo = 9 + len(byteregion)
    fo = bo + len(bitstream)
    assert fo < ds, f"C6 fail fo={fo} ds={ds}"
    blk = struct.pack("<B", 1) + struct.pack("<I", ds)
    blk += struct.pack("<H", bo) + struct.pack("<H", fo)
    blk += byteregion + bitstream
    blk += struct.pack("<HHHHH", flags, tok_c, len_c, lit_c, dist_c)
    return blk, bo, fo


def replay(lits, toks, lenbytes, dists, ds):
    """Independent replay per 02 S3.9/S3.10/S3.11/S3.12/S4.1. Returns bytes or raises."""
    out = bytearray()
    lit_i = 0
    out.append(lits[0])
    lit_i = 1
    recent = [1, 1, 1, 1]
    li = 0
    di = 0
    for tok in toks:
        lit_short = (tok >> 6) & 3
        new = (tok >> 5) & 1
        if new:
            len_short = tok & 0x1F
            elim = 31
        else:
            rep = (tok >> 3) & 3
            len_short = tok & 7
            elim = 7

        def dec_len(short, esc):
            nonlocal li
            if short != esc:
                return short
            e = lenbytes[li]
            li += 1
            if e == 255:
                e = struct.unpack_from("<I", bytes(lenbytes[li:li + 4]))[0]
                li += 4
            return esc + e

        run = dec_len(lit_short, 3)
        mc = dec_len(len_short, elim)
        ml = mc + 2
        for _ in range(run):
            out.append(lits[lit_i])
            lit_i += 1
        if new:
            d = dists[di]
            di += 1
            sel = 4
        else:
            d = recent[rep]
            sel = rep
        assert 1 <= d <= len(out), f"C13 d={d} written={len(out)}"
        for k in range(ml):
            out.append(out[len(out) - d])
        for j in range(min(sel, 3), 0, -1):
            recent[j] = recent[j - 1]
        recent[0] = d
    assert len(out) == ds, f"C17 {len(out)} != {ds}"
    assert lit_i == len(lits), "C18"
    assert di == len(dists), "C19"
    assert li == len(lenbytes), "C20"
    return bytes(out)


def dist_sym(d):
    v = d + 7
    sb = v.bit_length() - 1 - 3
    low3 = v & 7
    suffix = (v >> 3) & ((1 << sb) - 1) if sb else 0
    return (sb << 3) | low3, sb, suffix


MANIFEST = []


def emit(name, blk, expected=None, note=""):
    p = os.path.join(VEC, name + ".bin")
    open(p, "wb").write(blk + b"\xff")
    h = hashlib.sha256(blk + b"\xff").hexdigest()
    if expected is not None:
        open(os.path.join(VEC, name + ".expected"), "wb").write(expected)
        eh = hashlib.sha256(expected).hexdigest()
    else:
        eh = "-"
    MANIFEST.append(f"{name}: blklen={len(blk)+1} sha={h} explen={len(expected) if expected is not None else '-'} expsha={eh} note={note}")
    print(MANIFEST[-1])


# ---- cell (a): Kraft gate ----
def cell_a():
    lits = [0x41, 0x42] * 16  # count 32
    tok = [0xC0]  # lit esc, new0, rep0, len0 -> run 3+28=31, mlen 2
    lenb = [28]
    ds = 1 + 31 + 2
    assert ds == 34
    exp = replay(lits, tok, lenb, [], ds)
    bytereg = bytes([0xC0, 28])  # tok REPEAT 1B, len RAW 1B
    flags = 2 | (1 << 3)  # lit HUFFMAN, tok REPEAT
    # k2 [1,1] ACCEPT
    ml = [0] * 256
    ml[0x41] = 1
    ml[0x42] = 1
    meta = [1, 1] + [0] * 9
    bs, ib, ll = write_huffman_substream(ml, meta, lits)
    blk, bo, fo = assemble_block(ds, bytereg, bs, flags, 1, 1, 32, 0)
    emit("a_k2_11", blk, exp, f"bo={bo} fo={fo} ib={ib} lanes={ll} ACCEPT")
    # k2 [1,2] REJECT (main Kraft 768)
    ml2 = [0] * 256
    ml2[0x41] = 1
    ml2[0x42] = 2
    meta2 = [1, 2, 2] + [0] * 8  # Kraft 512+256+256=1024 valid
    bs2, ib2, ll2 = write_huffman_substream(ml2, meta2, [0x41] * 32)
    blk2, bo2, fo2 = assemble_block(ds, bytereg, bs2, flags, 1, 1, 32, 0)
    emit("a_k2_12", blk2, None, f"bo={bo2} fo={fo2} ib={ib2} lanes={ll2} REJECT")
    # k1 [1] REJECT (main Kraft 512)
    ml3 = [0] * 256
    ml3[0x41] = 1
    bs3, ib3, ll3 = write_huffman_substream(ml3, meta, [0x41] * 32)
    blk3, bo3, fo3 = assemble_block(ds, bytereg, bs3, flags, 1, 1, 32, 0)
    emit("a_k1_1", blk3, None, f"bo={bo3} fo={fo3} ib={ib3} lanes={ll3} REJECT")


# ---- cell (b): copy semantics ----
def cell_b():
    # d1 L64 overlap
    lits = [0x41]
    blk, bo, fo = assemble_block(65, bytes(lits) + bytes([0x07, 55]), b"",
                                 0, 1, 1, 1, 0)
    exp = replay(lits, [0x07], [55], [], 65)
    emit("b_d1l64", blk, exp, f"bo={bo} fo={fo} ACCEPT")
    # d8 L16
    lits = list(b"ABCDEFGH")
    s, sb, suf = dist_sym(8)
    assert (s, sb, suf) == (0x07, 0, 0), (hex(s), sb, suf)
    blk, bo, fo = assemble_block(24, bytes(lits) + bytes([0xEE, 4, s]), b"",
                                 0, 1, 1, 8, 1)
    exp = replay(lits, [0xEE], [4], [8], 24)
    emit("b_d8l16", blk, exp, f"bo={bo} fo={fo} sym={s:#x} ACCEPT")
    # d103 suffix
    s103, sb3, suf3 = dist_sym(103)
    assert (s103, sb3, suf3) == (0x1E, 3, 5), (hex(s103), sb3, suf3)
    lits103 = [i % 256 for i in range(103)]
    lw = LaneWriter()
    # suffix pass: 1 distance -> lane0 gets sb bits of suffix LSB-first
    lw.lanes[0] = bits_of_val(suf3, sb3)
    bs, ib, ll = lw.build()
    bytereg = bytes(lits103) + bytes([0xFE, 99, s103])
    blk, bo, fo = assemble_block(135, bytereg, bs, 0, 1, 1, 103, 1)
    exp = replay(lits103, [0xFE], [99], [103], 135)
    emit("b_d103", blk, exp, f"bo={bo} fo={fo} ib={ib} lanes={ll} ACCEPT")


# ---- cell (d): bothesc order ----
def cell_d():
    lits = [0x41 + i for i in range(9)]
    bytereg_ok = bytes(lits) + bytes([0xC7, 5, 12])
    blk, bo, fo = assemble_block(30, bytereg_ok, b"", 0, 1, 2, 9, 0)
    exp = replay(lits, [0xC7], [5, 12], [], 30)
    emit("d_050c", blk, exp, f"bo={bo} fo={fo} ACCEPT")
    bytereg_bad = bytes(lits) + bytes([0xC7, 12, 5])
    blk2, _, _ = assemble_block(30, bytereg_bad, b"", 0, 1, 2, 9, 0)
    emit("d_0c05", blk2, None, "REJECT (lit run 15 > avail)")


# ---- cell (e): lit_run nogate ----
def cell_e():
    lits2 = list(b"ABC")
    blk, bo, fo = assemble_block(22, bytes(lits2) + bytes([0x87, 10]), b"",
                                 0, 1, 1, 3, 0)
    exp = replay(lits2, [0x87], [10], [], 22)
    emit("e_r2", blk, exp, f"bo={bo} fo={fo} ACCEPT")
    lits40 = [65 + (i % 26) for i in range(41)]
    blk2, bo2, fo2 = assemble_block(60, bytes(lits40) + bytes([0xC7, 37, 10]),
                                    b"", 0, 1, 2, 41, 0)
    exp2 = replay(lits40, [0xC7], [37, 10], [], 60)
    emit("e_r40", blk2, exp2, f"bo={bo2} fo={fo2} ACCEPT")


# ---- cell (c)/(f) inputs ----
def cell_cf_inputs():
    t100 = ("Pack my box with five dozen liquor jugs! " * 3)[:100].encode()
    assert len(t100) == 100
    open(os.path.join(VEC, "c_text100.bin"), "wb").write(t100)
    print(f"c_text100: len=100 sha={hashlib.sha256(t100).hexdigest()}")


if __name__ == "__main__":
    cell_a()
    cell_b()
    cell_d()
    cell_e()
    cell_cf_inputs()
    open(os.path.join(VEC, "MANIFEST.txt"), "w").write("\n".join(MANIFEST) + "\n")
    print("forged OK")
