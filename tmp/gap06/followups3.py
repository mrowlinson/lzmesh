#!/usr/bin/env python3
"""GAP-06 round 3: T1-T5 term-clamp forges, R4-14, R4-01b."""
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

def build(ds, lit, tok, ln, dist):
    region = lit + tok + ln + dist
    bo = 9 + len(region); fo = bo
    return struct.pack("<B I H H", 1, ds, bo, fo) + region \
        + struct.pack("<H H H H H", 0, len(tok), len(ln), len(lit), len(dist)) + b"\xff"

def run(cell, src, cap, pred):
    dst = ctypes.create_string_buffer(cap)
    sbuf = ctypes.create_string_buffer(src, len(src))
    r = LIB.compression_decode_buffer(dst, cap, ctypes.cast(sbuf, ctypes.c_char_p),
                                      len(src), None, LZMESH)
    out = bytes(dst.raw[:r]) if r else b""
    ok = (r == pred) and (not r or out == b"A" * r)
    print(f"{cell}: pred={pred} meas={r} {'OK' if ok else 'MISS'} sha={__import__('hashlib').sha256(out).hexdigest()[:12] if r else '-'}", flush=True)
    open(f"{LOGDIR}/{cell}.bin", "wb").write(src)

run("T1", build(13, b"A", b"\x07", b"\x05", b""), 64, 13)
run("T2", build(16, b"A", b"\x07\x00\x20", b"\x05", b"\x07"), 64, 16)
run("T3", build(15, b"A", b"\x07\x00", b"\x05", b""), 64, 0)
run("T4", build(17, b"A", b"\x07\x00", b"\x05", b""), 64, 17)
run("T5", build(14, b"A", b"\x07", b"\x05", b""), 64, 14)

# R4-14
rnd = random.Random(555)
data = b"AB" * 5000 + bytes(rnd.randrange(256) for _ in range(20 * 1024)) + b"AB" * 5000
cap = len(data) + 2048
dst = ctypes.create_string_buffer(cap)
sbuf = ctypes.create_string_buffer(data, len(data))
er = LIB.compression_encode_buffer(dst, cap, ctypes.cast(sbuf, ctypes.c_char_p), len(data), None, LZMESH)
eb = bytes(dst.raw[:er])
open(f"{LOGDIR}/R4-14.enc", "wb").write(eb)
# walk
pos = 0; blocks = []
while pos < len(eb):
    t = eb[pos]
    if t == 0xFF: blocks.append(("END", pos)); pos += 1; break
    if t == 0x00:
        ds = struct.unpack_from("<I", eb, pos + 1)[0]; blocks.append(("RAW", pos, ds)); pos += 5 + ds
    elif t == 0x01:
        ds = struct.unpack_from("<I", eb, pos + 1)[0]
        bo, fo = struct.unpack_from("<H H", eb, pos + 5)
        fl, tc, lc, lic, dc = struct.unpack_from("<H H H H H", eb, pos + fo)
        blocks.append(("COMP", pos, ds, ((fl & 7), (fl >> 3) & 7, (fl >> 6) & 7, (fl >> 9) & 7), (lic, tc, lc, dc)))
        pos += fo + 10
    else: blocks.append((f"BAD{t:02x}", pos)); break
print(f"R4-14: enc={er} blocks={blocks}", flush=True)
d2 = ctypes.create_string_buffer(len(data))
e2 = ctypes.create_string_buffer(eb, len(eb))
dr = LIB.compression_decode_buffer(d2, len(data), ctypes.cast(e2, ctypes.c_char_p), len(eb), None, LZMESH)
print(f"  roundtrip={'OK' if dr == len(data) and bytes(d2.raw[:dr]) == data else 'MISS'}", flush=True)

# R4-01b
d = open(f"{LOGDIR}/R4-01.enc", "rb").read()
ds = struct.unpack_from("<I", d, 1)[0]
bo, fo = struct.unpack_from("<H H", d, 5)
fl, tc, lc, lic, dc = struct.unpack_from("<H H H H H", d, fo)
print(f"R4-01b: ds={ds} bo={bo} fo={fo} flags={fl:04x} tok={tc} len={lc} lit={lic} dist={dc}", flush=True)
print(f"  region[9:20]={d[9:20].hex(' ')} (tok2+len7+dist2)", flush=True)
print(f"  bitstream[20:70]={d[20:70].hex(' ')}", flush=True)
