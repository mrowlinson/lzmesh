import ctypes, sys
lib = ctypes.CDLL('/usr/lib/libcompression.dylib')
lib.compression_encode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
lib.compression_encode_buffer.restype = ctypes.c_size_t
lib.compression_encode_scratch_buffer_size.argtypes = [ctypes.c_int]
lib.compression_encode_scratch_buffer_size.restype = ctypes.c_size_t
for n in [16<<20, 64<<20, 256<<20]:
    src = bytes(n)
    scn = lib.compression_encode_scratch_buffer_size(0xE01)
    sc = ctypes.create_string_buffer(scn)
    dst = ctypes.create_string_buffer(1<<20)
    r = lib.compression_encode_buffer(dst, len(dst), src, n, sc, 0xE01)
    open(f'tmp/zeros{n>>20}M.comp','wb').write(dst.raw[:r])
    print(f'zeros {n>>20}M -> {r} bytes', flush=True)
