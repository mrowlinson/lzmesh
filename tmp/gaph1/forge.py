#!/usr/bin/env python3
"""GAPH1 forge + Apple decode (own code per spec Part A S1-S5 lines1-1001 ONLY)."""
import os, struct, ctypes, ctypes.util, sys, json, math

HERE = os.path.dirname(os.path.abspath(__file__))
CELLS = os.path.join(HERE, "cells")
LOGS = os.path.join(HERE, "logs")
os.makedirs(CELLS, exist_ok=True)
os.makedirs(LOGS, exist_ok=True)

# ---------- bit utils (LSB-first) ----------
def bits_of_val_lsbfirst(v, n):
    return [(v >> i) & 1 for i in range(n)]

def bits_of_code_msbfirst(code, length):
    # emit MSB first (first consumed = MSB)
    return [(code >> (length - 1 - i)) & 1 for i in range(length)]

class Lanes:
    def __init__(self):
        self.b = [[] for _ in range(8)]
    def append(self, lane, bits):
        self.b[lane].extend(bits)
    def nbits(self, lane):
        return len(self.b[lane])
    def flush(self):
        out = []
        for lane in range(8):
            bits = self.b[lane]
            nbytes = (len(bits) + 7) // 8
            arr = bytearray(nbytes)
            for i, bit in enumerate(bits):
                if bit:
                    arr[i // 8] |= (1 << (i % 8))
            out.append(bytes(arr))
        return out

def canonical_codes(lengths):
    n = len(lengths)
    maxl = max(lengths) if lengths else 0
    cnt = [0] * (maxl + 1)
    for L in lengths:
        if L:
            cnt[L] += 1
    # cnt[0] stays 0 (not number of zeros)
    code = 0
    first = {}
    for L in range(1, maxl + 1):
        prev = cnt[L - 1] if L - 1 < len(cnt) else 0
        if L - 1 == 0:
            prev = 0
        code = (code + prev) << 1
        first[L] = code
    nxt = dict(first)
    codes = {}
    for sym, L in enumerate(lengths):
        if L:
            codes[sym] = (nxt[L], L)
            nxt[L] += 1
    return codes, maxl

def kraft_sum(lengths, base=10):
    # sum 2^(base-len) over nonzero, exact int (may be fractional if len>base -> use Fraction)
    from fractions import Fraction
    s = Fraction(0, 1)
    for L in lengths:
        if L:
            if L <= base:
                s += (1 << (base - L))
            else:
                s += Fraction(1, 1 << (L - base))
    return s

def dist_encode(d):
    assert d >= 1
    v = d + 7
    sb = v.bit_length() - 1 - 3
    low3 = v & 7
    if sb > 0:
        suf = (v >> 3) & ((1 << sb) - 1)
    else:
        suf = 0
    sym = (sb << 3) | low3
    return sb, low3, suf, sym

def dist_decode(sym, suf):
    sb = sym >> 3
    low3 = sym & 7
    return (8 << sb) + low3 + 8 * suf - 7

# ---------- Huffman header forge (S3.8) ----------
def forge_huffman_substream(lanes, cur_off, values, group_bitmap=None):
    """Append one HUFFMAN substream header+symbols to lanes.
    cur_off: list of 8 bit offsets (len(lanes.b[i])) — lanes already hold prior bits.
    values: list of symbol bytes (0..255) to encode (count=len).
    Returns (meta_lengths, main_lengths, codes) for log.
    Minimal craft: single group if all values in same group of 8, else multi-group.
    Main lengths: 3 for each symbol in present groups, 0 else.
    Meta: degenerate (one distinct length value=3) -> lens sym0=1,sym3=1.
    If multi-group with same len3 for all present, still one distinct (3) -> same meta.
    If values include lengths requiring different lens (not in gaph1 minimal), caller must supply custom.
    """
    if group_bitmap is None:
        groups = set(v // 8 for v in values) if values else set()
        # for count0 with header: caller must pass explicit bitmap (e.g., group0)
        if not groups:
            raise ValueError("count0 HUFF needs explicit group_bitmap")
        bm = 0
        for g in groups:
            bm |= (1 << g)
    else:
        bm = group_bitmap
    import math
    ngroups = bin(bm).count("1")
    # uniform length for Kraft PASS: L=3+log2(N), N must be power of 2 (1,2,4,8,16,32)
    if ngroups & (ngroups - 1):
        raise ValueError(f"multi-group N={ngroups} non-power-of-2 needs non-uniform lens (out of gaph1 minimal)")
    Lmain = 3 + (ngroups.bit_length() - 1)
    if Lmain > 10:
        raise ValueError(f"N={ngroups} L={Lmain}>10")
    # main lengths
    main_lens = [0] * 256
    for g in range(32):
        if (bm >> g) & 1:
            for k in range(8):
                main_lens[g * 8 + k] = Lmain
    # meta lengths: degenerate value Lmain
    meta_lens = [0] * 11
    if Lmain == 0:
        meta_lens[0] = 1
        meta_lens[1] = 1
    else:
        meta_lens[0] = 1
        meta_lens[Lmain] = 1
        if Lmain == 0:
            meta_lens[1] = 1
    meta_codes, meta_max = canonical_codes(meta_lens)
    main_codes, main_max = canonical_codes(main_lens)
    # header to lane0: 11x3b meta lens LSB-first
    for i in range(11):
        lanes.append(0, bits_of_val_lsbfirst(meta_lens[i], 3))
    # group bitmap 32b LSB-first to lane0
    lanes.append(0, bits_of_val_lsbfirst(bm, 32))
    # used symbols: code lengths of present groups in ascending symbol order
    # for each set group g ascending, 8 values main_lens[8g..8g+7] (all 3)
    used = []
    for g in range(32):
        if (bm >> g) & 1:
            for k in range(8):
                used.append(main_lens[g * 8 + k])
    # encode used round-robin across lanes (i%8)
    for i, val in enumerate(used):
        code, L = meta_codes[val]
        lanes.append(i % 8, bits_of_code_msbfirst(code, L))
    # main symbols round-robin
    for i, sym in enumerate(values):
        code, L = main_codes[sym]
        lanes.append(i % 8, bits_of_code_msbfirst(code, L))
    return meta_lens, main_lens, used

def forge_huffman_custom(lanes, meta_lens, main_lens, values):
    """Custom lens (for bad-Kraft tests). meta_lens len11, main_lens len256."""
    meta_codes, _ = canonical_codes(meta_lens)
    main_codes, _ = canonical_codes(main_lens)
    for i in range(11):
        lanes.append(0, bits_of_val_lsbfirst(meta_lens[i], 3))
    # bitmap derived from main_lens groups with any nonzero
    bm = 0
    for g in range(32):
        if any(main_lens[g * 8 + k] for k in range(8)):
            bm |= (1 << g)
    lanes.append(0, bits_of_val_lsbfirst(bm, 32))
    used = []
    for g in range(32):
        if (bm >> g) & 1:
            for k in range(8):
                used.append(main_lens[g * 8 + k])
    for i, val in enumerate(used):
        # val may be 0..10; need meta code (if meta_lens[val]==0 -> cannot encode; emit nothing? For bad tests, choose encodable)
        if meta_lens[val] == 0:
            raise ValueError(f"used val {val} not in meta table (len0)")
        code, L = meta_codes[val]
        lanes.append(i % 8, bits_of_code_msbfirst(code, L))
    for i, sym in enumerate(values):
        if main_lens[sym] == 0:
            raise ValueError(f"main sym {sym} len0 cannot encode")
        code, L = main_codes[sym]
        lanes.append(i % 8, bits_of_code_msbfirst(code, L))
    return bm

# ---------- lane index / bitstream region ----------
def build_bitstream_region(lane_bytes_list, force_ib=None):
    """lane_bytes_list: 8 bytes objects (payload per lane). Returns region bytes + ib + index_size + payload_size.
    If force_ib given, use it (for ib edge tests) else compute per S3.3.e.
    """
    payload = b"".join(lane_bytes_list)
    payload_size = len(payload)
    lens = [len(x) for x in lane_bytes_list]
    maxb = max(lens) if lens else 0
    if force_ib is not None:
        ib = force_ib
    else:
        if maxb == 0:
            ib = 1  # minimal? Encoder wouldn't emit empty with HUFF, but for framing tests use 1
        else:
            ib = maxb.bit_length()  # floor(log2(max))+1
    index_size = max(4, (7 * ib + 12) // 8)
    # pack 7 fields LSB-first
    total_bits = index_size * 8
    arr = [0] * total_bits
    for i in range(7):
        v = lens[i]
        for b in range(ib):
            pos = i * ib + b
            if pos < total_bits:
                arr[pos] = (v >> b) & 1
    idx = bytearray(index_size)
    for pos, bit in enumerate(arr):
        if bit:
            idx[pos // 8] |= (1 << (pos % 8))
    # OR ib into top5 of final byte
    idx[-1] |= ((ib & 0x1F) << 3)
    region = payload + bytes(idx)
    return region, ib, index_size, payload_size

def parse_index(region):
    if not region:
        return None
    ib = region[-1] >> 3
    index_size = max(4, (7 * ib + 12) // 8)
    payload_size = len(region) - index_size
    fields = []
    for i in range(7):
        # u32le load at payload_size + (i*ib)//8
        off = payload_size + (i * ib) // 8
        # need 4 bytes available in region? Check
        if off + 4 > len(region):
            fields.append(None)
            continue
        u32 = struct.unpack_from("<I", region, off)[0]
        shift = (i * ib) % 8
        fields.append((u32 >> shift) & ((1 << ib) - 1) if ib else 0)
    return {"ib": ib, "index_size": index_size, "payload_size": payload_size, "fields": fields,
            "lane7": payload_size - sum(f for f in fields if f is not None)}

# ---------- block builders ----------
def build_raw_block(data):
    ds = len(data)
    assert ds != 0
    return b"\x00" + struct.pack("<I", ds) + data

def build_compressed_block(ds, flags, tok_count, len_count, lit_count, dist_count,
                           byte_region, bitstream_region):
    assert ds != 0
    bitoff = 9 + len(byte_region)
    footoff = bitoff + len(bitstream_region)
    assert bitoff <= 0xFFFF and footoff <= 0xFFFF
    hdr = b"\x01" + struct.pack("<IHH", ds, bitoff, footoff)
    footer = struct.pack("<HHHHH", flags, tok_count, len_count, lit_count, dist_count)
    return hdr + byte_region + bitstream_region + footer, bitoff, footoff

def flags_word(mlit, mtok, mlen, mdist):
    return (mlit & 7) | ((mtok & 7) << 3) | ((mlen & 7) << 6) | ((mdist & 7) << 9)

# ---------- replay simulator (own model, for pred bytes) ----------
def simulate_stream(blocks):
    """blocks: list of dicts describing decoded substreams (for pred only).
    Each compressed block dict: ds, lit[], tok[], len_bytes[], dist_syms[], dist_sufs[] (suf values), 
    Returns (out_bytes, checks) where checks = list of (check, pass?) for C13-C21 etc.
    Simulates S4.1 first-byte, S3.9/S3.10/S3.11/S3.12, S4.3, S4.4.
    Assumes lit-first order (token: lits then match). Records order assumption.
    """
    out = bytearray()
    recent = [1, 1, 1, 1]
    checks = []
    for bi, blk in enumerate(blocks):
        if blk["type"] == "raw":
            out.extend(blk["data"])
            continue
        ds = blk["ds"]
        lit = blk["lit"]
        tok = blk["tok"]
        lb = blk["len_bytes"]
        dsyms = blk["dist_syms"]
        dsufs = blk["dist_sufs"]  # list of suf values (ints), len == dist_count
        # distances reconstructed
        dists = [dist_decode(s, suf) for s, suf in zip(dsyms, dsufs)]
        block_start = len(out)
        lit_off = 0
        tok_off = 0
        len_cur = 0
        dist_off = 0
        # S4.1 first-byte
        if len(out) == 0:
            if len(lit) == 0:
                checks.append(("S4.1.b", False))
                return bytes(out), checks, f"block{bi} S4.1.b lit0"
            out.append(lit[0])
            lit_off = 1
        # per token
        for ti, tb in enumerate(tok):
            lit_short = (tb >> 6) & 3
            new_dist = (tb >> 5) & 1
            if new_dist == 0:
                rep_idx = (tb >> 3) & 3
                len_short = tb & 7
                len_limit = 7
            else:
                len_short = tb & 0x1F
                len_limit = 31
                rep_idx = None
            # decode lit_run
            if lit_short != 3:
                lit_run = lit_short
            else:
                if len_cur >= len(lb):
                    checks.append((f"C16-t{ti}-lit", False))
                    return bytes(out), checks, f"block{bi} tok{ti} C16 lit esc exhausted"
                extra = lb[len_cur]; len_cur += 1
                if extra == 255:
                    if len_cur + 4 > len(lb):
                        checks.append((f"C16-t{ti}-lit-u32", False))
                        return bytes(out), checks, f"block{bi} tok{ti} C16 lit u32 short"
                    extra = struct.unpack_from("<I", bytes(lb), len_cur)[0]; len_cur += 4
                lit_run = 3 + extra
            # decode match_code
            if len_short != len_limit:
                match_code = len_short
            else:
                if len_cur >= len(lb):
                    checks.append((f"C16-t{ti}-len", False))
                    return bytes(out), checks, f"block{bi} tok{ti} C16 len esc exhausted"
                extra = lb[len_cur]; len_cur += 1
                if extra == 255:
                    if len_cur + 4 > len(lb):
                        checks.append((f"C16-t{ti}-len-u32", False))
                        return bytes(out), checks, f"block{bi} tok{ti} C16 len u32 short"
                    extra = struct.unpack_from("<I", bytes(lb), len_cur)[0]; len_cur += 4
                match_code = len_limit + extra
            match_len = match_code + 2
            # distance
            if new_dist:
                if dist_off >= len(dists):
                    checks.append((f"C14-t{ti}", False))
                    return bytes(out), checks, f"block{bi} tok{ti} C14 dist exhausted"
                d = dists[dist_off]; dist_off += 1
                sel = 4
            else:
                d = recent[rep_idx]
                sel = rep_idx
            # C15 lit copy would exceed? (before emit, needs lit_run)
            if lit_off + lit_run > len(lit):
                checks.append((f"C15-t{ti}-need{lit_run}-have{len(lit)-lit_off}", False))
                return bytes(out), checks, f"block{bi} tok{ti} C15 lit exceed"
            # emit lits first (lit-first assumption, W1-12 evidence: C13 after lits)
            for k in range(lit_run):
                out.append(lit[lit_off]); lit_off += 1
            # C13 (after lits, before match; W1-12: d9 with written1+8=9 PASS, not FAIL)
            if d == 0 or d > len(out):
                checks.append((f"C13-t{ti}-d{d}-written{len(out)}", False))
                return bytes(out), checks, f"block{bi} tok{ti} C13 d={d} written={len(out)}"
            # match copy byte-by-byte forward
            for k in range(match_len):
                out.append(out[len(out) - d])
            # recent update
            if new_dist:
                dd = d
            else:
                dd = recent[sel]
            for j in range(min(sel, 3), 0, -1):
                recent[j] = recent[j - 1]
            recent[0] = dd
            tok_off += 1
            # C21? If block filled exactly and tokens remain, reject (checked after? S4.3 C21: if block filled exactly and tokens remain, reject)
            if len(out) - block_start == ds and tok_off < len(tok):
                checks.append((f"C21-t{ti}", False))
                return bytes(out), checks, f"block{bi} tok{ti} C21 filled with tokens remain"
            if len(out) - block_start > ds:
                checks.append((f"C17-overflow-t{ti}", False))
                return bytes(out), checks, f"block{bi} tok{ti} wrote past ds"
        # end tokens: C17-C20 (when not truncated; sim never truncates)
        if len(out) - block_start != ds:
            checks.append((f"C17-block{bi}-wrote{len(out)-block_start}-ds{ds}", False))
            return bytes(out), checks, f"block{bi} C17 wrote {len(out)-block_start} != ds {ds}"
        if lit_off != len(lit):
            checks.append((f"C18-block{bi}-lit{lit_off}/{len(lit)}", False))
            return bytes(out), checks, f"block{bi} C18 lit {lit_off}!={len(lit)}"
        if dist_off != len(dists):
            checks.append((f"C19-block{bi}-dist{dist_off}/{len(dists)}", False))
            return bytes(out), checks, f"block{bi} C19 dist {dist_off}!={len(dists)}"
        if len_cur != len(lb):
            checks.append((f"C20-block{bi}-len{len_cur}/{len(lb)}", False))
            return bytes(out), checks, f"block{bi} C20 len {len_cur}!={len(lb)}"
        checks.append((f"block{bi}-OK", True))
    return bytes(out), checks, "OK"

# ---------- Apple decode via dlopen (ctypes) ----------
_LIB = None
_DST = None
_DST_CAP = 32 * 1024 * 1024
def apple_lib():
    global _LIB
    if _LIB is None:
        for cand in ("/usr/lib/libcompression.dylib",):
            try:
                _LIB = ctypes.CDLL(cand)
                break
            except Exception as e:
                continue
        if _LIB is None:
            raise RuntimeError("no libcompression")
        _LIB.compression_decode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
        _LIB.compression_decode_buffer.restype = ctypes.c_size_t
    return _LIB

def apple_decode(src, dst_cap=None, want_prefix=256):
    lib = apple_lib()
    cap = dst_cap or _DST_CAP
    dst = ctypes.create_string_buffer(cap)
    sbuf = ctypes.create_string_buffer(bytes(src), len(src))
    ret = lib.compression_decode_buffer(dst, cap, sbuf, len(src), None, 0xE05)
    out = bytes(dst.raw[:ret]) if ret else b""
    # dst prefix even on REJECT (partial writes? zeros? garbage?). Capture first want_prefix bytes of raw dst buffer.
    prefix = bytes(dst.raw[:want_prefix])
    return ret, out, prefix

# ---------- cell registry ----------
CELLSPEC = {}
def cell(cid):
    def deco(fn):
        CELLSPEC[cid] = fn
        return fn
    return deco

def raw_prefix_pattern(n, start=0):
    return bytes((start + i) % 256 for i in range(n))

# ----- W0 -----
@cell("W0-01")
def c_w0_01():
    src = b"\xff"
    pred_ret = 0
    pred_bytes = b""
    return src, [], pred_ret, pred_bytes, "empty END"

@cell("W0-02")
def c_w0_02():
    src = b"\x00\x01\x00\x00\x00A\xff"
    return src, [{"type": "raw", "data": b"A"}], 1, b"A", "raw1"

@cell("W0-03")
def c_w0_03():
    src = b"\x00\x02\x00\x00\x00AB\xff"
    return src, [{"type": "raw", "data": b"AB"}], 2, b"AB", "raw2"

@cell("W0-04")
def c_w0_04():
    src = bytes.fromhex("01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff".replace(" ", ""))
    # sim blocks: lit REPEAT ['A'], tok [0x07], lens [ff f6 ff ff 00] -> extra ff + u32 f6ffff00
    lb = [0xFF, 0xF6, 0xFF, 0xFF, 0x00]
    sim = [{"type": "comp", "ds": 16777216, "lit": [0x41], "tok": [0x07], "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, 16777216, b"A" * 16, "worked27 (pred first16)"

@cell("W0-05")
def c_w0_05():
    # C6FIX: lit1(X) tok07(len esc) len1(50) ds60
    lit = [0x58]
    tok = [0x07]
    lb = [50]
    ds = 60
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok + lb)
    region = b""
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "minCOMP large-match"

@cell("W0-06")
def c_w0_06():
    # C14: tok3F new len esc, len1(50), dist0
    lit = [0x58]
    tok = [0x3F]
    lb = [50]
    ds = 84
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok + lb)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, b"")
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "C14 new_dist exhausted"

@cell("W0-07")
def c_w0_07():
    # S4.1.b: lit0 first COMP
    tok = [0x07]
    lb = [50]
    ds = 59
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(tok + lb)  # lit0 consumes 0
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 0, 0, byte_region, b"")
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": [], "tok": tok, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "S4.1.b lit0 first COMP"

@cell("W0-08")
def c_w0_08():
    src = b"\x02\xff"
    return src, [], 0, None, "bad tag"

# ----- W1 degenerate HUFFMAN-forced (C6-safe ds) -----
@cell("W1-09")
def c_w1_09():
    # 3xC7 both-esc, lenHUFF6 [01,07]*3 (lit4, match16), litRAW13, tokRAW3. Single group0 (all 01/07), len3 Kraft PASS. (2-group len4 also valid, but single simpler.)
    lit = [0x58] + [0x59] * 12
    tok = [0xC7] * 3
    lb_vals = [0x01, 0x07, 0x01, 0x07, 0x01, 0x07]
    ds = 1 + 12 + 3 * 16  # 61
    flags = flags_word(0, 0, 2, 0)
    byte_region = bytes(lit + tok)  # lenHUFF 0B
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lb_vals)  # len substream (3rd in order? Actually decode order lit,tok,len,dist. But forge order: only lenHUFF, so lanes start with len header. Decode order: lit RAW (no lanes), tok RAW (no lanes), len HUFF (header from L0 at 0), dist none. Good.)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 3, 6, 13, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb_vals, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "lenHUFF6 single-group"

@cell("W1-10")
def c_w1_10():
    # lenHUFF1 valFF (needs u32, short) -> C16. tokC0 lit esc, len0.
    lit = [0x58, 0x59, 0x5A, 0x5B]  # 4 (would-be 1+3 if extra small, but FF fails before)
    tok = [0xC0]
    lb_vals = [0xFF]
    ds = 60  # arbitrary large for C6 (will REJECT before C17)
    flags = flags_word(0, 0, 2, 0)
    byte_region = bytes(lit + tok)
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lb_vals)  # group31 (0xF8-0xFF), single group, len3
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 4, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb_vals, "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "lenHUFF FF C16"

@cell("W1-11")
def c_w1_11():
    # distHUFF1 sb0 d1, tok3F new len esc + len1(50) -> match83
    lit = [0x58]
    tok = [0x3F]
    lb = [50]
    dsym = [0x00]
    dsuf = [0]
    ds = 84
    flags = flags_word(0, 0, 0, 2)
    byte_region = bytes(lit + tok + lb)  # distHUFF 0B
    lanes = Lanes()
    forge_huffman_substream(lanes, None, dsym)  # dist symbols (4th in decode order, but only HUFF, so header at L0 0)
    # suffix 0 bits (sb0) — no extra
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 1, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": dsym, "dist_sufs": dsuf}]
    return src, sim, ds, None, "distHUFF sb0"

@cell("W1-12")
def c_w1_12():
    # distHUFF1 sb1 d9 (sym08 suf0), tokFF both-esc new, len2 (05 lit8, 50 match83), lit9
    lit = [0x58] + [0x41, 0x42, 0x43, 0x44, 0x45, 0x46, 0x47, 0x48]
    tok = [0xFF]
    lb = [5, 50]
    dsym = [0x08]
    dsuf = [0]
    ds = 92
    flags = flags_word(0, 0, 0, 2)
    byte_region = bytes(lit + tok + lb)
    lanes = Lanes()
    forge_huffman_substream(lanes, None, dsym)
    # suffix 1b0 for dist0 from L0 (append after syms)
    lanes.append(0, [0])
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 2, 9, 1, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": dsym, "dist_sufs": dsuf}]
    return src, sim, ds, None, "distHUFF sb1 d9"

@cell("W1-13")
def c_w1_13():
    # lenHUFF11 all 01 (group0). 6 toks: 5xC7 (both) +1xC0 (lit only). Lits: 1+ (5*4+3)=1+23=24? 5 lit4=20 +1 lit3=3 =>23 +1=24. Matches: 5*10=50 +1*2=2 =>52. ds=1+23+52=76? Compute: first1 + token lits23 + matches52 =76.
    lit = [0x58] + [0x41] * 23
    tok = [0xC7] * 5 + [0xC0]
    lb_vals = [0x01] * 10 + [0x00]  # 5*2 (all 01: lit4 match10) +1 (00: lit3)
    ds = 76
    flags = flags_word(0, 0, 2, 0)
    byte_region = bytes(lit + tok)
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lb_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 6, 11, 24, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb_vals, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "lenHUFF11"

@cell("W1-14")
def c_w1_14():
    # distHUFF11 sb0, tok11x3F (new len esc), len11x50, lit1. ds=1+11*83=914
    lit = [0x58]
    tok = [0x3F] * 11
    lb = [50] * 11
    dsym = [0x00] * 11
    dsuf = [0] * 11
    ds = 914
    flags = flags_word(0, 0, 0, 2)
    byte_region = bytes(lit + tok + lb)
    lanes = Lanes()
    forge_huffman_substream(lanes, None, dsym)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 11, 11, 1, 11, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": dsym, "dist_sufs": dsuf}]
    return src, sim, ds, None, "distHUFF11 sb0"

@cell("W1-15")
def c_w1_15():
    # bad Kraft over: main 16 syms len2 (groups0+6). 16*256=4096>1024. Meta 0/2. lb 0x32 (extra50, match59, ds60, C6+C17 PASS, Kraft FAIL isolated).
    lit = [0x58]
    tok = [0x07]
    lb_vals = [0x32]
    ds = 60
    flags = flags_word(0, 0, 2, 0)
    byte_region = bytes(lit + tok)
    lanes = Lanes()
    meta = [0] * 11
    meta[0] = 1
    meta[2] = 1
    main = [0] * 256
    for k in range(8):
        main[k] = 2
        main[0x30 + k] = 2
    forge_huffman_custom(lanes, meta, main, lb_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb_vals, "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "bad Kraft over"

@cell("W1-16")
def c_w1_16():
    # bad Kraft under: 16 syms len5 (groups0+6). 16*32=512<1024. Meta 0/5. lb 0x32 ds60 isolated.
    lit = [0x58]
    tok = [0x07]
    lb_vals = [0x32]
    ds = 60
    flags = flags_word(0, 0, 2, 0)
    byte_region = bytes(lit + tok)
    lanes = Lanes()
    meta = [0] * 11
    meta[0] = 1
    meta[5] = 1
    main = [0] * 256
    for k in range(8):
        main[k] = 5
        main[0x30 + k] = 5
    forge_huffman_custom(lanes, meta, main, lb_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb_vals, "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "bad Kraft under"

@cell("W1-17")
def c_w1_17():
    # maxlen11: main 1 sym len11 (group0 sym0), rest 0 in group? Need 8 lens for group: [11,0,0,0,0,0,0,0]. Meta must encode values 11 and 0. Meta alphabet 0..10 only! Value 11 not in meta alphabet (0..10). Cannot encode len11 via meta (meta only 0..10). So maxlen11 unencodable via header? Interesting: S3.8 meta alphabet 0..10, so lengths >10 cannot be transmitted. Decoder maxlen check (S3.7.a >10 reject) may be unreachable via valid header? Unless ... Hmm. To test maxlen, need to transmit len11, but meta cannot. So this cell cannot be forged via valid meta. Alternative: forge with meta including ... No, meta 0..10 only. So len11 cannot be signaled. This cell is UNCRAFTABLE as designed. Instead, test meta length 7 (max 3-bit) with main len7? No. For now, craft meta with max (all 7?) and main with len10 (max allowed) to test boundary? But pred was REJECT for len11. Since uncraftable, change to: meta valid, main with len10 (boundary, should ACCEPT if Kraft passes)? But then pred ACCEPT, not REJECT. Better: keep REJECT but via different path: craft main with len10 but bad Kraft (e.g., single len10 + rest 0: Kraft 1 !=1024, REJECT). That's same as under. Hmm.
    # Decision: forge main single len10 (group0 sym0 len10, rest 0 in group? Actually group needs 8 lens: [10,0,0,0,0,0,0,0]. Meta: values 10 and 0 (lens sym0=1,sym10=1). Kraft main: 2^(10-10)=1 !=1024 -> REJECT (under). Pred REJECT (Kraft, not maxlen). Record uncraftable-maxlen in log (meta alphabet caps at 10, so >10 untransmittable).
    lit = [0x58]
    tok = [0x07]
    lb_vals = [0x32]
    ds = 60
    flags = flags_word(0, 0, 2, 0)
    byte_region = bytes(lit + tok)
    lanes = Lanes()
    meta = [0] * 11
    meta[0] = 1
    meta[10] = 1
    main = [0] * 256
    main[0x32] = 10
    # group0 bitmap (sym0 nonzero, rest 0 but group present since sym0 nonzero? Bitmap bit0 set, used8 = [10,0,0,0,0,0,0,0]. Meta must encode 10 and 0 (both have codes). Good.
    forge_huffman_custom(lanes, meta, main, lb_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb_vals, "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "len10-single Kraft REJECT (maxlen11 uncraftable, meta 0..10)"

@cell("W1-18")
def c_w1_18():
    # bitmap0: meta valid, bitmap 0. No used, no mains. lb 0x32 for sim (replay60, C6 PASS, sim OK), Apple REJECT bitmap0 isolated.
    lit = [0x58]
    tok = [0x07]
    lb_vals = [0x32]
    ds = 60
    flags = flags_word(0, 0, 2, 0)
    byte_region = bytes(lit + tok)
    lanes = Lanes()
    meta = [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0]
    for i in range(11):
        lanes.append(0, bits_of_val_lsbfirst(meta[i], 3))
    lanes.append(0, bits_of_val_lsbfirst(0, 32))
    # no used, no mains
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": [0x32], "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "bitmap0"

# ----- W2 intra-block 2nd-HUFF + REPEAT-after-HUFF -----
@cell("W2-19")
def c_w2_19():
    # litHUFF1(X) + tokHUFF1(07) + lenRAW1(50). ds60.
    lit_vals = [0x58]
    tok_vals = [0x07]
    lb = [50]
    ds = 60
    flags = flags_word(2, 2, 0, 0)
    byte_region = bytes(lb)  # litHUFF+tokHUFF 0B, lenRAW 1B
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lit_vals)
    forge_huffman_substream(lanes, None, tok_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit_vals, "tok": tok_vals, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "litHUFF+tokHUFF"

@cell("W2-20")
def c_w2_20():
    # litHUFF4 (XYYY? X+3Y? Actually need 1+3=4: X + YYY) + tokHUFF1(C7) + lenHUFF2(01 lit4? Wait lit4 needs 4 lits? 1+4=5, not 4. Redesign: litHUFF5 (X+4Y), tokC7, len2 (01 lit4, 50? 50 group6 -> 2 groups. To keep single group, use 07 (match16) not 50. So len2 [01,07] (lit4, match16). Lits: 1+4=5. ds=1+4+16=21. footoff? Lanes lit5+tok1+len2. Compute in forge. ds21, footoff? Likely ~50, C6 50<21 FAIL. Need larger ds. Use 3 tokens (as W1-09) with litHUFF? 3xC7, lenHUFF6 [01,07]*3, litHUFF13 (X+12Y). ds61 (as W1-09 but lits HUFF). Lanes: lit13 + tok3 + len6. Large but ok. ds61, footoff? Byte0, bitoff9, bitstream? lit13 (13 syms) + tok3 + len6. L0 large (~200b=25B?), rest small. Payload ~32B? Region37? footoff46. 46<61 PASS. Good.
    lit_vals = [0x58] + [0x59] * 12
    tok_vals = [0xC7] * 3
    lb_vals = [0x01, 0x07, 0x01, 0x07, 0x01, 0x07]
    ds = 61
    flags = flags_word(2, 2, 2, 0)
    byte_region = b""
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lit_vals)
    forge_huffman_substream(lanes, None, tok_vals)
    forge_huffman_substream(lanes, None, lb_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 3, 6, 13, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit_vals, "tok": tok_vals, "len_bytes": lb_vals, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "3xHUFF"

@cell("W2-21")
def c_w2_21():
    # litHUFF1 + tokHUFF3 (3E new len30 match32, no lens) + lenHUFF0 (header, 0 syms, group0) + distHUFF3 sb0. ds97.
    lit_vals = [0x58]
    tok_vals = [0x3E] * 3
    dsym = [0x00] * 3
    dsuf = [0] * 3
    ds = 97
    flags = flags_word(2, 2, 2, 2)
    byte_region = b""
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lit_vals)
    forge_huffman_substream(lanes, None, tok_vals)
    forge_huffman_substream(lanes, None, [], group_bitmap=0x1)  # len0 header, group0, 0 syms
    forge_huffman_substream(lanes, None, dsym)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 3, 0, 1, 3, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit_vals, "tok": tok_vals, "len_bytes": [], "dist_syms": dsym, "dist_sufs": dsuf}]
    return src, sim, ds, None, "4xHUFF len0 header"

@cell("W2-22")
def c_w2_22():
    # litHUFF valid + tokHUFF bad Kraft (over, 16 syms len2 groups0+6). ds60 (sim OK with tok 07? Actually tok bad, sim assumes tok 07? For sim, use tok 07 (valid replay), ds60. Apple REJECT (tok header Kraft). Isolated (C6 PASS, sim OK).
    lit_vals = [0x58]
    tok_bad_vals = [0x07]  # would-be, but header bad (over)
    lb = [50]
    ds = 60
    flags = flags_word(2, 2, 0, 0)
    byte_region = bytes(lb)
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lit_vals)
    # tok bad header: meta 0/2, main 16 len2 (groups0+6)
    meta = [0] * 11
    meta[0] = 1
    meta[2] = 1
    main = [0] * 256
    for k in range(8):
        main[k] = 2
        main[0x30 + k] = 2
    # need tok value in bad groups? 0x07 group0, ok (len2). Encode 1 sym.
    forge_huffman_custom(lanes, meta, main, tok_bad_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit_vals, "tok": tok_bad_vals, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "2nd bad Kraft"

@cell("W2-23")
def c_w2_23():
    # litHUFF1 + tokREPEAT1(07) + lenRAW1(50). ds60.
    lit_vals = [0x58]
    tok_byte = 0x07
    lb = [50]
    ds = 60
    flags = flags_word(2, 1, 0, 0)
    byte_region = bytes([tok_byte] + lb)  # litHUFF 0B, tokREPEAT 1B, lenRAW 1B (order lit,tok,len,dist: lit0, tok1, len1)
    # byte_region order: lit (0B) + tok (1B) + len (1B) = 2B. Our bytes([tok]+lb) = 2B, correct order (tok then len).
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lit_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit_vals, "tok": [tok_byte], "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "REPEAT-after-HUFF"

@cell("W2-24")
def c_w2_24():
    # litHUFF1 + tokREPEAT1 but byte_region empty (no tok byte). REJECT S3.2.a.
    lit_vals = [0x58]
    ds = 60
    flags = flags_word(2, 1, 0, 0)
    byte_region = b""  # missing tok byte
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lit_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    # sim would need tok+len, but byte_region empty (forge-level). Sim with dummy tok/len for C6? Actually C6: footoff? bitoff9, region21, footoff30. ds60, 30<60 PASS. REJECT via byte cursor (S3.2.a), before replay. Sim with tok07 len50 (would-be) OK, Apple REJECT (cursor). Isolated.
    sim = [{"type": "comp", "ds": ds, "lit": lit_vals, "tok": [0x07], "len_bytes": [50], "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "REPEAT-no-byte"

@cell("W2-25")
def c_w2_25():
    lit_vals = [0x58]
    tok_byte = 0x07
    lb = [50]
    ds = 60
    flags = flags_word(2, 0, 0, 0)
    byte_region = bytes([tok_byte] + lb)
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lit_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit_vals, "tok": [tok_byte], "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "RAW-after-HUFF"

@cell("W2-26")
def c_w2_26():
    # litREPEAT1(X) + tokHUFF1(07) + lenRAW1(50). ds60.
    lit_byte = 0x58
    tok_vals = [0x07]
    lb = [50]
    ds = 60
    flags = flags_word(1, 2, 0, 0)
    byte_region = bytes([lit_byte] + lb)  # litREPEAT 1B + tokHUFF 0B + lenRAW 1B (order lit,tok,len: lit1, tok0, len1 = 2B)
    lanes = Lanes()
    forge_huffman_substream(lanes, None, tok_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": [lit_byte], "tok": tok_vals, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "HUFF-after-REPEAT"

@cell("W2-27")
def c_w2_27():
    # litHUFF1 + tokRAW3(3E) + lenHUFF0 (header group0, 0 syms) + distRAW3 sb0. ds97.
    lit_vals = [0x58]
    tok = [0x3E] * 3
    dsym = [0x00] * 3
    dsuf = [0] * 3
    ds = 97
    flags = flags_word(2, 0, 2, 0)
    byte_region = bytes(tok + dsym)  # litHUFF 0B + tokRAW 3B + lenHUFF 0B + distRAW 3B = 6B (order lit,tok,len,dist)
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lit_vals)
    forge_huffman_substream(lanes, None, [], group_bitmap=0x1)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 3, 0, 1, 3, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit_vals, "tok": tok, "len_bytes": [], "dist_syms": dsym, "dist_sufs": dsuf}]
    return src, sim, ds, None, "len0-HUFF with header"

@cell("W2-28")
def c_w2_28():
    # same as 27 but WITHOUT len header (only lit header). Pred REJECT (header expected).
    lit_vals = [0x58]
    tok = [0x3E] * 3
    dsym = [0x00] * 3
    dsuf = [0] * 3
    ds = 97
    flags = flags_word(2, 0, 2, 0)
    byte_region = bytes(tok + dsym)
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lit_vals)
    # no len header
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 3, 0, 1, 3, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit_vals, "tok": tok, "len_bytes": [], "dist_syms": dsym, "dist_sufs": dsuf}]
    return src, sim, 0, None, "len0-HUFF no header"

# ----- W3 sb>8 lanes dc9..46 (RAW dist + suffix, C6-safe large matches) -----
def w3_block(dc, sb_syms, sufs, raw_n=100, raw_byte=0x42):
    # B0 raw raw_n x raw_byte, B1 tok dc(3F new len esc), len dc(50), dist dc (RAW syms), lit0. ds=dc*83.
    assert len(sb_syms) == dc and len(sufs) == dc
    b0_data = bytes([raw_byte]) * raw_n
    b0 = build_raw_block(b0_data)
    tok = [0x3F] * dc
    lb = [50] * dc
    lit = []
    dsyms = list(sb_syms)
    dsufs = list(sufs)
    ds = dc * 83
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(tok + lb + dsyms)  # lit0 + tok + len + dist (order lit,tok,len,dist: lit0, tok dc, len dc, dist dc)
    # suffix lanes: dist i from lane i%8, sb bits LSB-first of suf value
    lanes = Lanes()
    # need sb per dist from sym (sb=sym>>3)
    for i, (sym, suf) in enumerate(zip(dsyms, dsufs)):
        sb = sym >> 3
        if sb:
            lanes.append(i % 8, bits_of_val_lsbfirst(suf, sb))
    lane_bytes = lanes.flush()
    # if all sb0 (no bits), lane_bytes all empty -> payload0 -> region empty? For W3 all sb1+, so non-empty. Good.
    if all(len(x) == 0 for x in lane_bytes):
        region = b""
    else:
        # ensure at least 1B per lane with bits? flush already does ceil. Lanes with 0 bits -> 0B. Payload = sum. Good.
        region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, dc, dc, 0, dc, byte_region, region)
    src = b0 + blk + b"\xff"
    sim_b0 = {"type": "raw", "data": b0_data}
    sim_b1 = {"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": dsyms, "dist_sufs": dsufs}
    return src, [sim_b0, sim_b1], raw_n + ds

@cell("W3-29")
def c_w3_29():
    dc = 9
    syms = [0x08] * dc
    sufs = [0] * dc
    src, sim, total = w3_block(dc, syms, sufs)
    return src, sim, total, None, "dc9 sb1"

@cell("W3-30")
def c_w3_30():
    dc = 10
    src, sim, total = w3_block(dc, [0x08] * dc, [0] * dc)
    return src, sim, total, None, "dc10"

@cell("W3-31")
def c_w3_31():
    dc = 16
    src, sim, total = w3_block(dc, [0x08] * dc, [0] * dc)
    return src, sim, total, None, "dc16"

@cell("W3-32")
def c_w3_32():
    dc = 17
    src, sim, total = w3_block(dc, [0x08] * dc, [0] * dc)
    return src, sim, total, None, "dc17"

@cell("W3-33")
def c_w3_33():
    dc = 24
    src, sim, total = w3_block(dc, [0x08] * dc, [0] * dc)
    return src, sim, total, None, "dc24"

@cell("W3-34")
def c_w3_34():
    dc = 25
    src, sim, total = w3_block(dc, [0x08] * dc, [0] * dc)
    return src, sim, total, None, "dc25"

@cell("W3-35")
def c_w3_35():
    dc = 32
    src, sim, total = w3_block(dc, [0x08] * dc, [0] * dc)
    return src, sim, total, None, "dc32"

@cell("W3-36")
def c_w3_36():
    dc = 33
    src, sim, total = w3_block(dc, [0x08] * dc, [0] * dc)
    return src, sim, total, None, "dc33"

@cell("W3-37")
def c_w3_37():
    dc = 40
    src, sim, total = w3_block(dc, [0x08] * dc, [0] * dc)
    return src, sim, total, None, "dc40"

@cell("W3-38")
def c_w3_38():
    dc = 41
    src, sim, total = w3_block(dc, [0x08] * dc, [0] * dc)
    return src, sim, total, None, "dc41"

@cell("W3-39")
def c_w3_39():
    dc = 46
    src, sim, total = w3_block(dc, [0x08] * dc, [0] * dc)
    return src, sim, total, None, "dc46"

@cell("W3-40")
def c_w3_40():
    # sb9 d5000 (sym 0x4F suf113). raw6000.
    dc = 9
    sb, low3, suf, sym = dist_encode(5000)
    assert sb == 9 and sym == 0x4F and suf == 113, f"{sb} {sym:02x} {suf}"
    src, sim, total = w3_block(dc, [sym] * dc, [suf] * dc, raw_n=6000)
    return src, sim, total, None, "sb9 dc9"

# ----- W4 sb0-HUFF + i>=1 + U-sb3 + even-d -----
@cell("W4-41")
def c_w4_41():
    # distHUFF9 sb0, tok9x3F, len9x50, lit1. ds748.
    lit = [0x58]
    tok = [0x3F] * 9
    lb = [50] * 9
    dsym = [0x00] * 9
    dsuf = [0] * 9
    ds = 748
    flags = flags_word(0, 0, 0, 2)
    byte_region = bytes(lit + tok + lb)
    lanes = Lanes()
    forge_huffman_substream(lanes, None, dsym)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 9, 9, 1, 9, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": dsym, "dist_sufs": dsuf}]
    return src, sim, ds, None, "sb0-HUFF dc9"

@cell("W4-42")
def c_w4_42():
    # same as 41 but L7 over-long by 1B (tolerance).
    lit = [0x58]
    tok = [0x3F] * 9
    lb = [50] * 9
    dsym = [0x00] * 9
    dsuf = [0] * 9
    ds = 748
    flags = flags_word(0, 0, 0, 2)
    byte_region = bytes(lit + tok + lb)
    lanes = Lanes()
    forge_huffman_substream(lanes, None, dsym)
    lane_bytes = list(lanes.flush())
    # over-long L7: append 1 zero byte
    lane_bytes[7] = lane_bytes[7] + b"\x00"
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 9, 9, 1, 9, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": dsym, "dist_sufs": dsuf}]
    return src, sim, ds, None, "sb0-HUFF over-long L7"

def w4_pattern_block(tok, lb, dsyms, dsufs, raw_n=100):
    b0_data = raw_prefix_pattern(raw_n)
    b0 = build_raw_block(b0_data)
    ds = len(tok) * 83
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(tok + lb + dsyms)
    lanes = Lanes()
    for i, (sym, suf) in enumerate(zip(dsyms, dsufs)):
        sb = sym >> 3
        if sb:
            lanes.append(i % 8, bits_of_val_lsbfirst(suf, sb))
    lane_bytes = lanes.flush()
    if all(len(x) == 0 for x in lane_bytes):
        region = b""
    else:
        region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, len(tok), len(lb), 0, len(dsyms), byte_region, region)
    src = b0 + blk + b"\xff"
    sim = [{"type": "raw", "data": b0_data},
           {"type": "comp", "ds": ds, "lit": [], "tok": tok, "len_bytes": lb, "dist_syms": dsyms, "dist_sufs": dsufs}]
    return src, sim, raw_n + ds

@cell("W4-43")
def c_w4_43():
    # dc2: dist0 d9 (08 suf0), dist1 d17 (08 suf1). tok2x3F len2x50.
    tok = [0x3F, 0x3F]
    lb = [50, 50]
    dsyms = [0x08, 0x08]
    dsufs = [0, 1]
    src, sim, total = w4_pattern_block(tok, lb, dsyms, dsufs, raw_n=100)
    return src, sim, total, None, "i1 lanes d9/d17"

@cell("W4-44")
def c_w4_44():
    tok = [0x3F] * 3
    lb = [50] * 3
    dsyms = [0x08] * 3
    dsufs = [0, 1, 0]
    src, sim, total = w4_pattern_block(tok, lb, dsyms, dsufs, raw_n=100)
    return src, sim, total, None, "i2 lanes"

@cell("W4-45")
def c_w4_45():
    # U-sb3 d57 (sym18 suf0)
    sb, low3, suf, sym = dist_encode(57)
    assert sb == 3 and sym == 0x18 and suf == 0
    src, sim, total = w4_pattern_block([0x3F], [50], [sym], [suf], raw_n=100)
    return src, sim, total, None, "U-sb3 d57"

@cell("W4-46")
def c_w4_46():
    sb, low3, suf, sym = dist_encode(65)
    assert sb == 3
    src, sim, total = w4_pattern_block([0x3F], [50], [sym], [suf], raw_n=100)
    return src, sim, total, None, "U-sb3 d65"

@cell("W4-47")
def c_w4_47():
    sb, low3, suf, sym = dist_encode(10)
    src, sim, total = w4_pattern_block([0x3F], [50], [sym], [suf], raw_n=100)
    return src, sim, total, None, "even d10"

@cell("W4-48")
def c_w4_48():
    sb, low3, suf, sym = dist_encode(12)
    src, sim, total = w4_pattern_block([0x3F], [50], [sym], [suf], raw_n=100)
    return src, sim, total, None, "even d12"

@cell("W4-49")
def c_w4_49():
    sb, low3, suf, sym = dist_encode(11)
    src, sim, total = w4_pattern_block([0x3F], [50], [sym], [suf], raw_n=100)
    return src, sim, total, None, "odd d11"

@cell("W4-50")
def c_w4_50():
    sb, low3, suf, sym = dist_encode(13)
    src, sim, total = w4_pattern_block([0x3F], [50], [sym], [suf], raw_n=100)
    return src, sim, total, None, "odd d13"

@cell("W4-51")
def c_w4_51():
    sb, low3, suf, sym = dist_encode(100)
    src, sim, total = w4_pattern_block([0x3F], [50], [sym], [suf], raw_n=200)
    return src, sim, total, None, "even d100"

@cell("W4-52")
def c_w4_52():
    # dc2: dist0 sb0 d1 (00), dist1 sb1 d9 (08 suf0). L0 0B, L1 1B.
    tok = [0x3F, 0x3F]
    lb = [50, 50]
    dsyms = [0x00, 0x08]
    dsufs = [0, 0]
    src, sim, total = w4_pattern_block(tok, lb, dsyms, dsufs, raw_n=100)
    return src, sim, total, None, "sb0+sb1 mix"

# ----- W5 framing -----
def w5_base_lanes_dc9():
    # dc9 sb1 suffix 9b (L0 2b, rest 1b), all zero. Returns lane_bytes (8x1B).
    lanes = Lanes()
    for i in range(9):
        lanes.append(i % 8, [0])
    return lanes.flush()

@cell("W5-53")
def c_w5_53():
    dc = 9
    src, sim, total = w3_block(dc, [0x08] * dc, [0] * dc)
    return src, sim, total, None, "ib1 base"

@cell("W5-54")
def c_w5_54():
    # same as 53 but ib0 (final top5=0). Forge index with force_ib=0? build_bitstream_region with force_ib=0 gives index_size max(4,(0+12)//8)=4, fields 7x0b (all 0)? But lane lens are 1, fields with ib0 cannot encode 1 (0 bits). Hmm. To keep fields [1x7] with ib0 impossible (0 bits). Instead, forge normal ib1 region, then patch final byte top5 to 0 (clear bits7:3, keep low3). Decoder will parse ib0, index_size4, payload8? Region12, index4, payload8. Fields with ib0: all 0 (0 bits). Lane starts all 0. Payload8, lane7=8. Suffix? Dist9 sb1 needs bits from lanes (L0..). With ib0, lane starts all 0 (all lanes at 0), lane7=8. Would suffix read from wrong offsets? But S3.3.a should REJECT (ib0 out of range) before use. Good. Pred REJECT.
    dc = 9
    b0_data = bytes([0x42]) * 100
    b0 = build_raw_block(b0_data)
    tok = [0x3F] * dc
    lb = [50] * dc
    dsyms = [0x08] * dc
    dsufs = [0] * dc
    ds = dc * 83
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(tok + lb + dsyms)
    lane_bytes = w5_base_lanes_dc9()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)  # ib1
    # patch final top5 to 0
    region = bytearray(region)
    region[-1] &= 0x07
    region = bytes(region)
    blk, bo, fo = build_compressed_block(ds, flags, dc, dc, 0, dc, byte_region, region)
    src = b0 + blk + b"\xff"
    sim = [{"type": "raw", "data": b0_data},
           {"type": "comp", "ds": ds, "lit": [], "tok": tok, "len_bytes": lb, "dist_syms": dsyms, "dist_sufs": dsufs}]
    return src, sim, 0, None, "ib0"

@cell("W5-55")
def c_w5_55():
    dc = 9
    b0_data = bytes([0x42]) * 100
    b0 = build_raw_block(b0_data)
    tok = [0x3F] * dc
    lb = [50] * dc
    dsyms = [0x08] * dc
    dsufs = [0] * dc
    ds = dc * 83
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(tok + lb + dsyms)
    lane_bytes = w5_base_lanes_dc9()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    region = bytearray(region)
    region[-1] = (region[-1] & 0x07) | (24 << 3)
    region = bytes(region)
    blk, bo, fo = build_compressed_block(ds, flags, dc, dc, 0, dc, byte_region, region)
    src = b0 + blk + b"\xff"
    sim = [{"type": "raw", "data": b0_data},
           {"type": "comp", "ds": ds, "lit": [], "tok": tok, "len_bytes": lb, "dist_syms": dsyms, "dist_sufs": dsufs}]
    return src, sim, 0, None, "ib24"

@cell("W5-56")
def c_w5_56():
    dc = 9
    b0_data = bytes([0x42]) * 100
    b0 = build_raw_block(b0_data)
    tok = [0x3F] * dc
    lb = [50] * dc
    dsyms = [0x08] * dc
    dsufs = [0] * dc
    ds = dc * 83
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(tok + lb + dsyms)
    lane_bytes = w5_base_lanes_dc9()  # 8x1B
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes, force_ib=23)
    blk, bo, fo = build_compressed_block(ds, flags, dc, dc, 0, dc, byte_region, region)
    src = b0 + blk + b"\xff"
    sim = [{"type": "raw", "data": b0_data},
           {"type": "comp", "ds": ds, "lit": [], "tok": tok, "len_bytes": lb, "dist_syms": dsyms, "dist_sufs": dsufs}]
    return src, sim, ds + 100, None, "ib23 small (range-only ACCEPT?)"

@cell("W5-57")
def c_w5_57():
    # region==index (payload0). ib1 index4 region4. All-RAW sb0 large-match (lit1 tok07 len50 ds60).
    lit = [0x58]
    tok = [0x07]
    lb = [50]
    ds = 60
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok + lb)
    # payload0: 8 lanes 0B. ib1 index4 fields 7x0.
    lane_bytes = [b""] * 8
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes, force_ib=1)
    assert len(region) == 4 and pay == 0
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "empty payload"

@cell("W5-58")
def c_w5_58():
    lit = [0x58]
    tok = [0x07]
    lb = [50]
    ds = 60
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok + lb)
    lane_bytes = [b"\x00"] + [b""] * 7  # L0 1B, rest 0. Payload1.
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)  # ib1
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "unused nonempty"

@cell("W5-59")
def c_w5_59():
    # dc8 sb1, L0-6 1B, L7 0B (payload7). B0raw100B, B1 tok8 len8 dist8. ds664.
    dc = 8
    b0_data = bytes([0x42]) * 100
    b0 = build_raw_block(b0_data)
    tok = [0x3F] * dc
    lb = [50] * dc
    dsyms = [0x08] * dc
    dsufs = [0] * dc
    ds = dc * 83
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(tok + lb + dsyms)
    lanes = Lanes()
    for i in range(dc):
        lanes.append(i % 8, [0])
    lane_bytes = lanes.flush()  # L0-7 1B each (8B). Need L7 0B: drop L7 byte (but L7 has 1b! Forcing 0B loses bit. To forge L7 0B with 1b needed, truncate: L7 bits [0] but flush to 0B? flush gives 1B. Override to 0B (drop bit). Payload7.
    lane_bytes = list(lane_bytes)
    lane_bytes[7] = b""
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)  # fields [1x7], L7=0
    blk, bo, fo = build_compressed_block(ds, flags, dc, dc, 0, dc, byte_region, region)
    src = b0 + blk + b"\xff"
    sim = [{"type": "raw", "data": b0_data},
           {"type": "comp", "ds": ds, "lit": [], "tok": tok, "len_bytes": lb, "dist_syms": dsyms, "dist_sufs": dsufs}]
    return src, sim, 0, None, "F-lane7 zero need"

@cell("W5-60")
def c_w5_60():
    dc = 8
    b0_data = bytes([0x42]) * 100
    b0 = build_raw_block(b0_data)
    tok = [0x3F] * dc
    lb = [50] * dc
    dsyms = [0x08] * dc
    dsufs = [0] * dc
    ds = dc * 83
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(tok + lb + dsyms)
    lanes = Lanes()
    for i in range(dc):
        lanes.append(i % 8, [0])
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, dc, dc, 0, dc, byte_region, region)
    src = b0 + blk + b"\xff"
    sim = [{"type": "raw", "data": b0_data},
           {"type": "comp", "ds": ds, "lit": [], "tok": tok, "len_bytes": lb, "dist_syms": dsyms, "dist_sufs": dsufs}]
    return src, sim, ds + 100, None, "F-lane7 ok"

@cell("W5-61")
def c_w5_61():
    # payload4, fields [1x7] sum7>4. All-RAW sb0 large-match (no lane needs) to isolate framing.
    lit = [0x58]
    tok = [0x07]
    lb = [50]
    ds = 60
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok + lb)
    lane_bytes = [b"\x00"] * 4 + [b""] * 4  # L0-3 1B, L4-7 0B? Payload4. But fields need [1x7] (L0-6 1B). Our lane_bytes L4-6 0B, not 1B. To get fields [1x7] with payload4, need L0-6 1B each (7B) + L7? Payload7, not 4. Contradiction: fields sum7 + L7 implies payload>=7. To get payload4 with fields sum7, need L0-6 lens summing 7 but payload4? Impossible (payload = sum0..6 + L7, L7>=0, so payload>=7). So cannot forge payload4 with fields [1x7] via build_bitstream_region (which derives fields from lens). Must forge manually: payload4B + index4B with fields [1x7] (lying). Build manually.
    payload = b"\x00" * 4
    # index4B ib1 fields 7x1b value1: bits 7x1 = 7 ones. Pack LSB-first into 4B (32b), first 7 bits 1, rest 0. Final top5=1.
    idx = bytearray(4)
    for pos in range(7):
        idx[pos // 8] |= (1 << (pos % 8))
    idx[-1] |= (1 << 3)
    region = payload + bytes(idx)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "F-lane7 overflow"

@cell("W5-62")
def c_w5_62():
    # region32 (payload28 index4 ib1). L0 1B (1b suf), L1-6 0B, L7 27B zeros. B0pattern100, B1 tok1 d9.
    b0_data = raw_prefix_pattern(100)
    b0 = build_raw_block(b0_data)
    tok = [0x3F]
    lb = [50]
    dsyms = [0x08]
    dsufs = [0]
    ds = 83
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(tok + lb + dsyms)
    lane_bytes = [b"\x00", b"", b"", b"", b"", b"", b"", b"\x00" * 27]
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes, force_ib=1)
    assert len(region) == 32, f"{len(region)} {ib} {idxsz} {pay}"
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 0, 1, byte_region, region)
    src = b0 + blk + b"\xff"
    sim = [{"type": "raw", "data": b0_data},
           {"type": "comp", "ds": ds, "lit": [], "tok": tok, "len_bytes": lb, "dist_syms": dsyms, "dist_sufs": dsufs}]
    return src, sim, ds + 100, None, "framing32"

@cell("W5-63")
def c_w5_63():
    dc = 9
    b0_data = bytes([0x42]) * 100
    b0 = build_raw_block(b0_data)
    tok = [0x3F] * dc
    lb = [50] * dc
    dsyms = [0x08] * dc
    dsufs = [0] * dc
    ds = dc * 83
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(tok + lb + dsyms)
    lane_bytes = w5_base_lanes_dc9()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes, force_ib=17)
    blk, bo, fo = build_compressed_block(ds, flags, dc, dc, 0, dc, byte_region, region)
    src = b0 + blk + b"\xff"
    sim = [{"type": "raw", "data": b0_data},
           {"type": "comp", "ds": ds, "lit": [], "tok": tok, "len_bytes": lb, "dist_syms": dsyms, "dist_sufs": dsufs}]
    return src, sim, ds + 100, None, "sum16 ib17"

@cell("W5-64")
def c_w5_64():
    b0_data = raw_prefix_pattern(100)
    b0 = build_raw_block(b0_data)
    tok = [0x3F]
    lb = [50]
    dsyms = [0x08]
    dsufs = [0]
    ds = 83
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(tok + lb + dsyms)
    lane_bytes = [b"\x00", b"", b"", b"", b"", b"", b"", b"\x00" * 19]
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes, force_ib=1)
    assert len(region) == 24, f"{len(region)} {ib} {idxsz} {pay}"
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 0, 1, byte_region, region)
    src = b0 + blk + b"\xff"
    sim = [{"type": "raw", "data": b0_data},
           {"type": "comp", "ds": ds, "lit": [], "tok": tok, "len_bytes": lb, "dist_syms": dsyms, "dist_sufs": dsufs}]
    return src, sim, ds + 100, None, "sum24 region"

# ----- W6 count-crossing + H2 -----
@cell("W6-65")
def c_w6_65():
    # litHUFF40 (all 41), tok10xC0, len10 (9x01 +1x00). ds60.
    lit_vals = [0x41] * 40
    tok = [0xC0] * 10
    lb = [0x01] * 9 + [0x00]
    ds = 60
    flags = flags_word(2, 0, 0, 0)
    byte_region = bytes(tok + lb)  # litHUFF 0B + tokRAW 10B + lenRAW 10B
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lit_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 10, 10, 40, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit_vals, "tok": tok, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "litHUFF40"

@cell("W6-66")
def c_w6_66():
    lit_vals = [0x41] * 41
    tok = [0xC0] * 10
    lb = [0x01] * 10
    ds = 61
    flags = flags_word(2, 0, 0, 0)
    byte_region = bytes(tok + lb)
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lit_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 10, 10, 41, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit_vals, "tok": tok, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "litHUFF41"

@cell("W6-67")
def c_w6_67():
    # distHUFF16 sb1 (08x16) suf0, tok16x3F, len16x50, B0raw100B. B1 ds1328 total1428.
    dc = 16
    b0_data = bytes([0x42]) * 100
    b0 = build_raw_block(b0_data)
    tok = [0x3F] * dc
    lb = [50] * dc
    dsym = [0x08] * dc
    dsuf = [0] * dc
    ds = dc * 83
    flags = flags_word(0, 0, 0, 2)
    byte_region = bytes(tok + lb)  # distHUFF 0B
    lanes = Lanes()
    forge_huffman_substream(lanes, None, dsym)
    for i, suf in enumerate(dsuf):
        lanes.append(i % 8, bits_of_val_lsbfirst(suf, 1))
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, dc, dc, 0, dc, byte_region, region)
    src = b0 + blk + b"\xff"
    sim = [{"type": "raw", "data": b0_data},
           {"type": "comp", "ds": ds, "lit": [], "tok": tok, "len_bytes": lb, "dist_syms": dsym, "dist_sufs": dsuf}]
    return src, sim, ds + 100, None, "distHUFF16"

@cell("W6-68")
def c_w6_68():
    dc = 17
    b0_data = bytes([0x42]) * 100
    b0 = build_raw_block(b0_data)
    tok = [0x3F] * dc
    lb = [50] * dc
    dsym = [0x08] * dc
    dsuf = [0] * dc
    ds = dc * 83
    flags = flags_word(0, 0, 0, 2)
    byte_region = bytes(tok + lb)
    lanes = Lanes()
    forge_huffman_substream(lanes, None, dsym)
    for i, suf in enumerate(dsuf):
        lanes.append(i % 8, bits_of_val_lsbfirst(suf, 1))
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, dc, dc, 0, dc, byte_region, region)
    src = b0 + blk + b"\xff"
    sim = [{"type": "raw", "data": b0_data},
           {"type": "comp", "ds": ds, "lit": [], "tok": tok, "len_bytes": lb, "dist_syms": dsym, "dist_sufs": dsuf}]
    return src, sim, ds + 100, None, "distHUFF17"

@cell("W6-69")
def c_w6_69():
    # lit-first RAW: lit2 (X,Y), tok47 (lit1 len esc), len1(50 match59). ds61.
    lit = [0x58, 0x59]
    tok = [0x47]
    lb = [50]
    ds = 61
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok + lb)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 2, 0, byte_region, b"")
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "lit-first RAW"

@cell("W6-70")
def c_w6_70():
    lit_vals = [0x58, 0x59]
    tok_vals = [0x47]
    lb = [50]
    ds = 61
    flags = flags_word(2, 2, 0, 0)
    byte_region = bytes(lb)
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lit_vals)
    forge_huffman_substream(lanes, None, tok_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 2, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit_vals, "tok": tok_vals, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "lit-first HUFF"

@cell("W6-71")
def c_w6_71():
    lit = [0x58]
    tok = [0xFF]
    ds = 60
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 0, 1, 0, byte_region, b"")
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": [], "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "C14 vs C16"

@cell("W6-72")
def c_w6_72():
    lit = [0x58]
    tok = [0xC0]
    ds = 60
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 0, 1, 0, byte_region, b"")
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": [], "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "C16 before C15"

@cell("W6-73")
def c_w6_73():
    lit = [0x58]
    tok = [0x40]
    ds = 60
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 0, 1, 0, byte_region, b"")
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": [], "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "C15 alone"

@cell("W6-74")
def c_w6_74():
    lit = [0x58]
    tok = [0x3F]
    lb = [50]
    ds = 84
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok + lb)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, b"")
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "C14 alone"

@cell("W6-75")
def c_w6_75():
    # tok0 00, tok1 7F (lit1 new len esc), len1(50), dist1 d100 (1B suf5). lit1. ds87.
    lit = [0x58]
    tok = [0x00, 0x7F]
    lb = [50]
    sb, low3, suf, sym = dist_encode(100)
    dsyms = [sym]
    dsufs = [suf]
    ds = 87
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok + lb + dsyms)
    lanes = Lanes()
    lanes.append(0, bits_of_val_lsbfirst(suf, sb))
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 2, 1, 1, 1, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": dsyms, "dist_sufs": dsufs}]
    return src, sim, 0, None, "C13+C15"

@cell("W6-76")
def c_w6_76():
    lit = [0x58]
    tok = [0x00, 0xFF]
    sb, low3, suf, sym = dist_encode(100)
    dsyms = [sym]
    dsufs = [suf]
    ds = 87
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok + dsyms)  # len0
    lanes = Lanes()
    lanes.append(0, bits_of_val_lsbfirst(suf, sb))
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 2, 0, 1, 1, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": [], "dist_syms": dsyms, "dist_sufs": dsufs}]
    return src, sim, 0, None, "C13+C16"

@cell("W6-77")
def c_w6_77():
    lit = [0x58]
    tok = [0x00, 0xC0]
    ds = 60
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok)
    blk, bo, fo = build_compressed_block(ds, flags, 2, 0, 1, 0, byte_region, b"")
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": [], "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "C15+C16"

@cell("W6-78")
def c_w6_78():
    lit = [0x58]
    tok = [0x3F]
    lb = [50]
    sb, low3, suf, sym = dist_encode(100)
    dsyms = [sym]
    dsufs = [suf]
    ds = 84
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok + lb + dsyms)
    lanes = Lanes()
    lanes.append(0, bits_of_val_lsbfirst(suf, sb))
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 1, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": dsyms, "dist_sufs": dsufs}]
    return src, sim, 0, None, "C13 bounds"

@cell("W6-79")
def c_w6_79():
    lit = [0x58, 0x59]
    tok = [0x07]
    lb = [50]
    ds = 60
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok + lb)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 2, 0, byte_region, b"")
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "C18 RAW"

@cell("W6-80")
def c_w6_80():
    lit = [0x58]
    tok = [0x07, 0x07]
    lb = [50, 50]
    dsyms = [0x00, 0x00]
    dsufs = [0, 0]
    ds = 119
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok + lb + dsyms)
    blk, bo, fo = build_compressed_block(ds, flags, 2, 2, 1, 2, byte_region, b"")
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": dsyms, "dist_sufs": dsufs}]
    return src, sim, 0, None, "C19"

@cell("W6-81")
def c_w6_81():
    lit = [0x58, 0x41, 0x42, 0x43]
    tok = [0xC7]
    lb = [0x00, 50, 0x00]  # lit extra0 (lit3), len extra50 (match59), leftover 00
    ds = 63
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok + lb)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 3, 4, 0, byte_region, b"")
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "C20"

@cell("W6-82")
def c_w6_82():
    lit_vals = [0x58, 0x59]
    tok = [0x07]
    lb = [50]
    ds = 60
    flags = flags_word(2, 0, 0, 0)
    byte_region = bytes(tok + lb)  # litHUFF 0B
    lanes = Lanes()
    forge_huffman_substream(lanes, None, lit_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 2, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit_vals, "tok": tok, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, 0, None, "C18 HUFF"

@cell("W6-83")
def c_w6_83():
    lit = [0x58] + [0x41] * 4
    tok = [0xCF]
    lb = [0x01, 50]
    ds = 64
    flags = flags_word(0, 0, 0, 0)
    byte_region = bytes(lit + tok + lb)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 2, 5, 0, byte_region, b"")
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "rep1 bothesc"

@cell("W6-84")
def c_w6_84():
    lit = [0x58]
    tok_vals = [0x07]
    lb = [50]
    ds = 60
    flags = flags_word(0, 2, 0, 0)
    byte_region = bytes(lit + lb)  # tokHUFF 0B
    lanes = Lanes()
    forge_huffman_substream(lanes, None, tok_vals)
    lane_bytes = lanes.flush()
    region, ib, idxsz, pay = build_bitstream_region(lane_bytes)
    blk, bo, fo = build_compressed_block(ds, flags, 1, 1, 1, 0, byte_region, region)
    src = blk + b"\xff"
    sim = [{"type": "comp", "ds": ds, "lit": lit, "tok": tok_vals, "len_bytes": lb, "dist_syms": [], "dist_sufs": []}]
    return src, sim, ds, None, "dc0-rep0 HUFF"

def run_cell(cid, do_apple=True):
    fn = CELLSPEC[cid]
    src, sim_blocks, pred_ret, pred_bytes_hint, desc = fn()
    # sim pred bytes (own model)
    sim_out = b""
    sim_msg = "no-sim"
    sim_checks = []
    if sim_blocks:
        try:
            # skip huge sim for W0-04 (16M) — simulate but cap? 16M ok in python (16M appends ~16M loops, slow). Optimize: for W0-04 use formula.
            if cid == "W0-04":
                sim_out = b"A" * 16777216
                sim_msg = "OK (formula)"
            else:
                sim_out, sim_checks, sim_msg = simulate_stream(sim_blocks)
        except Exception as e:
            sim_msg = f"SIM-EXC {e}"
    else:
        if cid in ("W0-01", "W0-08"):
            sim_msg = "framing (no replay)"
        elif cid in ("W0-02", "W0-03"):
            # raw sim
            if sim_blocks:
                sim_out, sim_checks, sim_msg = simulate_stream(sim_blocks)
    # write src bin
    with open(os.path.join(CELLS, f"{cid}.bin"), "wb") as f:
        f.write(src)
    # apple decode
    meas_ret, meas_out, meas_prefix = (None, b"", b"")
    if do_apple:
        meas_ret, meas_out, meas_prefix = apple_decode(src)
    # compare
    pred_ok = (pred_ret != 0)
    meas_ok = (meas_ret != 0) if meas_ret is not None else None
    # for W0-01 empty: pred_ret0 but ACCEPT-empty. meas_ret0 matches (both 0). Mark match.
    if cid == "W0-01":
        match = (meas_ret == 0)
    else:
        match = (pred_ok == meas_ok) and (meas_ret == pred_ret if pred_ok else True)
        if pred_ok and meas_ok and sim_blocks and cid != "W0-04":
            # byte compare sim vs meas (pred bytes = sim)
            match = match and (sim_out == meas_out)
    rec = {
        "cid": cid, "desc": desc, "src_len": len(src),
        "pred_ret": pred_ret, "meas_ret": meas_ret,
        "sim_msg": sim_msg, "sim_len": len(sim_out),
        "meas_len": len(meas_out),
        "sim_head": sim_out[:64].hex() if sim_out else "",
        "meas_head": meas_out[:64].hex() if meas_out else "",
        "meas_prefix": meas_prefix[:64].hex() if meas_prefix else "",
        "match": match,
    }
    return rec, src, sim_out, meas_out

def main(argv):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("cells", nargs="*", help="cell ids or wave prefixes (e.g., W0)")
    ap.add_argument("--no-apple", action="store_true")
    ap.add_argument("--log", default=None)
    args = ap.parse_args(argv)
    wanted = []
    if not args.cells:
        wanted = sorted(CELLSPEC.keys())
    else:
        for pat in args.cells:
            if pat in CELLSPEC:
                wanted.append(pat)
            else:
                wanted.extend(sorted(c for c in CELLSPEC if c.startswith(pat)))
    recs = []
    for cid in wanted:
        try:
            rec, src, sim_out, meas_out = run_cell(cid, do_apple=not args.no_apple)
        except Exception as e:
            import traceback
            rec = {"cid": cid, "exc": f"{e}\n{traceback.format_exc()}", "match": False}
        recs.append(rec)
        status = "MATCH" if rec.get("match") else "DIFF"
        print(f"{rec['cid']} {status} pred={rec.get('pred_ret')} meas={rec.get('meas_ret')} src={rec.get('src_len')} sim={rec.get('sim_msg','')} {rec.get('meas_head','')[:64]}", flush=True)
        if "exc" in rec:
            print(rec["exc"])
    if args.log:
        with open(args.log, "w") as f:
            json.dump(recs, f, indent=1)
    # summary
    n = len(recs)
    m = sum(1 for r in recs if r.get("match"))
    print(f"SUMMARY {m}/{n} match")
    return 0 if m == n else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

