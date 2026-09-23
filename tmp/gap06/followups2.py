#!/usr/bin/env python3
"""GAP-06 follow-ups round 2: ORD-7/8, R3-17, R5-03d, R4-11/12, R4-13 tokdump."""
import ctypes, struct, os, random

LOGDIR = os.path.dirname(os.path.abspath(__file__)) + "/logs"
LIB = ctypes.CDLL("/usr/lib/libcompression.dylib")
LZMESH = 0xE05
LIB.compression_decode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t,
    ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
LIB.compression_decode_buffer.restype = ctypes.c_size_t
LIB.compression_encode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t,
    ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
LIB.compression_encode_buffer.restype = ctypes.c_size_t
RAW, REPEAT = 0, 1

def build_comp(ds, lit_pay, lit_cnt, tok_pay, tok_cnt, len_pay, len_cnt, dist_pay, dist_cnt):
    region = lit_pay + tok_pay + len_pay + dist_pay
    bo = 9 + len(region); fo = bo
    blk = struct.pack("<B I H H", 1, ds, bo, fo) + region \
        + struct.pack("<H H H H H", 0, tok_cnt, len_cnt, lit_cnt, dist_cnt)
    return blk + b"\xff"

def dec_raw(src: bytes, cap: int, fill=0xCC):
    dst = ctypes.create_string_buffer(cap)
    ctypes.memset(dst, fill, cap)
    sbuf = ctypes.create_string_buffer(src, len(src))
    r = LIB.compression_decode_buffer(dst, cap, ctypes.cast(sbuf, ctypes.c_char_p),
                                      len(src), None, LZMESH)
    return r, bytes(dst.raw[:cap])

def enc(src: bytes):
    cap = len(src) + 2048
    dst = ctypes.create_string_buffer(cap)
    sbuf = ctypes.create_string_buffer(src, len(src)) if len(src) else None
    sptr = ctypes.cast(sbuf, ctypes.c_char_p) if sbuf else None
    r = LIB.compression_encode_buffer(dst, cap, sptr, len(src), None, LZMESH)
    return r, bytes(dst.raw[:r]) if r else b""

def walk(src: bytes):
    out = []; pos = 0; n = len(src)
    while pos < n:
        tag = src[pos]
        if tag == 0xFF: out.append({"t": "END", "pos": pos}); pos += 1; break
        if tag == 0x00:
            ds = struct.unpack_from("<I", src, pos + 1)[0]
            out.append({"t": "RAW", "pos": pos, "ds": ds}); pos += 5 + ds
        elif tag == 0x01:
            ds = struct.unpack_from("<I", src, pos + 1)[0]
            bo, fo = struct.unpack_from("<H H", src, pos + 5)
            rec = {"t": "COMP", "pos": pos, "ds": ds, "bo": bo, "fo": fo}
            fl, tc, lc, lic, dc = struct.unpack_from("<H H H H H", src, pos + fo)
            rec.update(flags=fl, tok=tc, lenc=lc, lit=lic, dist=dc,
                       modes=((fl & 7), (fl >> 3) & 7, (fl >> 6) & 7, (fl >> 9) & 7))
            out.append(rec); pos += fo + 10
        else: out.append({"t": f"BAD{tag:02x}", "pos": pos}); break
    return out, pos, n

def tokdump(encbytes: bytes, label: str):
    print(f"--- tokdump {label} ---", flush=True)
    pos = 0
    recent = [1, 1, 1, 1]
    while pos < len(encbytes):
        tag = encbytes[pos]
        if tag == 0xFF: print("  END"); break
        if tag == 0x00:
            ds = struct.unpack_from("<I", encbytes, pos + 1)[0]
            print(f"  RAW ds={ds} (recents unchanged {recent})", flush=True); pos += 5 + ds; continue
        ds = struct.unpack_from("<I", encbytes, pos + 1)[0]
        bo, fo = struct.unpack_from("<H H", encbytes, pos + 5)
        fl, tc, lc, lic, dc = struct.unpack_from("<H H H H H", encbytes, pos + fo)
        modes = ((fl & 7), (fl >> 3) & 7, (fl >> 6) & 7, (fl >> 9) & 7)
        print(f"  COMP ds={ds} modes(lit,tok,len,dist)={modes} cnts=({lic},{tc},{lc},{dc})", flush=True)
        # byte region walk (RAW/REPEAT only)
        if all(m in (0, 1) for m in modes):
            cur = pos + 9
            def take(mode, cnt):
                nonlocal cur
                if mode == 0: b = encbytes[cur:cur + cnt]; cur += cnt; return b
                b = encbytes[cur:cur + 1] * cnt; cur += 1; return b
            lit = take(modes[0], lic); tok = take(modes[1], tc)
            ln = take(modes[2], lc); dist = take(modes[3], dc)
            print(f"    lit={lit[:32].hex(' ')}{'...' if len(lit) > 32 else ''} tok={tok.hex(' ')} len={ln.hex(' ')} dist={dist.hex(' ')}", flush=True)
            # replay tokens to trace recents (no HUFFMAN, no suffix since sb0 assumed)
            lcurs = 0; dcurs = 0
            for ti, T in enumerate(tok[:16]):
                lit_s = T >> 6; nd = (T >> 5) & 1
                if nd: rep = -1; len_s = T & 0x1F; lim = 31
                else: rep = (T >> 3) & 3; len_s = T & 7; lim = 7
                # decode_len lit
                if lit_s != 3: run = lit_s
                else:
                    e = ln[lcurs]; lcurs += 1
                    if e == 255: e = struct.unpack_from("<I", ln, lcurs)[0]; lcurs += 4
                    run = 3 + e
                if nd:
                    s = dist[dcurs]; dcurs += 1; sb = s >> 3; lo = s & 7
                    d = (8 << sb) + lo - 7  # suffix=0 (sb0 only valid w/o bitstream)
                    sel = 4
                else: d = recent[rep]; sel = rep
                if len_s != lim: mc = len_s
                else:
                    e = ln[lcurs]; lcurs += 1
                    if e == 255: e = struct.unpack_from("<I", ln, lcurs)[0]; lcurs += 4
                    mc = lim + e
                ml = mc + 2
                for j in range(min(sel, 3), 0, -1): recent[j] = recent[j - 1]
                recent[0] = d
                print(f"    tok{ti}={T:02x} run={run} {'newD' if nd else f'rep{rep}'} D={d} mlen={ml} recent={recent}", flush=True)
            if len(tok) > 16: print(f"    ... +{len(tok)-16} more tokens", flush=True)
        else:
            print("    (HUFFMAN present, skip)", flush=True)
        pos += fo + 10

# ORD-7
b = build_comp(20, b"A", 1, b"\x80\x00", 2, b"", 0, b"", 0)
r, raw = dec_raw(b, 32)
nz = sum(1 for x in raw if x != 0xCC)
print(f"ORD-7: ret={r} nonCC={nz} dst={raw.hex(' ')}", flush=True)
# ORD-8
b = build_comp(30, b"A", 1, b"\x00\x20", 2, b"", 0, b"\x07", 1)
r, raw = dec_raw(b, 32)
print(f"ORD-8: ret={r} dst={raw.hex(' ')}", flush=True)
# R3-17
src = struct.pack("<B I", 0, 5) + b"ABCDE" + b"\xff" + b"\x99" * 16
r, raw = dec_raw(src, 64)
print(f"R3-17 trailing: ret={r} dst={raw[:8].hex(' ')}", flush=True)
# R5-03d
src20 = struct.pack("<B I", 0, 20) + bytes(range(0x41, 0x41 + 20)) + b"\xff"
buf = ctypes.create_string_buffer(256)
ctypes.memset(buf, 0xCC, 256)
ctypes.memmove(ctypes.addressof(buf) + 64, src20, len(src20))
r = LIB.compression_decode_buffer(ctypes.c_char_p(ctypes.addressof(buf) + 75), 10,
                                  ctypes.c_char_p(ctypes.addressof(buf) + 64),
                                  len(src20), None, LZMESH)
out = ctypes.string_at(ctypes.addressof(buf) + 75, r) if r else b""
exp = bytes(range(0x41, 0x41 + 10))
print(f"R5-03d backward-clamp: ret={r} ok={out == exp} out={out.hex(' ')} exp={exp.hex(' ')}", flush=True)
# R4-11 / R4-12
rnd = random.Random(1234)
rand25 = bytes(rnd.randrange(256) for _ in range(25 * 1024))
z25 = bytes(25 * 1024)
for label, data in (("R4-11 rand+zero", rand25 + z25), ("R4-12 zero+rand", z25 + rand25)):
    er, eb = enc(data)
    open(f"{LOGDIR}/{label.split()[0]}.enc", "wb").write(eb)
    w, pos, n = walk(eb)
    print(f"{label}: enc={er} blocks={w}", flush=True)
    sbuf = ctypes.create_string_buffer(eb, len(eb))
    dst = ctypes.create_string_buffer(len(data))
    dr = LIB.compression_decode_buffer(dst, len(data), ctypes.cast(sbuf, ctypes.c_char_p),
                                       len(eb), None, LZMESH)
    print(f"  roundtrip={'OK' if dr == len(data) and bytes(dst.raw[:dr]) == data else 'MISS'}", flush=True)
# R4-13 tokdumps
for cell in ("R4-01", "R4-03", "R4-07", "R4-10", "R4-11", "R4-12"):
    try:
        tokdump(open(f"{LOGDIR}/{cell}.enc", "rb").read(), cell)
    except FileNotFoundError:
        print(f"{cell}: no enc", flush=True)
