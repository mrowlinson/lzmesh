#!/usr/bin/env python3
# gapf2 run4 — candidate-texture sweep + level control. Own harness/parser.
import ctypes, os, struct, json, time

LIB = ctypes.CDLL("/usr/lib/libcompression.dylib")
LIB.compression_encode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
LIB.compression_encode_buffer.restype = ctypes.c_size_t
LIB.compression_decode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
LIB.compression_decode_buffer.restype = ctypes.c_size_t
E05 = 0xE05
OUT = os.path.dirname(os.path.abspath(__file__))

def enc(src, alg):
    dst = ctypes.create_string_buffer(len(src) * 2 + 64)
    n = LIB.compression_encode_buffer(dst, len(dst), src, len(src), None, alg)
    return b"" if n == 0 else bytes(dst.raw[:n])

def dec(src, cap, alg=E05):
    dst = ctypes.create_string_buffer(cap)
    n = LIB.compression_decode_buffer(dst, cap, src, len(src), None, alg)
    return (0, b"") if n == 0 else (n, bytes(dst.raw[:n]))

def walk(stream, expect):
    blocks, pos, n = [], 0, len(stream)
    while True:
        if pos >= n: return (False, blocks, "no-term")
        tag = stream[pos]
        if tag == 0xFF:
            if pos != n - 1: return (False, blocks, "term-not-final")
            s = sum(b["ds"] for b in blocks)
            if s != expect: return (False, blocks, f"sum{s}")
            return (True, blocks, "walk-exact")
        elif tag == 0x00:
            ds = struct.unpack_from("<I", stream, pos + 1)[0]
            blocks.append({"type": "raw", "pos": pos, "ds": ds}); pos += 5 + ds
        elif tag == 0x01:
            ds = struct.unpack_from("<I", stream, pos + 1)[0]
            bo = struct.unpack_from("<H", stream, pos + 5)[0]
            fo = struct.unpack_from("<H", stream, pos + 7)[0]
            blocks.append({"type": "comp", "pos": pos, "ds": ds, "bo": bo, "fo": fo}); pos += fo + 10
        else: return (False, blocks, f"badtag{tag:#x}")

def footer(stream, b):
    if b["type"] != "comp": return {}
    fl, tc, lc, litc, dc = struct.unpack_from("<HHHHH", stream, b["pos"] + b["fo"])
    return {"flags": fl, "tok": tc, "len": lc, "lit": litc, "dist": dc}

def xs(seed):
    s = seed & 0xFFFFFFFF
    while True:
        s ^= (s << 13) & 0xFFFFFFFF; s ^= (s >> 17); s ^= (s << 5) & 0xFFFFFFFF; s &= 0xFFFFFFFF
        yield s

def prng(n, seed, alpha=256):
    g = xs(seed)
    return bytes(next(g) % alpha for _ in range(n))

TEXT = (
    "the lazy parser walks the buffer and scores each match by length and distance. "
    "short matches near the cursor cost little to code while far matches pay extra bits. "
    "a run of literal bytes flows through the huffman lanes in round robin order. "
    "the footer records four counts and twelve mode bits for the four substreams. "
    "recent distances persist across block bounds while tables reset each block. "
    "the encoder budget doubles each block until it reaches its steady cap. "
    "backwards extension over prior literals can rescue an otherwise weak match. "
    "reserved flag bits stay zero in all observed apple output today. "
).encode()

def mixed(n, r):
    car = prng(n, 0xF2C0FFEE, 16)
    txt = (TEXT * ((n // len(TEXT)) + 1))[:n]
    out = bytearray(n); thr = round(100 * r)
    for i in range((n + 63) // 64):
        s0, e0 = i * 64, min(n, i * 64 + 64)
        src = txt if ((i * 37) % 100) < thr else car
        out[s0:e0] = src[s0:e0]
    return bytes(out)

def count_occ(hay, ndl):
    c, i = 0, 0
    while True:
        i = hay.find(ndl, i)
        if i < 0: return c
        c += 1; i += 1

def textuniq_U(ctx, L, seed0):
    # text-like bytes rarely unique in text ctx; mutate tail bytes until unique
    pool = (TEXT * 40)
    for t in range(60):
        off = (seed0 + t * 131) % (len(pool) - L)
        U = bytearray(pool[off:off + L])
        U[-1] = (U[-1] + t + 1) % 256  # force rarity, keep text-like head
        U = bytes(U)
        if count_occ(ctx, U) == 0:
            return U, True
    return bytes(pool[:L]), False

def build(ctxlen, r, L, D, site, tex, seed0):
    base = bytearray(mixed(ctxlen, r))
    S = site - D
    assert S >= 0
    if tex == "RAND":
        for t in range(8):
            U = prng(L, seed0 + t * 7919)
            if count_occ(bytes(base), U) == 0:
                break
        else: return bytes(base), S, U, U, False
        V = prng(L, seed0 + 0x5EED)
        if count_occ(bytes(base), V) != 0 or V == U:
            V = prng(L, seed0 + 0xBEAD)
        uniq = count_occ(bytes(base), V) == 0 and V != U
    else:
        U, uok = textuniq_U(bytes(base), L, seed0)
        V = prng(L, seed0 + 0x5EED)
        uniq = uok and count_occ(bytes(base), V) == 0
    base[S:S + L] = U
    return bytes(base), S, U, V, uniq

def mok(inp, stream, alg=E05):
    if not stream: return (False, "enc0")
    n, out = dec(stream, len(inp), alg)
    if n != len(inp) or out != inp: return (False, f"decmis n={n}")
    ok, _, err = walk(stream, len(inp))
    return ((True, "mok") if ok else (False, f"walk:{err}"))

def cell(cid, r, L, D, tex, alg, N=8192, site=4096):
    ctx, S, U, V, uniq = build(N, r, L, D, site, tex, 0xC000 + (hash(cid) % 99991))
    B = ctx[:site] + V + ctx[site + L:]
    M = ctx[:site] + U + ctx[site + L:]
    cuB, cuM = count_occ(B, U), count_occ(M, U)
    eB, eM = enc(B, alg), enc(M, alg)
    gain = len(eB) - len(eM)
    okB, mB = mok(B, eB); okM, mM = mok(M, eM)
    okWB, blB, _ = walk(eB, N); okWM, blM, _ = walk(eM, N)
    fB = footer(eB, blB[0]) if okWB and blB and blB[0]["type"] == "comp" else {}
    fM = footer(eM, blM[0]) if okWM and blM and blM[0]["type"] == "comp" else {}
    dlit = fM.get("lit", -1) - fB.get("lit", -1) if fB and fM else 9999
    dtok = fM.get("tok", -1) - fB.get("tok", -1) if fB and fM else 9999
    ddist = fM.get("dist", -1) - fB.get("dist", -1) if fB and fM else 9999
    take = (dlit <= -max(2, L - 2)) if fB and fM else False
    return {"cell": cid, "r": r, "L": L, "D": D, "tex": tex, "alg": hex(alg), "uniq": uniq,
            "countB": cuB, "countM": cuM, "lenB": len(eB), "lenM": len(eM), "gain": gain,
            "take": take, "dlit": dlit, "dtok": dtok, "ddist": ddist,
            "mok": bool(okB and okM), "fB": fB, "fM": fM}

def main():
    log = open(os.path.join(OUT, "run4-transcript.log"), "w")
    js = open(os.path.join(OUT, "cells4.jsonl"), "w")
    def emit(s): log.write(s + "\n"); log.flush(); print(s, flush=True)
    emit("# run4 start " + time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
    rows = []
    def run(cid, *a):
        row = cell(cid, *a); rows.append(row)
        js.write(json.dumps(row) + "\n"); js.flush()
        emit(f"{cid} r={row['r']} L={row['L']} tex={row['tex']} alg={row['alg']} uniq={row['uniq']} cB={row['countB']} cM={row['countM']} lenB={row['lenB']} lenM={row['lenM']} gain={row['gain']:+d} take={row['take']} dlit={row['dlit']} dtok={row['dtok']} ddist={row['ddist']} mok={row['mok']}")
    for L in [3, 5, 7, 9, 11, 14]:
        run(f"F4-RAND-r1-L{L:02d}", 1.0, L, 2048, "RAND", E05)
    for L in [5, 7, 9, 11, 14]:
        run(f"F4-TEXT-r1-L{L:02d}", 1.0, L, 2048, "TEXT", E05)
    for r in [0.0, 0.5]:
        for L in [3, 7, 14]:
            run(f"F4-RAND-r{r}-L{L:02d}", r, L, 2048, "RAND", E05)
    for L in [7, 11]:
        run(f"F4-TEXT-r05-L{L:02d}", 0.5, L, 2048, "TEXT", E05)
    for alg, nm in [(0xE00, "E00"), (0xE01, "E01"), (0xE09, "E09")]:
        for L in [3, 7]:
            run(f"F4-RAND-{nm}-L{L:02d}", 1.0, L, 2048, "RAND", alg)
    emit(f"# run4 total={len(rows)}")
    log.close(); js.close()

if __name__ == "__main__":
    main()
