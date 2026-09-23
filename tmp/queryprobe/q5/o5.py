"""o5.py — Q5 own oracle harness (ctypes dlopen libcompression, no lane contact).

API: enc(sel, raw)->bytes; dec(sel, blob, outlen=None)->(rc, out);
parse_comp(blob)->dict. Counts ORACLE_DECODES. Determinism: re-run check helper.
"""
import ctypes, ctypes.util

SEL = (0xE00, 0xE01, 0xE05, 0xE09)
_lib = ctypes.CDLL("/usr/lib/libcompression.dylib")
_lib.compression_encode_scratch_buffer_size.restype = ctypes.c_size_t
_lib.compression_encode_scratch_buffer_size.argtypes = [ctypes.c_int]
_lib.compression_decode_scratch_buffer_size.restype = ctypes.c_size_t
_lib.compression_decode_scratch_buffer_size.argtypes = [ctypes.c_int]
_lib.compression_encode_buffer.restype = ctypes.c_size_t
_lib.compression_encode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t,
    ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p, ctypes.c_int]
_lib.compression_decode_buffer.restype = ctypes.c_size_t
_lib.compression_decode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t,
    ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p, ctypes.c_int]

ORACLE_DECODES = 0
ORACLE_ENCODES = 0

def enc_size(sel):
    return _lib.compression_encode_scratch_buffer_size(sel)

def dec_size(sel):
    return _lib.compression_decode_scratch_buffer_size(sel)

def enc(sel, raw: bytes) -> bytes:
    global ORACLE_ENCODES
    ORACLE_ENCODES += 1
    n = len(raw)
    dstlen = n + 1024 if n else 1024
    dst = ctypes.create_string_buffer(dstlen)
    scn = enc_size(sel)
    sc = ctypes.create_string_buffer(scn) if scn else None
    rc = _lib.compression_encode_buffer(dst, dstlen, raw, n,
        sc if sc else None, sel)
    return bytes(dst.raw[:rc])

def dec(sel, blob: bytes, outlen=None):
    """Returns (rc, out). outlen None -> len(blob)+1024+65536 cap probe safe."""
    global ORACLE_DECODES
    ORACLE_DECODES += 1
    cap = outlen if outlen is not None else len(blob) + 65536 + 1024
    dst = ctypes.create_string_buffer(cap)
    scn = dec_size(sel)
    sc = ctypes.create_string_buffer(scn) if scn else None
    rc = _lib.compression_decode_buffer(dst, cap, blob, len(blob),
        sc if sc else None, sel)
    return rc, bytes(dst.raw[:rc])

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def parse_comp(blob: bytes):
    """Parse first COMP block header+footer. Returns dict or {'err':..}."""
    if not blob or blob[0] != 0x01:
        return {'err': 'tag0x%02x' % (blob[0] if blob else -1)}
    if len(blob) < 9:
        return {'err': 'short-hdr'}
    ds, bo, fo = u32(blob, 1), u16(blob, 5), u16(blob, 7)
    if len(blob) < fo + 10:
        return {'err': 'short-fo'}
    modes, tc, lc, litc, dc = (u16(blob, fo+0), u16(blob, fo+2),
        u16(blob, fo+4), u16(blob, fo+6), u16(blob, fo+8))
    ib = blob[fo-1] >> 3 if fo > bo else -1
    m = [(modes >> 0) & 7, (modes >> 3) & 7, (modes >> 6) & 7, (modes >> 9) & 7]
    return {'ds': ds, 'bo': bo, 'fo': fo, 'len': len(blob), 'modes': modes,
        'm': m, 'tc': tc, 'lc': lc, 'litc': litc, 'dc': dc, 'ib': ib}

def lane_heads(blob: bytes, p):
    """Given parse p with ib valid, return (L0bytes, heads[7], tails)."""
    import struct
    bo, fo, ib = p['bo'], p['fo'], p['ib']
    idx_sz = max(4, (7*ib+12) >> 3)
    payload = fo - idx_sz - bo
    idx = blob[fo-idx_sz:fo]
    # 7 packed LSB-first fields of ib bits
    val = int.from_bytes(idx, 'little')
    flens = [(val >> (i*ib)) & ((1 << ib) - 1) for i in range(7)]
    starts = [0]*8
    for i in range(1, 8):
        starts[i] = starts[i-1] + (flens[i-1] if i-1 < 7 else 0)
    L0len = flens[0]
    lanes = []
    for i in range(8):
        s = bo + starts[i]
        e = bo + starts[i+1] if i < 7 else bo + payload
        lanes.append(bytes(blob[s:e]))
    heads = [lanes[k][0] if len(lanes[k]) else -1 for k in range(1, 8)]
    return lanes[0], heads, lanes, flens, payload

if __name__ == '__main__':
    for s in SEL:
        print(hex(s), 'enc_scratch=', enc_size(s), 'dec_scratch=', dec_size(s))
    for s in SEL:
        b = enc(s, b'test')
        print(hex(s), 'enc(test)=', len(b), b.hex())
        rc, o = dec(s, b, 16)
        print('  dec rc=', rc, 'ok=', o == b'test')
    print('decodes=', ORACLE_DECODES, 'encodes=', ORACLE_ENCODES)
