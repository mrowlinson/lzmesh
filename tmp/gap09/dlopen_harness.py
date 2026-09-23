"""Own dlopen harness for Apple libcompression. No repo reads. Signatures from allowed docs/03 probe."""
import ctypes

_LIB = ctypes.CDLL("/usr/lib/libcompression.dylib", use_errno=True)

# size_t fn(uint8_t*, size_t, const uint8_t*, size_t, void*, int)
for _n in ("compression_encode_buffer", "compression_decode_buffer"):
    _f = getattr(_LIB, _n)
    _f.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
    _f.restype = ctypes.c_size_t

for _n in ("compression_decode_scratch_buffer_size", "compression_encode_scratch_buffer_size"):
    _f = getattr(_LIB, _n)
    _f.argtypes = [ctypes.c_int]
    _f.restype = ctypes.c_size_t

E00 = 0xE00
E01 = 0xE01
E05 = 0xE05
E09 = 0xE09

def scratch_sizes(alg=E05):
    return (_LIB.compression_decode_scratch_buffer_size(alg),
            _LIB.compression_encode_scratch_buffer_size(alg))

def apple_decode(src: bytes, dst_cap: int, alg: int = E05):
    """Returns (ret, dst_bytes_up_to_ret_capped). ret==0 => reject/error."""
    if dst_cap <= 0:
        raise ValueError("dst_cap must be >0")
    dst = ctypes.create_string_buffer(dst_cap)
    srcb = ctypes.create_string_buffer(src, len(src)) if len(src) else None
    srcp = ctypes.addressof(srcb) if srcb else 0
    # poison dst with 0xAA to detect writes on reject paths (caller may inspect)
    ctypes.memset(dst, 0xAA, dst_cap)
    ret = _LIB.compression_decode_buffer(dst, dst_cap, srcp if src else None, len(src), None, alg)
    out = bytes(dst.raw[:min(ret, dst_cap)]) if ret else b""
    return ret, out, bytes(dst.raw[:min(64, dst_cap)]) if not ret else b""

def apple_encode(src: bytes, alg: int = E05, dst_cap: int = 0):
    """Returns (ret, enc_bytes). ret==0 => failure."""
    if dst_cap <= 0:
        dst_cap = len(src) + 65536 + 16
    dst = ctypes.create_string_buffer(dst_cap)
    srcb = ctypes.create_string_buffer(src, len(src)) if len(src) else None
    ret = _LIB.compression_encode_buffer(dst, dst_cap, srcb if src else None, len(src), None, alg)
    out = bytes(dst.raw[:ret]) if ret else b""
    return ret, out
