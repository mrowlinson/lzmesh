#!/usr/bin/env python3
"""GAP-06 round 4: T6/T7, R4-15."""
import ctypes, struct, random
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

for cell, ds, pred in (("T6", 26, 26), ("T7", 15, 0)):
    src = build(ds, b"A", b"\x07\x07", b"\x05\x05", b"")
    dst = ctypes.create_string_buffer(64)
    sbuf = ctypes.create_string_buffer(src, len(src))
    r = LIB.compression_decode_buffer(dst, 64, ctypes.cast(sbuf, ctypes.c_char_p),
                                      len(src), None, LZMESH)
    print(f"{cell}: pred={pred} meas={r} {'OK' if r == pred else 'MISS'}", flush=True)
    open(f"logs/{cell}.bin", "wb").write(src)

rnd = random.Random(777)
data = b"ABCD" * 4000 + bytes(rnd.randrange(256) for _ in range(40 * 1024))
cap = len(data) + 2048
dst = ctypes.create_string_buffer(cap)
sbuf = ctypes.create_string_buffer(data, len(data))
er = LIB.compression_encode_buffer(dst, cap, ctypes.cast(sbuf, ctypes.c_char_p), len(data), None, LZMESH)
eb = bytes(dst.raw[:er])
open("logs/R4-15.enc", "wb").write(eb)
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
print(f"R4-15: enc={er} inlen={len(data)} blocks={blocks}", flush=True)
