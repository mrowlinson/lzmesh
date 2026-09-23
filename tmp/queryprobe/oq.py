#!/usr/bin/env python3
"""oq — oracle-only probe lib. dlopen Apple libcompression, raw verdicts.

decode(): returns (ret, out_bytes). ok iff ret>0 (bytes written).
cap = raw_len+1024 mirror of fuzzdec DECODE_SIZE. No port contact.
"""
import ctypes
import sys

_LIB = ctypes.CDLL("/usr/lib/libcompression.dylib")
_LIB.compression_encode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t,
                                           ctypes.c_char_p, ctypes.c_size_t,
                                           ctypes.c_void_p, ctypes.c_int]
_LIB.compression_encode_buffer.restype = ctypes.c_size_t
_LIB.compression_decode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t,
                                           ctypes.c_char_p, ctypes.c_size_t,
                                           ctypes.c_void_p, ctypes.c_int]
_LIB.compression_decode_buffer.restype = ctypes.c_size_t
_LIB.compression_encode_scratch_buffer_size.argtypes = [ctypes.c_int]
_LIB.compression_encode_scratch_buffer_size.restype = ctypes.c_size_t
_LIB.compression_decode_scratch_buffer_size.argtypes = [ctypes.c_int]
_LIB.compression_decode_scratch_buffer_size.restype = ctypes.c_size_t


def _scratch(which, alg):
    n = int(which(alg))
    return ctypes.create_string_buffer(n) if n > 0 else None


def decode(blob, alg, cap):
    dst = ctypes.create_string_buffer(cap if cap > 0 else 1)
    src = ctypes.create_string_buffer(bytes(blob), len(blob)) if blob else None
    sc = _scratch(_LIB.compression_decode_scratch_buffer_size, alg)
    got = _LIB.compression_decode_buffer(dst, cap, src, len(blob), sc, alg)
    if got == 0:
        return (0, b"")
    return (got, bytes(dst.raw[:got]))


def verdict(blob, alg, raw_len):
    """(status, ret, out) with fuzzdec-equivalent cap; status ok|refused."""
    cap = raw_len + 1024
    ret, out = decode(blob, alg, cap)
    if ret == 0:
        return ("refused", 0, b"")
    return ("ok", ret, out)


def encode(data, alg):
    n = len(data)
    size = max(64, n + 2048)
    sc = _scratch(_LIB.compression_encode_scratch_buffer_size, alg)
    for _ in range(3):
        dst = ctypes.create_string_buffer(size)
        src = ctypes.create_string_buffer(bytes(data), n) if n else None
        got = _LIB.compression_encode_buffer(dst, size, src, n, sc, alg)
        if got > 0:
            return bytes(dst.raw[:got])
        size *= 4
    return None


def parse_comp(blob):
    """Parse single COMP block framing. Returns dict or err string."""
    import struct
    if not blob or blob[0] != 0x01:
        return "tag=%02x" % (blob[0] if blob else -1)
    if len(blob) < 9:
        return "trunc-hdr"
    ds, bo, fo = struct.unpack_from("<IHH", blob, 1)
    d = {"ds": ds, "bo": bo, "fo": fo, "len": len(blob),
         "blklen": fo + 10, "end_ok": len(blob) > fo + 10 and blob[fo + 10] == 0xFF}
    if len(blob) >= fo + 10:
        modes, tc, lc, litc, dc = struct.unpack_from("<HHHHH", blob, fo)
        d.update({"modes": modes, "tc": tc, "lc": lc, "litc": litc, "dc": dc,
                  "m1": modes & 7, "m2": (modes >> 3) & 7,
                  "m3": (modes >> 6) & 7, "m4": (modes >> 9) & 7,
                  "hibits": modes & 0xF000})
    if fo > bo and len(blob) > fo - 1:
        ib = blob[fo - 1] >> 3
        d["ib"] = ib
        d["idx_size"] = max(4, (7 * ib + 12) >> 3) if 1 <= ib <= 31 else None
    return d


if __name__ == "__main__":
    # smoke: enc/dec roundtrip e00
    data = bytes(range(256)) * 2
    for alg in (0xE00, 0xE01, 0xE05, 0xE09):
        b = encode(data, alg)
        st, ret, out = verdict(b, alg, len(data))
        print(hex(alg), "enc", len(b), st, ret, "rt-ok" if out == data else "MISMATCH")
