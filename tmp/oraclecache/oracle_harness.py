#!/usr/bin/env python3
"""oracle_harness — own dlopen harness for Apple LZMESH oracle.

Oracle: /usr/lib/libcompression.dylib (dyld shared cache),
compression_encode_buffer / compression_decode_buffer with
compression_algorithm 0xE00 / 0xE01 / 0xE05 / 0xE09.

Validated anchors (oracle_probe.py):
- empty input -> single 0xFF byte, all levels.
- 16MiB 'A'-run at E01/E05/E09 reproduces S3.13 spec bytes exactly
  (27 bytes); E00 emits larger (fast level) but roundtrips.
- encoder deterministic (repeat encodes byte-identical).
- outputs walk as single block + END (trailing 0) on samples.

No project source read; stdlib + ctypes only.
"""
import ctypes
import struct

_LIB_PATH = "/usr/lib/libcompression.dylib"
_LEVELS = (0xE00, 0xE01, 0xE05, 0xE09)
_LEVEL_NAMES = {0xE00: "e00", 0xE01: "e01", 0xE05: "e05", 0xE09: "e09"}

_lib = ctypes.CDLL(_LIB_PATH)
_lib.compression_encode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t,
                                           ctypes.c_char_p, ctypes.c_size_t,
                                           ctypes.c_void_p, ctypes.c_int]
_lib.compression_encode_buffer.restype = ctypes.c_size_t
_lib.compression_decode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t,
                                           ctypes.c_char_p, ctypes.c_size_t,
                                           ctypes.c_void_p, ctypes.c_int]
_lib.compression_decode_buffer.restype = ctypes.c_size_t


def levels():
    return _LEVELS


def level_name(alg):
    return _LEVEL_NAMES[alg]


def apple_encode(data, alg):
    """Encode bytes -> oracle container bytes, or None on failure."""
    n = len(data)
    dst_size = max(64, n + 2048)
    for _ in range(3):
        dst = ctypes.create_string_buffer(dst_size)
        src = ctypes.create_string_buffer(bytes(data), n) if n else None
        got = _lib.compression_encode_buffer(dst, dst_size, src, n, None, alg)
        if got > 0:
            return bytes(dst.raw[:got])
        dst_size *= 4
    return None


def apple_decode(blob, alg, out_size):
    """Decode oracle container -> bytes, or None on failure/refusal.

    Empty (out_size 0): success yields b"" (return 0 = 0 bytes written).
    """
    if out_size == 0:
        dst = ctypes.create_string_buffer(1)
        got = _lib.compression_decode_buffer(dst, 0, blob, len(blob), None, alg)
        return b"" if got == 0 else None
    dst = ctypes.create_string_buffer(out_size)
    got = _lib.compression_decode_buffer(dst, out_size, blob, len(blob),
                                         None, alg)
    if got == out_size:
        return bytes(dst.raw[:got])
    return None


def walk(blob):
    """Walk container blocks. Returns (blocks, trailing).

    blocks: list of (kind, decoded_size, footer0) with kind in
      end/raw/comp/raw-trunc/comp-trunc/badtag-XX.
    footer0: first u16 at footer offset for comp blocks (mode/flags
      word), else None. trailing: bytes after first END (expect 0).
    """
    blocks = []
    i, n = 0, len(blob)
    while i < n:
        t = blob[i]
        if t == 0xFF:
            blocks.append(("end", None, None))
            i += 1
            break
        if t == 0x00:
            if i + 5 > n:
                blocks.append(("raw-trunc", None, None))
                break
            (ds,) = struct.unpack_from("<I", blob, i + 1)
            blocks.append(("raw", ds, None))
            i += 5 + ds
        elif t == 0x01:
            if i + 9 > n:
                blocks.append(("comp-trunc", None, None))
                break
            ds, _bso, fo = struct.unpack_from("<IHH", blob, i + 1)
            f0 = None
            if i + fo + 2 <= n:
                (f0,) = struct.unpack_from("<H", blob, i + fo)
            blocks.append(("comp", ds, f0))
            i += fo + 10  # footer = 5xu16 per observed grammar
        else:
            blocks.append(("badtag-%02x" % t, None, None))
            break
    return blocks, n - i
