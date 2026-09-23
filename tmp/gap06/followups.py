#!/usr/bin/env python3
"""GAP-06 follow-ups: dst-on-0 capture (order channel), R5-03b, block walker."""
import ctypes, struct, os, sys

LOGDIR = os.path.dirname(os.path.abspath(__file__)) + "/logs"
LIB = ctypes.CDLL("/usr/lib/libcompression.dylib")
LZMESH = 0xE05
LIB.compression_decode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t,
    ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
LIB.compression_decode_buffer.restype = ctypes.c_size_t
RAW, REPEAT = 0, 1

def build_comp(ds, lit_mode, lit_pay, lit_cnt, tok_mode, tok_pay, tok_cnt,
               len_mode, len_pay, len_cnt, dist_mode, dist_pay, dist_cnt,
               bitstream=b""):
    def contrib(m, p, c):
        return p if m == RAW else (p[:1] if c else b"") if m == REPEAT else b""
    region = contrib(lit_mode, lit_pay, lit_cnt) + contrib(tok_mode, tok_pay, tok_cnt) \
        + contrib(len_mode, len_pay, len_cnt) + contrib(dist_mode, dist_pay, dist_cnt)
    bo = 9 + len(region); fo = bo + len(bitstream)
    flags = lit_mode | (tok_mode << 3) | (len_mode << 6) | (dist_mode << 9)
    return struct.pack("<B I H H", 1, ds, bo, fo) + region + bitstream \
        + struct.pack("<H H H H H", flags, tok_cnt, len_cnt, lit_cnt, dist_cnt)

def dec_raw(src: bytes, cap: int, fill=0xCC):
    dst = ctypes.create_string_buffer(cap)
    ctypes.memset(dst, fill, cap)
    sbuf = ctypes.create_string_buffer(src, len(src))
    r = LIB.compression_decode_buffer(dst, cap, ctypes.cast(sbuf, ctypes.c_char_p),
                                      len(src), None, LZMESH)
    return r, bytes(dst.raw[:cap])

def walk(src: bytes):
    """S2.8 block walk + footer parse. Returns list of dicts."""
    out = []; pos = 0; n = len(src)
    while pos < n:
        tag = src[pos]
        if tag == 0xFF:
            out.append({"type": "END", "pos": pos}); pos += 1; break
        if tag == 0x00:
            if pos + 5 > n: out.append({"type": "RAW-TRUNC", "pos": pos}); break
            ds = struct.unpack_from("<I", src, pos + 1)[0]
            out.append({"type": "RAW", "pos": pos, "ds": ds, "len": 5 + ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: out.append({"type": "COMP-TRUNC", "pos": pos}); break
            ds = struct.unpack_from("<I", src, pos + 1)[0]
            bo, fo = struct.unpack_from("<H H", src, pos + 5)
            blklen = fo + 10
            rec = {"type": "COMP", "pos": pos, "ds": ds, "bo": bo, "fo": fo, "len": blklen}
            if pos + fo + 10 <= n:
                fl, tc, lc, lic, dc = struct.unpack_from("<H H H H H", src, pos + fo)
                rec.update(flags=fl, tok=tc, lenc=lc, lit=lic, dist=dc,
                           modes=((fl & 7), (fl >> 3) & 7, (fl >> 6) & 7, (fl >> 9) & 7),
                           hi=(fl >> 12) & 15)
            out.append(rec)
            pos += blklen
        else:
            out.append({"type": f"BADTAG-{tag:02x}", "pos": pos}); break
    out.append({"endpos": pos, "srclen": n, "exact": pos == n,
                "sumds": sum(r.get("ds", 0) for r in out if isinstance(r, dict) and r.get("type") in ("RAW", "COMP"))})
    return out

cmd = sys.argv[1] if len(sys.argv) > 1 else "all"

if cmd in ("all", "ord"):
    # ORD-1: run2 legal (lit3) + bad dist D8. lit-first → dst ABC; dist-first → dst A.
    b = build_comp(20, RAW, b"ABC", 3, RAW, b"\xa0", 1, RAW, b"", 0, RAW, b"\x07", 1) + b"\xff"
    r, raw = dec_raw(b, 16)
    print(f"ORD-1 run2+D8bad: ret={r} dst={raw.hex(' ')}", flush=True)
    # ORD-1b control: same but dist D1 legal → ACCEPT, dst full?
    b1 = build_comp(20, RAW, b"ABC", 3, RAW, b"\xa0", 1, RAW, b"", 0, RAW, b"\x00", 1) + b"\xff"
    # out would be 1+2+2=5 ≠20 → C17 reject; instead set ds=5? fo=12 → C6 fail. use ds=20 but expect C17.
    # For a true ACCEPT control use R1-12 shape (ds=17). Just record dst-on-0 here.
    r1, raw1 = dec_raw(b1, 16)
    print(f"ORD-1b run2+D1ok(ds20→C17): ret={r1} dst={raw1.hex(' ')}", flush=True)
    # ORD-2: R1-16 (C13+C15) dst?
    b2 = build_comp(20, RAW, b"A", 1, RAW, b"\xa0", 1, RAW, b"", 0, RAW, b"\x07", 1) + b"\xff"
    r2, raw2 = dec_raw(b2, 16)
    print(f"ORD-2 R1-16: ret={r2} dst={raw2.hex(' ')}", flush=True)
    # ORD-3: R1-08 (C13 alone) dst?
    b3 = build_comp(20, RAW, b"A", 1, RAW, b"\x20", 1, RAW, b"", 0, RAW, b"\x01", 1) + b"\xff"
    r3, raw3 = dec_raw(b3, 16)
    print(f"ORD-3 R1-08: ret={r3} dst={raw3.hex(' ')}", flush=True)
    # ORD-4: R1-11 (C15 alone) dst?
    b4 = build_comp(20, RAW, b"A", 1, RAW, b"\x80", 1, RAW, b"", 0, RAW, b"", 0) + b"\xff"
    r4, raw4 = dec_raw(b4, 16)
    print(f"ORD-4 R1-11: ret={r4} dst={raw4.hex(' ')}", flush=True)
    # ORD-5: R1-13 (C16 alone) dst?
    b5 = build_comp(20, RAW, b"A", 1, RAW, b"\xc0", 1, RAW, b"", 0, RAW, b"", 0) + b"\xff"
    r5, raw5 = dec_raw(b5, 16)
    print(f"ORD-5 R1-13: ret={r5} dst={raw5.hex(' ')}", flush=True)
    # ORD-6: two-token: tok1 legal, tok2 run2-legal + D8bad. dst shows tok1 output + tok2 partial?
    # tok1 0x00 (len2): out 1+2=3. tok2 0xA0 run2+D8bad. lit need 1+0+2=3 → lit3.
    b6 = build_comp(30, RAW, b"ABC", 3, RAW, b"\x00\xa0", 2, RAW, b"", 0, RAW, b"\x07", 1) + b"\xff"
    r6, raw6 = dec_raw(b6, 32)
    print(f"ORD-6 tok1ok+tok2(run2+D8): ret={r6} dst={raw6.hex(' ')}", flush=True)

if cmd in ("all", "r503b"):
    # R5-03b: raw20, terminator far from overlap. src at 64, dst at 75 (backward, no term clobber).
    src = struct.pack("<B I", 0, 20) + bytes(range(0x41, 0x41 + 20)) + b"\xff"
    for name, srcoff, dstoff, cap in (("R5-03b-backward", 64, 75, 32),
                                      ("R5-03c-forward", 64, 66, 32)):
        total = 256
        buf = ctypes.create_string_buffer(total)
        ctypes.memset(buf, 0xCC, total)
        ctypes.memmove(ctypes.addressof(buf) + srcoff, src, len(src))
        sptr = ctypes.c_char_p(ctypes.addressof(buf) + srcoff)
        dptr = ctypes.c_char_p(ctypes.addressof(buf) + dstoff)
        r = LIB.compression_decode_buffer(dptr, cap, sptr, len(src), None, LZMESH)
        out = ctypes.string_at(ctypes.addressof(buf) + dstoff, r) if r else b""
        exp = bytes(range(0x41, 0x41 + 20))
        print(f"{name}: ret={r} bytes-ok={out == exp} out={out[:24].hex(' ')}", flush=True)
    # R5-03 autopsy: confirm terminator clobber theory
    src5 = struct.pack("<B I", 0, 5) + b"ABCDE" + b"\xff"
    buf = ctypes.create_string_buffer(128)
    ctypes.memset(buf, 0xCC, 128)
    ctypes.memmove(ctypes.addressof(buf) + 32, src5, len(src5))
    sptr = ctypes.c_char_p(ctypes.addressof(buf) + 32)
    dptr = ctypes.c_char_p(ctypes.addressof(buf) + 38)
    r = LIB.compression_decode_buffer(dptr, 11, sptr, len(src5), None, LZMESH)
    after = bytes(buf.raw[32:48])
    print(f"R5-03-autopsy: ret={r} buf[32:48]={after.hex(' ')} (term@42 was ff)", flush=True)

if cmd in ("all", "walk"):
    for cell in ("R4-01", "R4-02", "R4-03", "R4-07", "R4-10"):
        p = f"{LOGDIR}/{cell}.enc"
        try:
            data = open(p, "rb").read()
        except FileNotFoundError:
            print(f"{cell}: no enc file", flush=True); continue
        w = walk(data)
        print(f"{cell}: srclen={len(data)} nblocks={len(w)-1}", flush=True)
        for r in w:
            print(f"  {r}", flush=True)
