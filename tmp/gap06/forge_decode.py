#!/usr/bin/env python3
"""GAP-06 forge + Apple-decode harness. Own forges, Apple oracle via dlopen."""
import ctypes, ctypes.util, sys, os, struct, hashlib

LOGDIR = os.path.dirname(os.path.abspath(__file__)) + "/logs"
os.makedirs(LOGDIR, exist_ok=True)

# --- dlopen Apple libcompression ---
def load_lib():
    for cand in ("/usr/lib/libcompression.dylib", "libcompression.dylib",
                 ctypes.util.find_library("compression")):
        if not cand:
            continue
        try:
            lib = ctypes.CDLL(cand)
            lib.compression_decode_buffer
            print(f"lib: {cand}", flush=True)
            return lib
        except Exception as e:
            continue
    # fallback: current process symbols
    lib = ctypes.CDLL(None)
    lib.compression_decode_buffer  # raises if missing
    print("lib: None (process)", flush=True)
    return lib

LIB = load_lib()
LZMESH = 0xE05
LIB.compression_decode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t,
    ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
LIB.compression_decode_buffer.restype = ctypes.c_size_t
LIB.compression_encode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t,
    ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
LIB.compression_encode_buffer.restype = ctypes.c_size_t
LIB.compression_decode_scratch_buffer_size.argtypes = [ctypes.c_int]
LIB.compression_decode_scratch_buffer_size.restype = ctypes.c_size_t

def dec(src: bytes, cap: int):
    dst = ctypes.create_string_buffer(cap if cap > 0 else 1)
    sbuf = ctypes.create_string_buffer(src, len(src)) if len(src) else None
    sptr = ctypes.cast(sbuf, ctypes.c_char_p) if sbuf else None
    # keep refs alive during call
    r = LIB.compression_decode_buffer(dst, cap, sptr, len(src), None, LZMESH)
    return r, bytes(dst.raw[:r]) if r else b"", dst

def enc(src: bytes, alg=LZMESH):
    cap = len(src) + 2048
    dst = ctypes.create_string_buffer(cap)
    sbuf = ctypes.create_string_buffer(src, len(src)) if len(src) else None
    sptr = ctypes.cast(sbuf, ctypes.c_char_p) if sbuf else None
    r = LIB.compression_encode_buffer(dst, cap, sptr, len(src), None, alg)
    return r, bytes(dst.raw[:r]) if r else b""

# --- builders ---
RAW, REPEAT, HUFFMAN = 0, 1, 2
def build_comp(ds, lit_mode, lit_pay: bytes, lit_cnt,
               tok_mode, tok_pay: bytes, tok_cnt,
               len_mode, len_pay: bytes, len_cnt,
               dist_mode, dist_pay: bytes, dist_cnt,
               bitstream=b"", bo_o=None, fo_o=None, hi=0):
    def contrib(mode, pay, cnt):
        if mode == RAW:
            return pay  # caller ensures len==cnt (0→b'')
        if mode == REPEAT:
            return pay[:1] if cnt else b""
        return b""
    region = contrib(lit_mode, lit_pay, lit_cnt) + contrib(tok_mode, tok_pay, tok_cnt) \
        + contrib(len_mode, len_pay, len_cnt) + contrib(dist_mode, dist_pay, dist_cnt)
    bo = 9 + len(region) if bo_o is None else bo_o
    fo = bo + len(bitstream) if fo_o is None else fo_o
    flags = (lit_mode & 7) | ((tok_mode & 7) << 3) | ((len_mode & 7) << 6) | ((dist_mode & 7) << 9) | ((hi & 15) << 12)
    blk = struct.pack("<B I H H", 1, ds & 0xFFFFFFFF, bo & 0xFFFF, fo & 0xFFFF) \
        + region + bitstream \
        + struct.pack("<H H H H H", flags & 0xFFFF, tok_cnt & 0xFFFF, len_cnt & 0xFFFF,
                      lit_cnt & 0xFFFF, dist_cnt & 0xFFFF)
    return blk

def build_raw(ds, data: bytes):
    return struct.pack("<B I", 0, ds & 0xFFFFFFFF) + data

def len_extra(value: int) -> bytes:
    """encode length escape extra for value (value>=esc). returns 1 or 5 bytes."""
    if value < 255:
        return bytes([value])
    return b"\xff" + struct.pack("<I", value & 0xFFFFFFFF)

def hx(b: bytes, n=64):
    h = b[:n].hex(" ")
    return h + (" …" if len(b) > n else "") + f" (len {len(b)})"

results = []
def run(cell, src: bytes, cap: int, pred_ret, note=""):
    try:
        r, out = dec(src, cap)[:2]
    except Exception as e:
        r, out = f"EXC {e}", b""
    ok = (r == pred_ret)
    results.append((cell, pred_ret, r, ok, len(src), cap, hashlib.sha256(out).hexdigest()[:16] if isinstance(r,int) and r else "-"))
    print(f"{cell}: pred={pred_ret} meas={r} {'OK' if ok else 'MISS'} srclen={len(src)} cap={cap} outlen={r if isinstance(r,int) else '?'} sha={results[-1][6]} {note}", flush=True)
    with open(f"{LOGDIR}/{cell}.bin", "wb") as f:
        f.write(src)
    with open(f"{LOGDIR}/{cell}.out", "wb") as f:
        f.write(out if isinstance(r,int) and r else b"")
    return r, out

def V0():
    return build_comp(15, RAW, b"A", 1, RAW, b"\x07", 1, RAW, b"\x05", 1, RAW, b"", 0) + b"\xff"

def main():
    only = set(sys.argv[1:]) if len(sys.argv) > 1 else None
    def want(c): return (only is None) or (c in only)
    print(f"dec_scratch={LIB.compression_decode_scratch_buffer_size(LZMESH)}", flush=True)

    # ---- R1 ----
    if want("R1-01"): run("R1-01", V0(), 64, 15)
    if want("R1-02"):
        b = build_comp(15, RAW, b"A", 1, RAW, b"\x00", 1, RAW, b"", 0, RAW, b"", 0) + b"\xff"
        run("R1-02", b, 64, 0)
    if want("R1-03"):
        b = build_comp(3, RAW, b"A", 1, RAW, b"\x00", 1, RAW, b"", 0, RAW, b"", 0) + b"\xff"
        run("R1-03", b, 64, 0)
    if want("R1-04"):
        b = build_comp(21, RAW, b"A", 1, RAW, b"\x00"*10, 10, RAW, b"", 0, RAW, b"", 0) + b"\xff"
        run("R1-04", b, 64, 21)
    if want("R1-05"):
        b = build_comp(19, RAW, b"A", 1, RAW, b"\x00"*9, 9, RAW, b"", 0, RAW, b"", 0) + b"\xff"
        run("R1-05", b, 64, 0)
    if want("R1-06"):
        b = build_comp(16, RAW, b"A", 1, RAW, b"\x01"*5, 5, RAW, b"", 0, RAW, b"", 0) + b"\xff"
        run("R1-06", b, 64, 16)
    if want("R1-07"):
        b = build_comp(13, RAW, b"A", 1, RAW, b"\x01"*4, 4, RAW, b"", 0, RAW, b"", 0) + b"\xff"
        run("R1-07", b, 64, 0)
    if want("R1-08"):
        b = build_comp(20, RAW, b"A", 1, RAW, b"\x20", 1, RAW, b"", 0, RAW, b"\x01", 1) + b"\xff"
        run("R1-08", b, 64, 0)
    if want("R1-09"):
        b = build_comp(17, RAW, b"A", 1, RAW, b"\x07\x20", 2, RAW, b"\x05", 1, RAW, b"\x07", 1) + b"\xff"
        run("R1-09", b, 64, 17)
    if want("R1-10"):
        b = build_comp(20, RAW, b"A", 1, RAW, b"\x00\x20", 2, RAW, b"", 0, RAW, b"\x07", 1) + b"\xff"
        run("R1-10", b, 64, 0)
    if want("R1-11"):
        b = build_comp(20, RAW, b"A", 1, RAW, b"\x80", 1, RAW, b"", 0, RAW, b"", 0) + b"\xff"
        run("R1-11", b, 64, 0)
    if want("R1-12"):
        b = build_comp(17, RAW, b"ABC", 3, RAW, b"\x87", 1, RAW, b"\x05", 1, RAW, b"", 0) + b"\xff"
        run("R1-12", b, 64, 17)
    if want("R1-13"):
        b = build_comp(20, RAW, b"A", 1, RAW, b"\xc0", 1, RAW, b"", 0, RAW, b"", 0) + b"\xff"
        run("R1-13", b, 64, 0)
    if want("R1-14"):
        b = build_comp(20, RAW, b"A", 1, RAW, b"\xc0", 1, RAW, b"\xff", 1, RAW, b"", 0) + b"\xff"
        run("R1-14", b, 64, 0)
    if want("R1-15"):
        b = build_comp(30, RAW, b"A"*6, 6, RAW, b"\xc7", 1, RAW, b"\x02", 1, RAW, b"", 0) + b"\xff"
        run("R1-15", b, 64, 0)
    if want("R1-16"):
        b = build_comp(20, RAW, b"A", 1, RAW, b"\xa0", 1, RAW, b"", 0, RAW, b"\x07", 1) + b"\xff"
        run("R1-16", b, 64, 0)
    if want("R1-17"):
        b = build_comp(20, RAW, b"A", 1, RAW, b"\xe0", 1, RAW, b"", 0, RAW, b"\x07", 1) + b"\xff"
        run("R1-17", b, 64, 0)
    if want("R1-18"):
        b = build_comp(20, RAW, b"A", 1, RAW, b"\xc7", 1, RAW, b"\x0a", 1, RAW, b"", 0) + b"\xff"
        run("R1-18", b, 64, 0)
    if want("R1-19"):
        b = build_comp(20, RAW, b"A", 1, RAW, b"\x20", 1, RAW, b"", 0, RAW, b"", 0) + b"\xff"
        run("R1-19", b, 64, 0)
    if want("R1-20"):
        b = build_comp(30, RAW, b"A", 1, RAW, b"\x20\x20", 2, RAW, b"", 0, RAW, b"\x00", 1) + b"\xff"
        run("R1-20", b, 64, 0)
    if want("R1-21"):
        b = build_comp(19, RAW, b"A", 1, RAW, b"\x07\x00\x20", 3, RAW, b"\x05", 1, RAW, b"\x07", 1) + b"\xff"
        run("R1-21", b, 64, 19)
    if want("R1-22"): run("R1-22", V0(), 10, 10)
    if want("R1-23"): run("R1-23", V0(), 15, 15)
    if want("R1-24"): run("R1-24", V0(), 16, 15)
    if want("R1-25"):
        b = build_comp(20, RAW, b"", 0, RAW, b"\x00", 1, RAW, b"", 0, RAW, b"", 0) + b"\xff"
        run("R1-25", b, 64, 0)
    if want("R1-26"):
        b = build_comp(20, RAW, b"A", 1, RAW, b"\x2a", 1, RAW, b"", 0, RAW, b"\x07", 1) + b"\xff"
        run("R1-26", b, 64, 0)
    if want("R1-27"):
        b = build_comp(19, RAW, b"A", 1, RAW, b"\x07\x00\x20", 3, RAW, b"\x05", 1, RAW, b"\x07", 1) + b"\xff"
        run("R1-27", b, 18, 18)
    if want("R1-28"):
        b = build_comp(17, RAW, b"A"*5, 5, RAW, b"\x87", 1, RAW, b"\x05", 1, RAW, b"", 0) + b"\xff"
        run("R1-28", b, 64, 0)
    if want("R1-29"):
        b = build_comp(39, RAW, b"A", 1, RAW, b"\x3f", 1, RAW, b"\x05", 1, RAW, b"\x00\x00", 2) + b"\xff"
        run("R1-29", b, 64, 0)
    if want("R1-30"):
        b = build_comp(15, RAW, b"A", 1, RAW, b"\x07", 1, RAW, b"\x05\x00", 2, RAW, b"", 0) + b"\xff"
        run("R1-30", b, 64, 0)

    # ---- R2 ----
    def rep_block(R):
        runlen = R - 1
        extra = runlen - 3
        le = len_extra(extra)
        return build_comp(R + 2, REPEAT, b"A", R, RAW, b"\xc0", 1, RAW, le, len(le), RAW, b"", 0) + b"\xff"
    if want("R2-01"): run("R2-01", rep_block(100), 4096, 102)
    if want("R2-02"): run("R2-02", rep_block(1000), 4096, 1002)
    if want("R2-03"): run("R2-03", rep_block(62816), 70000, 62818)
    if want("R2-04"): run("R2-04", rep_block(62817), 70000, 62819)
    if want("R2-05"): run("R2-05", rep_block(62880), 70000, 62882)
    if want("R2-06"): run("R2-06", rep_block(62881), 70000, 0)
    if want("R2-07"): run("R2-07", rep_block(65534), 70000, 0)
    if want("R2-08"): run("R2-08", rep_block(65535), 70000, 0)
    if want("R2-09"):
        R = 1000
        le = len_extra(R - 1 - 3)
        b = build_comp(R + 2, RAW, b"A"*R, R, RAW, b"\xc0", 1, RAW, le, len(le), RAW, b"", 0) + b"\xff"
        run("R2-09", b, 4096, 0)
    if want("R2-10"):
        R = 100
        # lit run 99: extra 96; len esc: extra 50 → code 57 → L59
        b = build_comp(159, RAW, b"A"*R, R, RAW, b"\xc7", 1, RAW, bytes([96, 50]), 2, RAW, b"", 0) + b"\xff"
        run("R2-10", b, 4096, 159)
    if want("R2-11"):
        R = 40000
        le1 = len_extra(R - 1 - 3)
        blk1 = build_comp(R + 2, REPEAT, b"A", R, RAW, b"\xc0", 1, RAW, le1, len(le1), RAW, b"", 0)
        le2 = len_extra(R - 3)
        blk2 = build_comp(R + 2, REPEAT, b"B", R, RAW, b"\xc0", 1, RAW, le2, len(le2), RAW, b"", 0)
        run("R2-11", blk1 + blk2 + b"\xff", 90000, 80004)
    if want("R2-12"): run("R2-12", rep_block(62816), 100000, 62818)
    if want("R2-13"): run("R2-13", V0(), 1 << 20, 15)
    if want("R2-14"): run("R2-14", rep_block(65534), 70000, 0)
    if want("R2-15"):
        b = build_comp(20, RAW, b"A", 1, RAW, b"\x20", 1, RAW, b"", 0, RAW, b"\x01", 1) + b"\xff"
        run("R2-15", b, 64, 0)
    if want("R2-16"): run("R2-16", b"\x02", 1024, 0)
    if want("R2-17"):
        b = build_comp(20, HUFFMAN, b"", 1, RAW, b"\x00", 1, RAW, b"", 0, RAW, b"", 0) + b"\xff"
        run("R2-17", b, 64, 0)
    if want("R2-18"):
        b = build_comp(20, HUFFMAN, b"", 1, RAW, b"\x00", 1, RAW, b"", 0, RAW, b"", 0,
                       bitstream=b"\x00"*16) + b"\xff"
        run("R2-18", b, 64, 0)

    # ---- R3 ----
    if want("R3-01"): run("R3-01", V0(), 64, 15)
    if want("R3-02"):
        b = build_comp(15, RAW, b"A", 1, RAW, b"\x07", 1, RAW, b"\x05", 1, RAW, b"", 0)
        run("R3-02", b, 64, 0)
    if want("R3-03"):
        b = build_comp(15, RAW, b"A", 1, RAW, b"\x07", 1, RAW, b"\x05", 1, RAW, b"", 0,
                       fo_o=13) + b"\xff"
        run("R3-03", b, 64, 0)
    if want("R3-04"):
        b = build_comp(15, RAW, b"A", 1, RAW, b"\x07", 1, RAW, b"\x05", 1, RAW, b"", 0,
                       fo_o=0xFFFF) + b"\xff"
        run("R3-04", b, 64, 0)
    if want("R3-05"): run("R3-05", build_raw(5, b"ABCDE") + b"\xff", 64, 5)
    if want("R3-06"): run("R3-06", build_raw(0, b"") + b"\xff", 64, 0)
    if want("R3-07"): run("R3-07", build_raw(10, b"ABCDE") + b"\xff", 64, 0)
    if want("R3-08"): run("R3-08", build_raw(100, b"Q"*100) + b"\xff", 256, 100)
    if want("R3-09"): run("R3-09", build_raw(100, b"Q"*99 + b"\xff"), 256, 0)
    if want("R3-10"):
        # ib=23: last byte top5 = 23 → 0xB8 | low3. region 22B.
        bs = b"\x00"*21 + bytes([(23 << 3) | 0x7])
        b = build_comp(20, HUFFMAN, b"", 1, RAW, b"\x00", 1, RAW, b"", 0, RAW, b"", 0,
                       bitstream=bs) + b"\xff"
        run("R3-10", b, 64, 0)
    if want("R3-11"): run("R3-11", build_raw(10, b"A"*10) + b"\x02", 5, 5)
    if want("R3-12"): run("R3-12", build_raw(10, b"A"*10) + b"\x02", 20, 0)
    if want("R3-13"): run("R3-13", V0(), 5, 5)
    if want("R3-14"):
        b = build_comp(15, RAW, b"A", 1, RAW, b"\x07", 1, RAW, b"\x05", 1, RAW, b"", 0,
                       bo_o=8) + b"\xff"
        run("R3-14", b, 64, 0)
    if want("R3-15"):
        b = build_comp(15, RAW, b"A", 1, RAW, b"\x07", 1, RAW, b"\x05", 1, RAW, b"", 0,
                       bo_o=13) + b"\xff"
        run("R3-15", b, 64, 0)
    if want("R3-16"):
        b = build_comp(0, RAW, b"A", 1, RAW, b"\x07", 1, RAW, b"\x05", 1, RAW, b"", 0) + b"\xff"
        run("R3-16", b, 64, 0)

    # ---- R4 (encode surveys + clamps + dist-huff attempt) ----
    if want("R4-01"):
        import random
        rnd = random.Random(42)
        txt = (b"the quick brown fox jumps over the lazy dog. " * 20000)[:1 << 20]
        er, ebytes = enc(txt)
        with open(f"{LOGDIR}/R4-01.enc", "wb") as f: f.write(ebytes)
        dr, dout = dec(ebytes, len(txt))[:2]
        ok = (dr == len(txt) and dout == txt)
        results.append(("R4-01", "roundtrip", dr, ok, er, len(txt), hashlib.sha256(dout).hexdigest()[:16] if dr else "-"))
        print(f"R4-01: enc={er} dec={dr} roundtrip={'OK' if ok else 'MISS'}", flush=True)
    if want("R4-02"):
        import random
        rnd = random.Random(7)
        raw = bytes(rnd.randrange(256) for _ in range(10 * 1024))
        er, ebytes = enc(raw)
        with open(f"{LOGDIR}/R4-02.enc", "wb") as f: f.write(ebytes)
        # walk: single raw?
        is_raw = ebytes[:1] == b"\x00" and ebytes[-1:] == b"\xff" and len(ebytes) == len(raw) + 6
        results.append(("R4-02", "raw+6", er, is_raw, er, len(raw), "-"))
        print(f"R4-02: enc={er} expect={len(raw)+6} single-raw={is_raw} head={ebytes[:8].hex(' ')}", flush=True)
    if want("R4-03"):
        er, ebytes = enc(b"A" * 10000)
        with open(f"{LOGDIR}/R4-03.enc", "wb") as f: f.write(ebytes)
        dr, dout = dec(ebytes, 10000)[:2]
        print(f"R4-03: enc={er} dec={dr} rt={'OK' if dout == b'A'*10000 else 'MISS'} bytes={hx(ebytes)}", flush=True)
        results.append(("R4-03", "rt", dr, dout == b"A"*10000, er, 10000, "-"))
    if want("R4-04"):
        # dist-HUFFMAN isolated attempt: dist mode2 cnt1, others RAW, tiny zero bitstream
        b = build_comp(20, RAW, b"A", 1, RAW, b"\x20", 1, RAW, b"", 0, HUFFMAN, b"", 1,
                       bitstream=b"\x00"*16) + b"\xff"
        run("R4-04", b, 64, 0)
    if want("R4-05"): run("R4-05", V0(), 7, 7)
    if want("R4-06"): run("R4-06", rep_block(62816), 60000, 60000)
    if want("R4-07"):
        er, ebytes = enc(b"AB" * 5000)
        with open(f"{LOGDIR}/R4-07.enc", "wb") as f: f.write(ebytes)
        dr, dout = dec(ebytes, 10000)[:2]
        print(f"R4-07: enc={er} dec={dr} rt={'OK' if dout == b'AB'*5000 else 'MISS'}", flush=True)
        results.append(("R4-07", "rt", dr, dout == b"AB"*5000, er, 10000, "-"))
    if want("R4-08"):
        er, ebytes = enc(b"")
        print(f"R4-08: enc={er} bytes={ebytes.hex(' ')} pred='ff'", flush=True)
        results.append(("R4-08", 1, er, er == 1 and ebytes == b"\xff", er, 0, "-"))
    if want("R4-09"):
        er, ebytes = enc(b"A")
        print(f"R4-09: enc={er} bytes={ebytes.hex(' ')} pred='00 01 00 00 00 41 ff'", flush=True)
        results.append(("R4-09", 7, er, ebytes == bytes.fromhex("00 01 00 00 00 41 ff"), er, 1, "-"))
    if want("R4-10"):
        blk = bytes(range(256)) * 4  # 1KB
        src = blk * 10
        er, ebytes = enc(src)
        with open(f"{LOGDIR}/R4-10.enc", "wb") as f: f.write(ebytes)
        dr, dout = dec(ebytes, len(src))[:2]
        print(f"R4-10: enc={er} dec={dr} rt={'OK' if dout == src else 'MISS'}", flush=True)
        results.append(("R4-10", "rt", dr, dout == src, er, len(src), "-"))

    # ---- R5 overlap ----
    def overlap_run(cell, src: bytes, srcoff: int, dstoff: int, cap: int, pred_ret):
        total = max(srcoff + len(src), dstoff + cap) + 64
        buf = ctypes.create_string_buffer(total)
        ctypes.memmove(ctypes.addressof(buf) + srcoff, src, len(src))
        sptr = ctypes.c_char_p(ctypes.addressof(buf) + srcoff)
        dptr = ctypes.c_char_p(ctypes.addressof(buf) + dstoff)
        r = LIB.compression_decode_buffer(dptr, cap, sptr, len(src), None, LZMESH)
        out = ctypes.string_at(ctypes.addressof(buf) + dstoff, r) if r else b""
        ok = (r == pred_ret)
        results.append((cell, pred_ret, r, ok, len(src), cap, hashlib.sha256(out).hexdigest()[:16] if r else "-"))
        print(f"{cell}: pred={pred_ret} meas={r} {'OK' if ok else 'MISS'} out={out[:16].hex(' ')}", flush=True)
        with open(f"{LOGDIR}/{cell}.out", "wb") as f: f.write(out)
        return r, out
    if want("R5-01"):
        src = build_raw(5, b"ABCDE") + b"\xff"
        overlap_run("R5-01", src, 32, 32, 11, 5)
    if want("R5-02"):
        src = build_raw(5, b"ABCDE") + b"\xff"
        overlap_run("R5-02", src, 32, 34, 11, 5)
    if want("R5-03"):
        src = build_raw(5, b"ABCDE") + b"\xff"
        overlap_run("R5-03", src, 32, 38, 11, 5)
    if want("R5-04"):
        overlap_run("R5-04", V0(), 64, 64, 23, 15)
    if want("R5-05"):
        print("R5-05: needs lldb bkpt run (see GAP06.md); skip in decode harness", flush=True)
    if want("R5-06"):
        print("R5-06: needs lldb census run; skip in decode harness", flush=True)
    if want("R5-07"):
        run("R5-07", build_raw(5, b"ABCDE") + b"\xff", 64, 5)
    if want("R5-08"):
        import random
        rnd = random.Random(99)
        run("R5-08", bytes(rnd.randrange(256) for _ in range(100)), 1024, 0)

    # summary
    nok = sum(1 for r in results if not r[3])
    print(f"SUMMARY: {len(results)} cells, {nok} miss", flush=True)
    with open(f"{LOGDIR}/summary.tsv", "w") as f:
        for c, p, m, ok, sl, cap, sha in results:
            f.write(f"{c}\t{p}\t{m}\t{'OK' if ok else 'MISS'}\t{sl}\t{cap}\t{sha}\n")

if __name__ == "__main__":
    main()
