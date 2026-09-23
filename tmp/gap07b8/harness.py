# GAP07B8 harness — own dlopen + own block parser — Apple TEXT black-box only
# terse. usage: python3 harness.py CELL <selector> <gen> <n> [seed] | SWEEP <file>
import ctypes, ctypes.util, struct, sys, os, hashlib, json

LIBPATH = "/usr/lib/libcompression.dylib"
lib = ctypes.CDLL(LIBPATH)
lib.compression_encode_buffer.restype = ctypes.c_size_t
lib.compression_encode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
lib.compression_decode_buffer.restype = ctypes.c_size_t
lib.compression_decode_buffer.argtypes = [ctypes.c_char_p, ctypes.c_size_t, ctypes.c_char_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
lib.compression_decode_scratch_buffer_size.restype = ctypes.c_size_t
lib.compression_decode_scratch_buffer_size.argtypes = [ctypes.c_int]
lib.compression_encode_scratch_buffer_size.restype = ctypes.c_size_t
lib.compression_encode_scratch_buffer_size.argtypes = [ ctypes.c_int]

E00, E01, E05, E09 = 0xE00, 0xE01, 0xE05, 0xE09

def enc(src: bytes, alg: int) -> bytes:
    n = len(src)
    cap = max(n + 1024, 65536)
    dst = ctypes.create_string_buffer(cap)
    r = lib.compression_encode_buffer(dst, cap, src, n, None, alg)
    return bytes(dst.raw[:r])

def dec(src: bytes, cap: int, alg: int = E05) -> tuple:
    dst = ctypes.create_string_buffer(max(cap, 1))
    r = lib.compression_decode_buffer(dst, max(cap, 1), src, len(src), None, alg)
    return (r, bytes(dst.raw[:r]) if r else b"")

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def walk(encb: bytes):
    # own parser per S2. returns (blocks, endpos, ok, err)
    blks = []
    p = 0
    n = len(encb)
    while True:
        if p >= n: return (blks, p, False, "no-end")
        t = encb[p]
        if t == 0xFF:
            return (blks, p, True, "" if p == n - 1 else "trail:%d" % (n - 1 - p))
        if t == 0x00:
            if p + 5 > n: return (blks, p, False, "raw-hdr-trunc")
            ds = u32(encb, p + 1)
            blks.append({"tag": 0, "pos": p, "ds": ds, "blen": 5 + ds})
            p += 5 + ds
        elif t == 0x01:
            if p + 9 > n: return (blks, p, False, "comp-hdr-trunc")
            ds = u32(encb, p + 1); bo = u16(encb, p + 5); fo = u16(encb, p + 7)
            blen = fo + 10
            blks.append({"tag": 1, "pos": p, "ds": ds, "bo": bo, "fo": fo, "blen": blen})
            p += blen
        else:
            return (blks, p, False, "badtag:%02x" % t)

def footer(encb: bytes, b):
    p = b["pos"]; fo = b["fo"]
    o = p + fo
    fl = u16(encb, o); tc = u16(encb, o + 2); lc = u16(encb, o + 4)
    litc = u16(encb, o + 6); dc = u16(encb, o + 8)
    modes = [(fl >> s) & 7 for s in (0, 3, 6, 9)]
    return {"flags": fl, "res": (fl >> 12) & 15, "modes": modes, "tc": tc, "lc": lc, "litc": litc, "dc": dc}

def lanes(encb: bytes, b):
    # S3.3 layout. returns dict or err
    p = b["pos"]; bo = b["bo"]; fo = b["fo"]
    rs = fo - bo
    if rs <= 0: return {"rs": 0, "empty": True}
    reg = encb[p + bo:p + fo]
    ib = reg[-1] >> 3
    if not (1 <= ib <= 31): return {"rs": rs, "err": "ib=%d" % ib}
    idxsz = max(4, (7 * ib + 12) // 8)
    if rs <= idxsz: return {"rs": rs, "ib": ib, "err": "rs<=idxsz"}
    pay = rs - idxsz
    lens = []
    acc = 0
    idx = reg[pay:]
    # unpack 7 fields LSB-first contiguous
    bitbuf = 0; nbits = 0; by = 0
    for i in range(7):
        while nbits < ib:
            bitbuf |= idx[by] << nbits; by += 1; nbits += 8
        lens.append(bitbuf & ((1 << ib) - 1))
        bitbuf >>= ib; nbits -= ib
    lane7 = pay - sum(lens)
    return {"rs": rs, "ib": ib, "idxsz": idxsz, "pay": pay, "lanes": lens + [lane7]}

class Lane:
    def __init__(self, encb: bytes, base: int, start: int, pay: int):
        self.encb = encb; self.base = base; self.bit = start * 8; self.pay = pay
        self.w = 0; self.have = 0
    def refill(self):
        # LSB-first 64b window w/ sentinel per S3.4 (behavioral equiv)
        # S3.4.a: 8B look-ahead lands in whole remaining src, not just region
        bo = self.bit // 8; bi = self.bit % 8
        if self.bit > self.pay * 8: return False
        if self.base + bo + 8 > len(self.encb): return False
        v = struct.unpack_from("<Q", self.encb, self.base + bo)[0] >> bi
        v |= (1 << 63)
        self.w = v; self.have = 64 - bi
        return True
    def take(self, n):
        if n == 0: return 0
        v = self.w & ((1 << n) - 1)
        self.w >>= n; self.have -= n; self.bit += n
        return v

def revbits(c, L):
    r = 0
    for i in range(L): r = (r << 1) | ((c >> i) & 1)
    return r

def build_table(lengths):
    maxl = max(lengths) if max(lengths) > 0 else 0
    if maxl == 0 or maxl > 10: return None, "maxl=%d" % maxl
    kraft = sum((1 << (10 - L)) for L in lengths if L)
    if kraft != 1024: return None, "kraft=%d" % kraft
    cnt = [0] * 11
    for L in lengths:
        if L: cnt[L] += 1
    code = 0; first = {}
    for ln in range(1, maxl + 1):
        code = (code + cnt[ln - 1]) << 1
        first[ln] = code
    nxt = dict(first)
    tab = [None] * (1 << maxl)
    for s, L in enumerate(lengths):
        if not L: continue
        idx = revbits(nxt[L], L); nxt[L] += 1
        st = 1 << L
        e = (s << 8) | L
        j = idx
        while j < len(tab):
            tab[j] = e; j += st
    if any(x is None for x in tab): return None, "holes"
    return (tab, maxl), ""

def huff_dump(encb: bytes, b, f):
    # best-effort symbol dump for HUFFMAN substreams. returns dict.
    out = {"ok": False, "log": []}
    try:
        L = lanes(encb, b)
        if L.get("err") or L.get("rs", 0) == 0:
            out["log"].append("lanes-err:%s" % L.get("err", "empty")); return out
        p = b["pos"]; base = p + b["bo"]
        pay = L["pay"]; starts = [0]
        for x in L["lanes"][:-1]: starts.append(starts[-1] + x)
        if any(s > pay for s in starts) or L["lanes"][-1] < 0:
            out["log"].append("lane-oob"); return out
        rds = [Lane(encb, base, s, pay) for s in starts]
        for r in rds:
            if not r.refill(): out["log"].append("refill-fail"); return out
        counts = [f["litc"], f["tc"], f["lc"], f["dc"]]
        syms = []
        for si in range(4):
            if f["modes"][si] != 2:
                syms.append(None); continue
            # header from lane0 only: refill, 11x3b, refill, 32b bitmap
            if not rds[0].refill(): out["log"].append("h0-ref"); return out
            meta = [rds[0].take(3) for _ in range(11)]
            if not rds[0].refill(): out["log"].append("h1-ref"); return out
            gb = rds[0].take(32)
            if gb == 0: out["log"].append("gb0"); return out
            mt, e = build_table(meta + [0] * 245)
            if mt is None: out["log"].append("meta-%s" % e); return out
            (mtab, mmax) = mt
            used = 8 * bin(gb).count("1")
            # decode `used` lengths round-robin batch40 w/ all-lane refill
            got = []
            i = 0
            while len(got) < used:
                for r in rds:
                    if not r.refill(): out["log"].append("batch-ref"); return out
                for k in range(40):
                    if len(got) >= used: break
                    ln = rds[(i) % 8]
                    e2 = mtab[ln.w & ((1 << mmax) - 1)]
                    ln.take(e2 & 0xFF); got.append(e2 >> 8); i += 1
            lens = [0] * 256; gi = 0
            for g in range(32):
                if gb & (1 << g):
                    for k in range(8): lens[8 * g + k] = got[gi]; gi += 1
            st, e = build_table(lens)
            if st is None: out["log"].append("main-%s" % e); return out
            (tab, mx) = st
            n = counts[si]
            vals = []
            i = 0
            while len(vals) < n:
                for r in rds:
                    if not r.refill(): out["log"].append("sbatch-ref"); return out
                for k in range(40):
                    if len(vals) >= n: break
                    ln = rds[i % 8]
                    e2 = tab[ln.w & ((1 << mx) - 1)]
                    ln.take(e2 & 0xFF); vals.append(e2 >> 8); i += 1
            syms.append({"n": n, "sha": hashlib.sha256(bytes(vals)).hexdigest()[:16],
                         "u": len(set(vals)), "maxl": mx, "gbpc": bin(gb).count("1")})
        out["ok"] = True; out["syms"] = syms
        return out
    except Exception as e:
        out["log"].append("exc:%r" % e); return out

# ---------- corpora ----------
def g_run(n, ch=0x41): return bytes([ch]) * n
def g_text(n, seed=1):
    s = b"The quick brown fox jumps over the lazy dog. Pack my box with five dozen liquor jugs! "
    out = bytearray()
    x = seed & 0xFFFFFFFF
    while len(out) < n:
        out += s
        # light deterministic mutation for seed variety
        if seed > 1 and len(out) < n:
            x = (x * 1103515245 + 12345) & 0x7FFFFFFF
            out += bytes([(x >> 16) & 0xFF])
    return bytes(out[:n])
def g_rand(n, alpha=256, seed=1):
    x = (seed * 2654435761) & 0xFFFFFFFF or 1
    o = bytearray(n)
    for i in range(n):
        x ^= (x << 13) & 0xFFFFFFFF; x &= 0xFFFFFFFF
        x ^= x >> 17; x ^= (x << 5) & 0xFFFFFFFF; x &= 0xFFFFFFFF
        o[i] = x % alpha
    return bytes(o)
def g_per(n, per=8, seed=0):
    base = g_rand(per, 256, seed + 7)
    return (base * ((n // per) + 1))[:n]
def g_matchdist(n, dist, mlen, seed=0):
    # literals then one long match at dist
    pre = g_rand(dist, 256, seed + 1)
    out = bytearray(pre)
    while len(out) < n:
        take = min(mlen, n - len(out))
        for i in range(take): out.append(out[len(out) - dist])
        if len(out) < n: out += g_rand(1, 256, seed + len(out))
    return bytes(out[:n])
def g_tailmerge(n, tail=200, seed=0):
    # compressible head + incompressible tail (tail-merge probe)
    h = g_text(max(n - tail, 0), seed + 1)
    t = g_rand(min(tail, n), 256, seed + 99)
    return h + t
def g_rawsplit(n, seed=0):
    # alternating compressible/incompressible segments
    segs = [g_text(5000, seed + i) if i % 2 == 0 else g_rand(5000, 256, seed + i) for i in range((n // 5000) + 1)]
    return b"".join(segs)[:n]

GENS = {"run": g_run, "text": g_text, "rand": g_rand, "per": g_per, "matchdist": g_matchdist,
        "tailmerge": g_tailmerge, "rawsplit": g_rawsplit}

def cell(alg, gen, n, seed=1, **kw):
    src = GENS[gen](n, **kw) if kw else GENS[gen](n) if gen in ("run",) else (
        GENS[gen](n, seed) if gen in ("text",) else GENS[gen](n))
    # above fallback too clever; redo explicit:
    if gen == "run": src = g_run(n, kw.get("ch", 0x41))
    elif gen == "text": src = g_text(n, seed)
    elif gen == "rand": src = g_rand(n, kw.get("alpha", 256), seed)
    elif gen == "per": src = g_per(n, kw.get("per", 8), seed)
    elif gen == "matchdist": src = g_matchdist(n, kw.get("dist", 1000), kw.get("mlen", 500), seed)
    elif gen == "tailmerge": src = g_tailmerge(n, kw.get("tail", 200), seed)
    elif gen == "rawsplit": src = g_rawsplit(n, seed)
    e = enc(src, alg)
    blks, endp, ok, err = walk(e)
    ds_sum = sum(b["ds"] for b in blks)
    # decode capacity = input len (MOK check)
    r, d = dec(e, max(len(src), 1))
    mok = (r == len(src) and d == src)
    det = {"alg": hex(alg), "gen": gen, "n": n, "seed": seed, "kw": kw, "elen": len(e),
           "nblk": len(blks), "walkok": ok, "walkerr": err, "dssum": ds_sum, "mok": mok,
           "declen": r, "endpos": endp, "ratio": round(len(e) / max(n, 1), 4)}
    bdet = []
    for b in blks:
        if b["tag"] == 0:
            bdet.append({"tag": 0, "ds": b["ds"], "blen": b["blen"]})
        else:
            f = footer(e, b); L = lanes(e, b)
            h = huff_dump(e, b, f) if any(m == 2 for m in f["modes"]) else {"ok": None, "log": ["no-H"]}
            bdet.append({"tag": 1, "ds": b["ds"], "bo": b["bo"], "fo": b["fo"], "blen": b["blen"],
                         "flags": f["flags"], "modes": f["modes"], "tc": f["tc"], "lc": f["lc"],
                         "litc": f["litc"], "dc": f["dc"], "lanes": L, "huff": h})
    det["blocks"] = bdet
    det["esha"] = hashlib.sha256(e).hexdigest()[:16]
    return det

def fmtdet(d):
    L = ["cell alg=%s gen=%s n=%d seed=%d kw=%s elen=%d nblk=%d walk=%s/%s dssum=%d mok=%s declen=%d esha=%s ratio=%.4f" % (
        d["alg"], d["gen"], d["n"], d["seed"], d["kw"], d["elen"], d["nblk"], d["walkok"], d["walkerr"], d["dssum"], d["mok"], d["declen"], d["esha"], d["ratio"])]
    for i, b in enumerate(d["blocks"]):
        if b["tag"] == 0:
            L.append("  b%d RAW ds=%d blen=%d" % (i, b["ds"], b["blen"]))
        else:
            ln = b["lanes"]
            L.append("  b%d COMP ds=%d bo=%d fo=%d blen=%d flags=%04x modes=%s tc=%d lc=%d litc=%d dc=%d lanes=%s huff=%s" % (
                i, b["ds"], b["bo"], b["fo"], b["blen"], b["flags"], b["modes"], b["tc"], b["lc"], b["litc"], b["dc"],
                ("rs=%s" % ln.get("rs")) + (",ib=%s" % ln.get("ib") if "ib" in ln else "") + (",pay=%s" % ln.get("pay") if "pay" in ln else "") + (",L=%s" % ln.get("lanes") if "lanes" in ln else "") + (",ERR=%s" % ln.get("err") if ln.get("err") else ""),
                ("OK " + str(b["huff"].get("syms")) if b["huff"].get("ok") else ("NONE" if b["huff"].get("ok") is None else "FAIL " + str(b["huff"].get("log"))))))
    return "\n".join(L)

if __name__ == "__main__":
    import ast
    if len(sys.argv) < 2: print("CELL|SWEEP"); sys.exit(1)
    if sys.argv[1] == "CELL":
        alg = int(sys.argv[2], 0); gen = sys.argv[3]; n = int(sys.argv[4])
        seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
        kw = ast.literal_eval(sys.argv[6]) if len(sys.argv) > 6 else {}
        d = cell(alg, gen, n, seed, **kw)
        print(fmtdet(d))
    elif sys.argv[1] == "SWEEP":
        # file with lines: id alg gen n seed kwjson
        tot = 0
        for line in open(sys.argv[2]):
            line = line.strip()
            if not line or line.startswith("#"): continue
            parts = line.split()
            cid, alg, gen, n = parts[0], int(parts[1], 0), parts[2], int(parts[3])
            seed = int(parts[4]) if len(parts) > 4 else 1
            kw = json.loads(parts[5]) if len(parts) > 5 else {}
            d = cell(alg, gen, n, seed, **kw)
            print("### " + cid)
            print(fmtdet(d)); print()
            tot += 1
        print("SWEEP-DONE cells=%d" % tot, file=sys.stderr)
