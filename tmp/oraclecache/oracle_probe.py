#!/usr/bin/env python3
"""oracle_probe — timing + determinism + structure sample (stage-6 oracle prep).

Own dlopen harness for Apple LZMESH oracle: /usr/lib/libcompression.dylib,
compression_{encode,decode}_buffer with algorithms 0xE00/0xE01/0xE05/0xE09.
No project source read; corpus regen via batterycorpus generator only.
"""
import ctypes
import hashlib
import os
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/batterycorpus")
import gen_corpus as gc  # noqa: E402

LIB = ctypes.CDLL("/usr/lib/libcompression.dylib")
LIB.compression_encode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t,
                                          ctypes.c_char_p, ctypes.c_size_t,
                                          ctypes.c_void_p, ctypes.c_int]
LIB.compression_encode_buffer.restype = ctypes.c_size_t
LIB.compression_decode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t,
                                          ctypes.c_char_p, ctypes.c_size_t,
                                          ctypes.c_void_p, ctypes.c_int]
LIB.compression_decode_buffer.restype = ctypes.c_size_t

LEVELS = (0xE00, 0xE01, 0xE05, 0xE09)


def apple_encode(data, alg):
    n = len(data)
    dst_size = max(64, n + 2048)
    for _ in range(3):
        dst = ctypes.create_string_buffer(dst_size)
        src = ctypes.create_string_buffer(bytes(data), n) if n else None
        got = LIB.compression_encode_buffer(dst, dst_size, src, n, None, alg)
        if got > 0:
            return bytes(dst.raw[:got])
        dst_size *= 4
    return None


def apple_decode(blob, alg, out_size):
    if out_size == 0:
        dst = ctypes.create_string_buffer(1)
        got = LIB.compression_decode_buffer(dst, 0, blob, len(blob), None, alg)
        return b"" if got == 0 else None
    dst = ctypes.create_string_buffer(out_size)
    got = LIB.compression_decode_buffer(dst, out_size, blob, len(blob), None, alg)
    if got == out_size:
        return bytes(dst.raw[:got])
    return None


def walk_tags(blob):
    """Minimal container walk: tags 00(raw)/01(comp)/ff(end). Returns list of
    (tag, decoded_size, footer0|None). footer0 = first u16 of footer region
    for comp blocks (mode/flags word per observed grammar)."""
    import struct
    out = []
    i = 0
    n = len(blob)
    while i < n:
        t = blob[i]
        if t == 0xFF:
            out.append(("end", None, None))
            i += 1
            break
        if t == 0x00:
            if i + 5 > n:
                out.append(("raw-trunc", None, None))
                break
            (ds,) = struct.unpack_from("<I", blob, i + 1)
            out.append(("raw", ds, None))
            i += 5 + ds
        elif t == 0x01:
            if i + 9 > n:
                out.append(("comp-trunc", None, None))
                break
            ds, bso, fo = struct.unpack_from("<IHH", blob, i + 1)
            f0 = None
            if i + fo + 2 <= n:
                (f0,) = struct.unpack_from("<H", blob, i + fo)
            out.append(("comp", ds, f0))
            # advance: footer(10B assumed: 5xu16 per observed) + trailing tag
            i += fo + 10
        else:
            out.append((f"badtag-{t:02x}", None, None))
            break
    out.append(("trailing", n - i, None))
    return out


def main():
    t0 = time.time()
    # timing: full seed 0 at all levels, enc+dec
    cells = 0
    enc_bytes = dec_bytes = 0
    out_total = 0
    fails = []
    t_enc = 0.0
    t_dec = 0.0
    for iid, size, fam, k in gc.plan_for_seed(0):
        data = gc.gen_input(0, size, fam, k)
        for alg in LEVELS:
            a = time.time()
            blob = apple_encode(data, alg)
            t_enc += time.time() - a
            cells += 1
            if blob is None:
                fails.append((iid, hex(alg), "enc-fail"))
                continue
            out_total += len(blob)
            enc_bytes += len(data)
            a = time.time()
            rt = apple_decode(blob, alg, len(data))
            t_dec += time.time() - a
            if rt is None:
                fails.append((iid, hex(alg), "dec-fail"))
            elif rt != data:
                fails.append((iid, hex(alg), "roundtrip-mismatch"))
            else:
                dec_bytes += len(data)
    wall = time.time() - t0
    print(f"seed0: cells={cells} enc_in={enc_bytes} enc_out={out_total} "
          f"wall={wall:.1f}s t_enc={t_enc:.1f}s t_dec={t_dec:.1f}s fails={len(fails)}")
    for f in fails[:10]:
        print("  FAIL", f)
    print(f"extrap77: wall~{wall*77/60:.0f}min enc_out~{out_total*77/1e6:.0f}MB")

    # determinism: 5 inputs x 4 levels, encode twice
    import random
    recs = gc.plan_for_seed(3)[:0]  # noqa
    picks = [r for r in gc.plan_for_seed(7) if r[1] in (0, 1, 100, 4096, 65536)]
    det_ok = True
    for iid, size, fam, k in picks:
        data = gc.gen_input(7, size, fam, k)
        for alg in LEVELS:
            if apple_encode(data, alg) != apple_encode(data, alg):
                det_ok = False
                print("  NONDET", iid, hex(alg))
    print("determ:", "OK" if det_ok else "FAIL", f"({len(picks)} inputs x4)")

    # structure sample: walk a few outputs
    for iid, size, fam, k in [r for r in gc.plan_for_seed(0) if r[1] in (0, 10, 100, 5000)][:8]:
        data = gc.gen_input(0, size, fam, k)
        for alg in (0xE00, 0xE09):
            blob = apple_encode(data, alg)
            h = hashlib.sha256(blob).hexdigest()[:12]
            print(f"  {iid} {hex(alg)} in={len(data)} out={len(blob)} sha={h} "
                  f"walk={walk_tags(blob)}")
    # S3.13 anchor: 16MiB A-run must reproduce spec bytes at some level
    big = b"A" * 16777216
    s313 = bytes.fromhex("0100000001100010004107fff6ffff0009000100050001000000ff")
    for alg in LEVELS:
        blob = apple_encode(big, alg)
        print(f"  s313 {hex(alg)} match={blob == s313} outlen={len(blob) if blob else -1} "
              f"head={(blob[:12].hex() if blob else '-')}")


if __name__ == "__main__":
    main()
