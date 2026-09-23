#!/usr/bin/env python3
# gapf2 probe — own dlopen harness + own block parser. No forbidden reads.
import ctypes, os, struct, json, sys, time

LIB = ctypes.CDLL("/usr/lib/libcompression.dylib")
LIB.compression_encode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
LIB.compression_encode_buffer.restype = ctypes.c_size_t
LIB.compression_decode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
LIB.compression_decode_buffer.restype = ctypes.c_size_t
LIB.compression_decode_scratch_buffer_size.argtypes = [ctypes.c_int]
LIB.compression_decode_scratch_buffer_size.restype = ctypes.c_size_t
LIB.compression_encode_scratch_buffer_size.argtypes = [ctypes.c_int]
LIB.compression_encode_scratch_buffer_size.restype = ctypes.c_size_t

E05 = 0xE05
OUT = os.path.dirname(os.path.abspath(__file__))

def enc(src: bytes, alg=E05) -> bytes:
    dst = ctypes.create_string_buffer(len(src) * 2 + 64)
    n = LIB.compression_encode_buffer(dst, len(dst), src, len(src), None, alg)
    if n == 0:
        return b""
    return bytes(dst.raw[:n])

def dec(src: bytes, cap: int, alg=E05) -> tuple:
    dst = ctypes.create_string_buffer(cap)
    n = LIB.compression_decode_buffer(dst, cap, src, len(src), None, alg)
    if n == 0:
        return (0, b"")
    return (n, bytes(dst.raw[:n]))

def walk(stream: bytes, expect_ds_sum=None):
    # returns (ok, blocks, err). blocks: list of dicts.
    blocks = []
    pos = 0
    n = len(stream)
    try:
        while True:
            if pos >= n:
                return (False, blocks, f"no-term pos={pos} n={n}")
            tag = stream[pos]
            if tag == 0xFF:
                if pos != n - 1:
                    return (False, blocks, f"term-not-final pos={pos} n={n}")
                s = sum(b["ds"] for b in blocks)
                if expect_ds_sum is not None and s != expect_ds_sum:
                    return (False, blocks, f"walk-sum {s} != {expect_ds_sum}")
                return (True, blocks, "walk-exact")
            elif tag == 0x00:
                if pos + 5 > n: return (False, blocks, "raw-trunc-hdr")
                ds = struct.unpack_from("<I", stream, pos + 1)[0]
                blocks.append({"type": "raw", "pos": pos, "ds": ds, "len": 5 + ds})
                pos += 5 + ds
            elif tag == 0x01:
                if pos + 9 > n: return (False, blocks, "comp-trunc-hdr")
                ds = struct.unpack_from("<I", stream, pos + 1)[0]
                bo = struct.unpack_from("<H", stream, pos + 5)[0]
                fo = struct.unpack_from("<H", stream, pos + 7)[0]
                blocks.append({"type": "comp", "pos": pos, "ds": ds, "bo": bo, "fo": fo, "len": fo + 10})
                pos += fo + 10
            else:
                return (False, blocks, f"badtag {tag:#x} at {pos}")
    except Exception as e:
        return (False, blocks, f"exc {e}")

def footer(stream: bytes, b):
    if b["type"] != "comp": return {}
    p = b["pos"] + b["fo"]
    fl, tc, lc, litc, dc = struct.unpack_from("<HHHHH", stream, p)
    return {"flags": fl, "tok": tc, "len": lc, "lit": litc, "dist": dc,
            "m_lit": fl & 7, "m_tok": (fl >> 3) & 7, "m_len": (fl >> 6) & 7, "m_dist": (fl >> 9) & 7,
            "resv": (fl >> 12) & 15}

def xorshift32(state):
    while True:
        state ^= (state << 13) & 0xFFFFFFFF
        state ^= (state >> 17) & 0xFFFFFFFF
        state ^= (state << 5) & 0xFFFFFFFF
        state &= 0xFFFFFFFF
        yield state

def carrier_bytes(n, seed=0xF2C0FFEE, alpha=16):
    g = xorshift32(seed)
    return bytes(next(g) % alpha for _ in range(n))

def tail_fill(n, seed=0xB001337):
    g = xorshift32(seed)
    return bytes(next(g) & 0xFF for _ in range(n))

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

def text_bytes(n):
    out = bytearray()
    while len(out) < n:
        out += TEXT
    return bytes(out[:n])

def mixed_context(n, r):
    car = carrier_bytes(n)
    txt = text_bytes(n)
    out = bytearray(n)
    nch = (n + 63) // 64
    thr = round(100 * r)
    for i in range(nch):
        s = i * 64; e = min(n, s + 64)
        use_text = ((i * 37) % 100) < thr
        src = txt if use_text else car
        out[s:e] = src[s:e]
    return bytes(out)

def build_pair(r, L, D, N=8192, Lt=32):
    ctxlen = N - Lt
    ctx = mixed_context(ctxlen, r)
    R = tail_fill(Lt, seed=0xB001337)
    B = ctx + R
    seg = ctx[ctxlen - D: ctxlen - D + L]
    assert len(seg) == L
    M = ctx + seg + R[L:]
    assert len(B) == N and len(M) == N
    return B, M

def mok(inp: bytes, stream: bytes):
    if not stream:
        return (False, "enc0")
    n, out = dec(stream, len(inp))
    if n != len(inp) or out != inp:
        return (False, f"dec-mismatch n={n} want={len(inp)}")
    ok, blocks, err = walk(stream, expect_ds_sum=len(inp))
    if not ok:
        return (False, f"walk-fail {err}")
    return (True, f"nblocks={len(blocks)} types={[b['type'][0] for b in blocks]}")

def run_cell(cid, r, L, D, pred_gain, pred_take):
    B, M = build_pair(r, L, D)
    eB = enc(B); eM = enc(M)
    gain = len(eB) - len(eM)
    okB, mB = mok(B, eB)
    okM, mM = mok(M, eM)
    okWB, blB, _ = walk(eB, len(B))
    okWM, blM, _ = walk(eM, len(M))
    fB = footer(eB, blB[0]) if okWB and blB and blB[0]["type"] == "comp" else {}
    fM = footer(eM, blM[0]) if okWM and blM and blM[0]["type"] == "comp" else {}
    take_solo = gain >= 2
    dlit = (fM.get("lit", -1) - fB.get("lit", -1)) if (fB and fM) else 9999
    dtok = (fM.get("tok", -1) - fB.get("tok", -1)) if (fB and fM) else 9999
    ddist = (fM.get("dist", -1) - fB.get("dist", -1)) if (fB and fM) else 9999
    take_lit = (dlit <= -max(2, L - 2)) if (fB and fM) else False
    row = {"cell": cid, "r": r, "L": L, "D": D, "lenB": len(eB), "lenM": len(eM),
           "gain": gain, "take_solo": take_solo, "take_lit": take_lit,
           "dlit": dlit, "dtok": dtok, "ddist": ddist,
           "pred_gain": pred_gain, "pred_take": pred_take,
           "mokB": okB, "mokM": okM, "mB": mB, "mM": mM,
           "fB": fB, "fM": fM}
    return row

def main():
    t0 = time.time()
    logp = os.path.join(OUT, "run2-transcript.log")
    jsp = os.path.join(OUT, "cells2.jsonl")
    log = open(logp, "w")
    js = open(jsp, "w")
    def emit(s):
        log.write(s + "\n"); log.flush()
        print(s, flush=True)
    emit(f"# gapf2 run start {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}")
    emit(f"dec_scratch={LIB.compression_decode_scratch_buffer_size(E05)} enc_scratch={LIB.compression_encode_scratch_buffer_size(E05)}")
    LSET = [3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
    RUNGS = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
    LSTAR = {0.0: 9, 0.2: 9, 0.4: 10, 0.6: 11, 0.8: 13, 1.0: 14}
    def pred(r, L):
        ls = LSTAR[r]
        if L < ls - 0.5:
            pt = "NOTAKE" if L < ls - 1 + 0.5 else "NOTAKE-bord"
            return ("0±1" if L < ls - 1 else "0..+2", pt)
        else:
            g0 = 2 + (L - ls)
            return (f"+{g0}..+{g0+2}", "TAKE")
    n = 0
    for ri, r in enumerate(RUNGS):
        for L in LSET:
            cid = f"F2-R{ri}-L{L:02d}"
            pg, pt = pred(r, L)
            row = run_cell(cid, r, L, 2048, pg, pt)
            js.write(json.dumps(row) + "\n"); js.flush()
            emit(f"{cid} r={r} L={L} D=2048 lenB={row['lenB']} lenM={row['lenM']} gain={row['gain']:+d} pred={pg}/{pt} mok={row['mokB'] and row['mokM']} dlit={row['dlit']} dtok={row['dtok']} ddist={row['ddist']} takelit={row['take_lit']} {row['mM']}")
            n += 1
    emit(f"# main done n={n}")
    for r, ri in [(0.0, 0), (0.6, 3), (1.0, 5)]:
        for D in [256, 1024, 4096]:
            for L in [7, 10]:
                cid = f"F2-C-R{ri}-D{D:05d}-L{L:02d}"
                pg, pt = pred(r, L) if D == 2048 else ("?", "?")
                if D != 2048:
                    # cost-shifted preds from deck
                    key = (r, D, L)
                    cpred = {(0.0,256,7):("0..+1","NOTAKE"),(0.0,256,10):("+3..+6","TAKE"),
                    (0.0,1024,7):("0±1","NOTAKE"),(0.0,1024,10):("+3..+5","TAKE"),
                    (0.0,4096,7):("0±1","NOTAKE"),(0.0,4096,10):("+2..+4","TAKE"),
                    (0.6,256,7):("0±1","NOTAKE"),(0.6,256,10):("+1..+3","BORDERLINE-TAKE"),
                    (0.6,1024,7):("0±1","NOTAKE"),(0.6,1024,10):("0..+2","NOTAKE-bord"),
                    (0.6,4096,7):("0±1","NOTAKE"),(0.6,4096,10):("0±1","NOTAKE"),
                    (1.0,256,7):("0±1","NOTAKE"),(1.0,256,10):("0..+1","NOTAKE"),
                    (1.0,1024,7):("0±1","NOTAKE"),(1.0,1024,10):("0..+1","NOTAKE"),
                    (1.0,4096,7):("0±1","NOTAKE"),(1.0,4096,10):("0±1","NOTAKE")}
                    pg, pt = cpred[key]
                row = run_cell(cid, r, L, D, pg, pt)
                js.write(json.dumps(row) + "\n"); js.flush()
                emit(f"{cid} r={r} L={L} D={D} lenB={row['lenB']} lenM={row['lenM']} gain={row['gain']:+d} pred={pg}/{pt} mok={row['mokB'] and row['mokM']} dlit={row['dlit']} dtok={row['dtok']} ddist={row['ddist']} takelit={row['take_lit']} {row['mM']}")
                n += 1
    emit(f"# total pairs={n} elapsed={time.time()-t0:.1f}s")
    log.close(); js.close()

if __name__ == "__main__":
    main()
