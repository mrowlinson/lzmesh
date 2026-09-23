"""Port DUT loader: lzmesh_ buffer API via ctypes (shape per lzmesh.h)."""

import ctypes
import os


class DutMissing(Exception):
    pass


class PortDut:
    name = "port"

    def __init__(self, libpath):
        if not libpath or not os.path.exists(libpath):
            raise DutMissing("port lib not found: %r" % (libpath,))
        self.libpath = libpath
        L = self.lib = ctypes.CDLL(libpath)
        L.lzmesh_encode.argtypes = [
            ctypes.c_void_p, ctypes.c_size_t,
            ctypes.c_void_p, ctypes.c_size_t,
            ctypes.c_void_p, ctypes.c_int,
        ]
        L.lzmesh_encode.restype = ctypes.c_size_t
        L.lzmesh_decode.argtypes = [
            ctypes.c_void_p, ctypes.c_size_t,
            ctypes.c_void_p, ctypes.c_size_t,
            ctypes.c_void_p,
        ]
        L.lzmesh_decode.restype = ctypes.c_size_t
        L.lzmesh_encode_scratch_size.argtypes = [ctypes.c_int]
        L.lzmesh_encode_scratch_size.restype = ctypes.c_size_t
        L.lzmesh_decode_scratch_size.argtypes = []
        L.lzmesh_decode_scratch_size.restype = ctypes.c_size_t
        L.lzmesh_decoded_size.argtypes = [ctypes.c_void_p, ctypes.c_size_t]
        L.lzmesh_decoded_size.restype = ctypes.c_size_t
        self._enc_scratch = {}
        self._dec_scratch = None
        self._dec_scratch_size = L.lzmesh_decode_scratch_size()

    def encode_scratch_size(self, level):
        return self.lib.lzmesh_encode_scratch_size(level)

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
        return self.lib.lzmesh_encode(
            self._ptr(dst), dst_cap, self._ptr(src), src_len,
            self._ptr(self._enc_scratch_for(level)), level)

    def decode_into(self, dst, dst_cap, src, src_len):
        return self.lib.lzmesh_decode(
            self._ptr(dst), dst_cap, self._ptr(src), src_len,
            self._ptr(self._dec_scratch_buf()))

    def decoded_size(self, blob):
        src = ctypes.create_string_buffer(bytes(blob), len(blob) or 1)
        return self.lib.lzmesh_decoded_size(self._ptr(src), len(blob))

    def meta(self):
        return {
            "lib": self.libpath,
            "encode_scratch": {str(k): self.encode_scratch_size(k) for k in (0, 1, 5, 9)},
            "decode_scratch": self.decode_scratch_size(),
        }
