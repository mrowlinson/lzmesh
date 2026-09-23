#!/usr/bin/env python3
"""GAP07B1 runner: own dlopen harness + own block parser. Black-box only, no lldb, no disasm."""
import ctypes, struct, sys, os, time, json, hashlib

OUTDIR = os.path.dirname(os.path.abspath(__file__))
LIBPATH = "/usr/lib/libcompression.dylib"

lib = ctypes.CDLL(LIBPATH)
lib.compression_encode_buffer.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
lib.compression_encode_buffer.restype = ctypes.c_size_t
lib.compression_decode_buffer.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
lib.compression_decode_buffer.restype = ctypes.c_size_t
lib.compression_decode_scratch_buffer_size.argtypes = [ctypes.c_int]
lib.compression_decode_scratch_buffer_size.restype = ctypes.c_size_t
lib.compression_encode_scratch_buffer_size.argtypes = [ctypes.c_int]
lib.compression_encode_scratch_buffer_size.restype = ctypes.c_size_t

class RNG:
    def __init__(self, seed):
        self.s = (seed + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    def next64(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
        z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
        return z ^ (z >> 31)
    def next_u8(self):
        return (self.next64() >> 33) & 0xFF

def gen_per_n(P, N, B, T, seed):
    rng = RNG(seed)
    pat = bytes([i % 251 for i in range(P)])
    buf = bytearray(T)
    for i in range(T):
        buf[i] = pat[i % P]
    off = 0
    while off < T:
        for k in range(B):
            if off + k < T:
                buf[off + k] = rng.next_u8()
        off += N
        if N <= 0:
            break
    return bytes(buf)

def gen_gap(L, G, D, R, seed):
    rng = RNG(seed)
    buf = bytearray()
    for _ in range(D):
        buf.append(rng.next_u8())
    for _ in range(R):
        base = len(buf)
        for k in range(L):
            buf.append(buf[base - D + k] if (base - D + k) >= 0 else rng.next_u8())
        for _ in range(G):
            buf.append(rng.next_u8())
    return bytes(buf)

def gen_rnd(A, T, seed):
    rng = RNG(seed)
    buf = bytearray(T)
    if A >= 256:
        for i in range(T):
            buf[i] = rng.next_u8()
    else:
        for i in range(T):
            buf[i] = rng.next_u8() % A
    return bytes(buf)

def gen_litrun(R, M, REPS, D, seed):
    rng = RNG(seed)
    buf = bytearray()
    for _ in range(D):
        buf.append(rng.next_u8())
    for _ in range(REPS):
        for _ in range(R):
            buf.append(rng.next_u8())
        base = len(buf)
        for k in range(M):
            buf.append(buf[base - D + k])
    return bytes(buf)

TEXT_SENT = b"The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs. How vexingly quick daft zebras jump! "
def gen_text(T, seed):
    rng = RNG(seed)
    buf = bytearray(T)
    for i in range(T):
        buf[i] = TEXT_SENT[i % len(TEXT_SENT)]
    off = 0
    while off < T:
        buf[off] = rng.next_u8()
        off += 512
    return bytes(buf)

def gen_run(V, T):
    return bytes([V]) * T

def encode(src, algo):
    dstlen = len(src) + 1048576 + 64
    dst = ctypes.create_string_buffer(dstlen)
    srcb = ctypes.create_string_buffer(src, len(src)) if len(src) else None
    srcp = ctypes.addressof(srcb) if srcb else None
    n = lib.compression_encode_buffer(ctypes.addressof(dst), dstlen, srcp, len(src), None, algo)
    return bytes(dst.raw[:n]), n

def decode(enc, want_len, algo):
    if want_len == 0:
        dst = ctypes.create_string_buffer(1)
        encb = ctypes.create_string_buffer(enc, len(enc))
        n = lib.compression_decode_buffer(ctypes.addressof(dst), 0, ctypes.addressof(encb), len(enc), None, algo)
        return b"", n
    dst = ctypes.create_string_buffer(want_len)
    encb = ctypes.create_string_buffer(enc, len(enc)) if len(enc) else None
    encp = ctypes.addressof(encb) if encb else None
    n = lib.compression_decode_buffer(ctypes.addressof(dst), want_len, encp, len(enc), None, algo)
    return bytes(dst.raw[:n]), n

def parse_stream(enc):
    blocks = []
    pos = 0
    n = len(enc)
    while True:
        if pos >= n:
            return blocks, "ran-out-no-term"
        tag = enc[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return blocks, f"trailing-after-term pos={pos} n={n}"
            return blocks, None
        elif tag == 0x00:
            if pos + 5 > n:
                return blocks, "trunc-raw-hdr"
            ds = struct.unpack_from('<I', enc, pos+1)[0]
            total = 5 + ds
            if pos + total > n:
                return blocks, "trunc-raw-body"
            blocks.append(dict(idx=len(blocks), tag=0, ds=ds, enclen=total))
            pos += total
        elif tag == 0x01:
            if pos + 9 > n:
                return blocks, "trunc-comp-hdr"
            ds = struct.unpack_from('<I', enc, pos+1)[0]
            bito = struct.unpack_from('<H', enc, pos+5)[0]
            footo = struct.unpack_from('<H', enc, pos+7)[0]
            total = footo + 10
            if pos + total > n:
                return blocks, f"trunc-comp-body footo={footo}"
            fpos = pos + footo
            if fpos + 10 > n:
                return blocks, "trunc-footer"
            flags, tok, lenc, litc, distc = struct.unpack_from('<HHHHH', enc, fpos)
            blocks.append(dict(idx=len(blocks), tag=1, ds=ds, bito=bito, footo=footo, enclen=total,
                               flags=flags, tok=tok, lenc=lenc, litc=litc, distc=distc,
                               m0=flags&7, m1=(flags>>3)&7, m2=(flags>>6)&7, m3=(flags>>9)&7, rsv=(flags>>12)&15))
            pos += total
        else:
            return blocks, f"bad-tag {tag:#x} at {pos}"

CELLS = [
    # T1
    ("T1-01", "PER_N", dict(P=8,N=32,B=1,T=262144,seed=1), 0xE05),
    ("T1-02", "PER_N", dict(P=8,N=16,B=1,T=1048576,seed=1), 0xE05),
    ("T1-03", "PER_N", dict(P=8,N=16,B=1,T=4194304,seed=1), 0xE05),
    ("T1-04", "PER_N", dict(P=16,N=32,B=2,T=1048576,seed=2), 0xE05),
    ("T1-05", "PER_N", dict(P=64,N=64,B=4,T=1048576,seed=3), 0xE05),
    ("T1-06", "PER_N", dict(P=256,N=128,B=8,T=1048576,seed=4), 0xE05),
    ("T1-07", "PER_N", dict(P=1024,N=256,B=16,T=1048576,seed=5), 0xE05),
    ("T1-08", "PER_N", dict(P=8,N=64,B=1,T=1048576,seed=6), 0xE05),
    ("T1-09", "PER_N", dict(P=8,N=8,B=1,T=262144,seed=7), 0xE05),
    ("T1-10", "TEXT", dict(T=1048576,seed=8), 0xE05),
    ("T1-11", "RND", dict(A=4,T=262144,seed=9), 0xE05),
    ("T1-12", "RUN", dict(V=65,T=1048576), 0xE05),
    # T2
    ("T2-01", "PER_N", dict(P=8,N=32,B=1,T=262144,seed=1), 0xE01),
    ("T2-02", "PER_N", dict(P=8,N=16,B=1,T=1048576,seed=1), 0xE01),
    ("T2-03", "PER_N", dict(P=8,N=16,B=1,T=4194304,seed=1), 0xE01),
    ("T2-04", "PER_N", dict(P=16,N=32,B=2,T=1048576,seed=2), 0xE01),
    ("T2-05", "PER_N", dict(P=64,N=64,B=4,T=1048576,seed=3), 0xE01),
    ("T2-06", "PER_N", dict(P=8,N=8,B=1,T=262144,seed=7), 0xE01),
    ("T2-07", "GAP", dict(L=24,G=1,D=8,R=20000,seed=11), 0xE01),
    ("T2-08", "GAP", dict(L=12,G=1,D=8,R=40000,seed=12), 0xE01),
    ("T2-09", "TEXT", dict(T=1048576,seed=8), 0xE01),
    ("T2-10", "RND", dict(A=16,T=262144,seed=13), 0xE01),
    # T3
    ("T3-01", "PER_N", dict(P=8,N=16,B=1,T=262144,seed=1), 0xE00),
    ("T3-02", "TEXT", dict(T=262144,seed=8), 0xE00),
    ("T3-03", "RND", dict(A=256,T=65536,seed=14), 0xE00),
    ("T3-04", "RUN", dict(V=65,T=262144), 0xE00),
    ("T3-05", "PER_N", dict(P=8,N=16,B=1,T=1048576,seed=1), 0xE00),
    ("T3-06", "GAP", dict(L=24,G=1,D=8,R=20000,seed=11), 0xE00),
    ("T3-07", "RND", dict(A=2,T=65536,seed=15), 0xE00),
    ("T3-08", "TEXT", dict(T=65536,seed=8), 0xE00),  # + E05 compare done in post
    ("T3-08b", "TEXT", dict(T=65536,seed=8), 0xE05),
    # T4
    ("T4-01", "RND", dict(A=2,T=1048576,seed=21), 0xE05),
    ("T4-02", "RND", dict(A=4,T=1048576,seed=22), 0xE05),
    ("T4-03", "RND", dict(A=16,T=1048576,seed=23), 0xE05),
    ("T4-04", "RND", dict(A=64,T=1048576,seed=24), 0xE05),
    ("T4-05", "RND", dict(A=256,T=1048576,seed=25), 0xE05),
    ("T4-06", "RND", dict(A=4,T=4194304,seed=22), 0xE05),
    # T5
    ("T5-01", "GAP", dict(L=32,G=1,D=16,R=15000,seed=31), 0xE05),
    ("T5-02", "GAP", dict(L=16,G=1,D=16,R=30000,seed=32), 0xE05),
    ("T5-03", "GAP", dict(L=9,G=1,D=16,R=50000,seed=33), 0xE05),
    ("T5-04", "GAP", dict(L=9,G=1,D=16,R=50000,seed=33), 0xE01),
    ("T5-05", "GAP", dict(L=9,G=0,D=16,R=50000,seed=33), 0xE01),
    ("T5-06", "GAP", dict(L=40,G=2,D=64,R=12000,seed=34), 0xE05),
    ("T5-07", "GAP", dict(L=12,G=2,D=8,R=30000,seed=35), 0xE09),
    ("T5-08", "GAP", dict(L=12,G=1,D=8,R=120000,seed=36), 0xE05),
    ("T5-09", "GAP", dict(L=12,G=1,D=8,R=120000,seed=36), 0xE01),
    ("T5-10", "GAP", dict(L=10,G=3,D=32,R=30000,seed=37), 0xE05),
    ("T5-11", "PER_N", dict(P=8,N=12,B=2,T=2097152,seed=38), 0xE05),
    ("T5-12", "PER_N", dict(P=8,N=12,B=2,T=2097152,seed=38), 0xE01),
    # T6
    ("T6-01", "LITRUN", dict(R=10,M=40,REPS=8000,D=4096,seed=41), 0xE05),
    ("T6-02", "LITRUN", dict(R=50,M=40,REPS=6000,D=4096,seed=42), 0xE05),
    ("T6-03", "LITRUN", dict(R=300,M=100,REPS=2000,D=4096,seed=43), 0xE05),
    ("T6-04", "LITRUN", dict(R=10,M=40,REPS=8000,D=4096,seed=41), 0xE01),
    ("T6-05", "LITRUN", dict(R=10,M=200,REPS=4000,D=4096,seed=44), 0xE05),
    ("T6-06", "LITRUN", dict(R=4,M=12,REPS=20000,D=4096,seed=45), 0xE01),
    ("T6-07", "LITRUN", dict(R=4,M=12,REPS=80000,D=4096,seed=45), 0xE01),
    ("T6-08", "LITRUN", dict(R=4,M=12,REPS=80000,D=4096,seed=45), 0xE05),
]

def gen(cell):
    name, kind, p, algo = cell
    if kind == "PER_N":
        return gen_per_n(p["P"], p["N"], p["B"], p["T"], p["seed"])
    if kind == "GAP":
        return gen_gap(p["L"], p["G"], p["D"], p["R"], p["seed"])
    if kind == "RND":
        return gen_rnd(p["A"], p["T"], p["seed"])
    if kind == "LITRUN":
        return gen_litrun(p["R"], p["M"], p["REPS"], p["D"], p["seed"])
    if kind == "TEXT":
        return gen_text(p["T"], p["seed"])
    if kind == "RUN":
        return gen_run(p["V"], p["T"])
    raise ValueError(kind)

def run_cells(filter_prefix=None):
    logp = os.path.join(OUTDIR, "phase1.log")
    csvp = os.path.join(OUTDIR, "phase1.csv")
    jsop = os.path.join(OUTDIR, "phase1.jsonl")
    logf = open(logp, "w")
    csvf = open(csvp, "w")
    jsf = open(jsop, "w")
    csvf.write("cell,algo,srclen,enclen,nblocks,ncomp,nraw,maxtok,maxlen,maxlit,maxdist,parse_err,dec_ret,mok,elapsed_s\n")
    def log(s):
        logf.write(s + "\n"); logf.flush()
        print(s, flush=True)
    log(f"# GAP07B1 phase1 {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} lib={LIBPATH}")
    for a in (0xE00, 0xE01, 0xE05, 0xE09):
        try:
            ds = lib.compression_decode_scratch_buffer_size(a)
            es = lib.compression_encode_scratch_buffer_size(a)
        except Exception as e:
            ds, es = -1, -1
        log(f"scratch algo={a:#x} dec={ds} enc={es}")
    glob_max_tok = (0, None); glob_max_len = (0, None)
    for cell in CELLS:
        cid = cell[0]
        if filter_prefix and not cid.startswith(filter_prefix):
            continue
        kind, p, algo = cell[1], cell[2], cell[3]
        t0 = time.time()
        try:
            src = gen(cell)
            enc, en = encode(src, algo)
            if en == 0:
                blocks, perr = [], "enc-ret-0"
                maxtok = maxlen = maxlit = maxdist = 0
                ncomp = nraw = 0
                decb, decret = b"", 0
                mok = 0
            else:
                blocks, perr = parse_stream(enc)
                comp = [b for b in blocks if b["tag"] == 1]
                raw = [b for b in blocks if b["tag"] == 0]
                ncomp, nraw = len(comp), len(raw)
                maxtok = max([b["tok"] for b in comp], default=0)
                maxlen = max([b["lenc"] for b in comp], default=0)
                maxlit = max([b["litc"] for b in comp], default=0)
                maxdist = max([b["distc"] for b in comp], default=0)
                decb, decret = decode(enc, len(src), algo)
                mok = 1 if (decret == len(src) and decb == src) else 0
            el = time.time() - t0
            if maxtok > glob_max_tok[0]:
                glob_max_tok = (maxtok, cid)
            if maxlen > glob_max_len[0]:
                glob_max_len = (maxlen, cid)
            csvf.write(f"{cid},{algo:#x},{len(src)},{en},{len(blocks)},{ncomp},{nraw},{maxtok},{maxlen},{maxlit},{maxdist},{perr or ''},{decret},{mok},{el:.2f}\n")
            csvf.flush()
            rec = dict(cell=cid, kind=kind, params=p, algo=hex(algo), srclen=len(src), enclen=en,
                       nblocks=len(blocks), ncomp=ncomp, nraw=nraw, maxtok=maxtok, maxlen=maxlen,
                       maxlit=maxlit, maxdist=maxdist, parse_err=perr, dec_ret=decret, mok=mok,
                       elapsed=round(el,2), blocks=blocks[:60])
            jsf.write(json.dumps(rec) + "\n"); jsf.flush()
            log(f"{cid} algo={algo:#x} src={len(src)} enc={en} blks={len(blocks)}(c{ncomp}/r{nraw}) maxtok={maxtok} maxlen={maxlen} maxlit={maxlit} maxdist={maxdist} perr={perr} decret={decret} mok={mok} t={el:.1f}s")
            if perr:
                log(f"  PARSE-ERR detail: {perr}")
            if mok != 1:
                log(f"  MOK-FAIL srcsha={hashlib.sha256(src).hexdigest()[:16]} encsha={hashlib.sha256(enc).hexdigest()[:16]}")
        except Exception as e:
            import traceback
            log(f"{cid} EXC {e}\n{traceback.format_exc()}")
    log(f"GLOBAL maxTok={glob_max_tok[0]} at {glob_max_tok[1]} maxLen={glob_max_len[0]} at {glob_max_len[1]}")
    logf.close(); csvf.close(); jsf.close()

if __name__ == "__main__":
    filt = sys.argv[1] if len(sys.argv) > 1 else None
    run_cells(filt)
