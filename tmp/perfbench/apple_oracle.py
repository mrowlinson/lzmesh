"""Apple LZMESH oracle via ctypes dlopen of libcompression.dylib.

Black-box use only: public buffer API + level-in-low-bits algorithm ints
(0xE00/0xE01/0xE05/0xE09), validated empirically on this rig (see
probe_levels.c): all four roundtrip OK with distinct outputs, decode is
selector-blind. COMPRESSION_LZMESH (0xE05) is the public default.
"""

import ctypes

LIB_NAME = "libcompression.dylib"

LEVEL_ALG = {0: 0xE00, 1: 0xE01, 5: 0xE05, 9: 0xE09}
DEFAULT_ALG = 0xE05


def encode_cap(src_len):
    """Destination capacity generous enough to never clip valid output."""
    return max(1024, src_len + (src_len >> 4) + 1024)


class AppleOracle:
    name = "apple"

    def __init__(self, libname=LIB_NAME):
        self.lib = ctypes.CDLL(libname)
        L = self.lib
        L.compression_encode_buffer.argtypes = [
            ctypes.c_void_p, ctypes.c_size_t,
            ctypes.c_void_p, ctypes.c_size_t,
            ctypes.c_void_p, ctypes.c_int,
        ]
        L.compression_encode_buffer.restype = ctypes.c_size_t
        L.compression_decode_buffer.argtypes = [
            ctypes.c_void_p, ctypes.c_size_t,
            ctypes.c_void_p, ctypes.c_size_t,
            ctypes.c_void_p, ctypes.c_int,
        ]
        L.compression_decode_buffer.restype = ctypes.c_size_t
        L.compression_encode_scratch_buffer_size.argtypes = [ctypes.c_int]
        L.compression_encode_scratch_buffer_size.restype = ctypes.c_size_t
        L.compression_decode_scratch_buffer_size.argtypes = [ctypes.c_int]
        L.compression_decode_scratch_buffer_size.restype = ctypes.c_size_t
        self._enc_scratch = {}
        self._dec_scratch = None
        self._dec_scratch_size = L.compression_decode_scratch_buffer_size(DEFAULT_ALG)

    def alg(self, level):
        return LEVEL_ALG[level]

    def encode_scratch_size(self, level):
        return self.lib.compression_encode_scratch_buffer_size(self.alg(level))

    def decode_scratch_size(self):
        return self._dec_scratch_size

    def _enc_scratch_for(self, level):
        if level not in self._enc_scratch:
            n = self.encode_scratch_size(level)
            self._enc_scratch[level] = ctypes.create_string_buffer(n) if n else None
        return self._enc_scratch[level]

    def _dec_scratch_buf(self):
        if self._dec_scratch is None and self._dec_scratch_size:
            self._dec_scratch = ctypes.create_string_buffer(self._dec_scratch_size)
        return self._dec_scratch

    @staticmethod
    def _ptr(buf):
        return ctypes.addressof(buf) if buf is not None else None

    def encode_into(self, dst, dst_cap, src, src_len, level):
        return self.lib.compression_encode_buffer(
            self._ptr(dst), dst_cap, self._ptr(src), src_len,
            self._ptr(self._enc_scratch_for(level)), self.alg(level))

    def decode_into(self, dst, dst_cap, src, src_len):
        return self.lib.compression_decode_buffer(
            self._ptr(dst), dst_cap, self._ptr(src), src_len,
            self._ptr(self._dec_scratch_buf()), DEFAULT_ALG)

    def encode(self, data, level):
        src = ctypes.create_string_buffer(bytes(data), len(data) or 1)
        cap = encode_cap(len(data))
        dst = ctypes.create_string_buffer(cap)
        n = self.encode_into(dst, cap, src, len(data), level)
        if n == 0 and len(data) > 0:
            cap = len(data) * 2 + 4096  # one retry before declaring failure
            dst = ctypes.create_string_buffer(cap)
            n = self.encode_into(dst, cap, src, len(data), level)
        if n == 0 and len(data) > 0:
            return None
        return bytes(dst.raw[:n])

    def decode(self, blob, out_len):
        if out_len == 0:
            cap = 1
        else:
            cap = out_len
        src = ctypes.create_string_buffer(bytes(blob), len(blob) or 1)
        dst = ctypes.create_string_buffer(cap)
        n = self.decode_into(dst, out_len, src, len(blob))
        if n != out_len:
            return None
        return bytes(dst.raw[:n])

    def meta(self):
        return {
            "lib": LIB_NAME,
            "algorithms": {str(k): hex(v) for k, v in LEVEL_ALG.items()},
            "encode_scratch": {str(k): self.encode_scratch_size(k) for k in LEVEL_ALG},
            "decode_scratch": self.decode_scratch_size(),
        }
