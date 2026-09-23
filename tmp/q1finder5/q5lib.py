#!/usr/bin/env python3
"""q5lib — own reimpl: builders, hash triple, solver, lane reader. No copies."""
import math, struct, subprocess, os

HERE = os.path.dirname(os.path.abspath(__file__))
QH5 = os.path.join(HERE, "qh5")

C1 = 0x995D97CB4C1DB100
C2 = 0x97CB4C1DB1000000
C3 = 0x3779B100
M64 = (1 << 64) - 1

def hash_bits(n, cap=18):
    return min(cap, math.floor(math.log2(n + 1)) + 5)

def h1_of(w64, hb):
    return ((w64 * C1) & M64) >> (64 - hb)

def h2_of(w64, hb):
    return ((w64 * C2) & M64) >> (64 - hb)

def h3_of(w32):
    return ((w32 * C3) & 0xFFFFFFFF) >> 20

def u64le(b, o):
    return struct.unpack_from("<Q", b, o)[0]

def u32le(b, o):
    return struct.unpack_from("<I", b, o)[0]

# ---- filler: own xorshift64* ----
def xorshift64star(seed, n):
    x = seed & M64
    if x == 0: x = 0x9E3779B97F4A7C15
    out = bytearray()
    while len(out) < n:
        x ^= (x >> 12) & M64; x &= M64
        x ^= (x << 25) & M64; x &= M64
        x ^= (x >> 27) & M64; x &= M64
        y = (x * 0x2545F4914F6CDD1D) & M64
        out += struct.pack("<Q", y)
    return bytes(out[:n])

GUARD_A = bytes([0xC0 + (i * 7) & 0xFF for i in range(64)])
GUARD_B = bytes([0x30 + (i * 13) & 0xFF for i in range(64)])

def island_cell(n, P, K, d_near=None, d_far=None, gap=0, seed=0x12345678,
                qseed=0x55AA, period=None, uniquards=True):
    """Filler + island Q (K bytes) at P; copies at P-d_near (gap-adjusted) and P-d_far."""
    b = bytearray(xorshift64star(seed, n))
    Q = xorshift64star(qseed, K) if period is None else bytes(
        [(qseed + i) & 0xFF for i in range(period)] * ((K + period - 1) // period))[:K]
    spots = []
    if d_far is not None: spots.append(P - d_far)
    if d_near is not None: spots.append(P - d_near - gap)
    spots.append(P)
    for si, q in enumerate(spots):  # guards first
        assert q - 64 >= 0, (q, P)
        if uniquards:
            ga = xorshift64star(seed ^ (0x6A000 + si), 64)
            gb = xorshift64star(seed ^ (0x6B000 + si), 64)
        else:
            ga, gb = GUARD_A, GUARD_B
        b[q - 64:q] = ga
        if q + K + 64 <= n: b[q + K:q + K + 64] = gb
    for q in spots:  # Q copies far->near->P (P wins overlaps)
        b[q:q + K] = Q
    return bytes(b), bytes(Q)

def periodic_cell(n, period, seed=0x777, mutate_at=None, mutate_len=0):
    base = bytes([(seed + i) & 0xFF for i in range(period)])
    b = bytearray((base * ((n + period - 1) // period))[:n])
    if mutate_at is not None:
        m = xorshift64star(seed ^ 0xDEAD, mutate_len)
        b[mutate_at:mutate_at + mutate_len] = m
    return bytes(b)

# ---- table sim (single-head, last-wins) ----
class TableSim:
    def __init__(self, n, cap=18):
        self.hb = hash_bits(n, cap)
        self.main = {}
        self.short = {}
        self.n = n
    def insert(self, pos, b):
        if pos + 8 <= len(b):
            self.main[h1_of(u64le(b, pos), self.hb)] = pos
            self.main[h2_of(u64le(b, pos), self.hb)] = pos
        if pos + 4 <= len(b):
            self.short[h3_of(u32le(b, pos))] = pos
    def fill_to(self, b, upto):
        for p in range(0, upto):
            self.insert(p, b)
    def fill_strided(self, b, upto):
        """First-island skip model: no matches before P, pending_lits~=p,
        skip=1+(p>>8). Returns visited set."""
        visited = set()
        p = 1  # parse starts at 1 (first byte -> literals); lits=p-1 (lldb fit)
        while p < upto:
            if p + 8 <= len(b): visited.add(p)
            self.insert(p, b)
            p += 1 + ((p - 1) >> 8)
        return visited
    def heads(self, pos, b):
        out = {}
        if pos + 8 <= len(b):
            out["h1"] = (h1_of(u64le(b, pos), self.hb),
                          self.main.get(h1_of(u64le(b, pos), self.hb)))
            out["h2"] = (h2_of(u64le(b, pos), self.hb),
                          self.main.get(h2_of(u64le(b, pos), self.hb)))
        if pos + 4 <= len(b):
            out["h3"] = (h3_of(u32le(b, pos)),
                          self.short.get(h3_of(u32le(b, pos))))
        return out

def match_len_at(b, a, c, limit=600):
    L = 0
    while L < limit and a + L < len(b) and c + L < len(b) and b[a + L] == b[c + L]:
        L += 1
    return L

def predict_site1(b, P, cap=18, strided=True):
    """Pure-consts prediction at P. Returns dict with HIT/MISS + take_pred."""
    sim = TableSim(len(b), cap)
    vis = sim.fill_strided(b, P) if strided else sim.fill_to(b, P)
    heads = sim.heads(P, b)
    # prefix bytes matched per head
    info = {"hb": sim.hb, "heads": {}}
    best = 0; best_src = None
    for k, (idx, hp) in heads.items():
        ml = match_len_at(b, P, hp) if hp is not None and hp != P else 0
        info["heads"][k] = (idx, hp, ml)
        if ml > best: best, best_src = ml, (k, hp)
    info["best_len"] = best; info["best_src"] = best_src
    hit_long = best >= 7
    # ext viability from P+j (j=1..7): P+j must be in strided visit set
    # (lldb: phase exact pre-match), HIT, backward ext reaching P.
    ext_ok = False; ext_detail = None
    simV = TableSim(len(b), cap)
    visV = simV.fill_strided(b, P + 8) if strided else None
    for j in range(1, 8):
        if strided and (P + j) not in visV:
            continue
        sim2 = TableSim(len(b), cap)
        if strided:
            sim2.fill_strided(b, P + j)  # priors only (exclude query pos)
        else:
            sim2.fill_to(b, P + j)
        heads2 = sim2.heads(P + j, b)
        for k, (idx, hp) in heads2.items():
            if hp is None or hp == P + j: continue
            e = 0
            while e < 7 and P + j - 1 - e >= 0 and hp - 1 - e >= 0 and \
                    b[P + j - 1 - e] == b[hp - 1 - e]:
                e += 1
            ml = match_len_at(b, P + j, hp)
            if e >= j and ml >= 1:
                ext_ok = True; ext_detail = (j, k, hp, e, ml); break
        if ext_ok: break
    info["ext_ok"] = ext_ok; info["ext_detail"] = ext_detail
    take = bool(hit_long or (best >= 3 and ext_ok) or (best >= 3 and False))
    # rule: TAKE iff 7B+ head match, or 3B+ match with ext-viable P+2
    # (MISS+noext -> SKIP)
    if best >= 7:
        take = True
    elif best >= 3 and ext_ok:
        take = True
    elif best >= 3:
        # short match, no ext path: ambiguous -> predict SKIP (lazy usually rejects short w/ cost)
        take = False
    else:
        take = bool(ext_ok)
    if strided and P not in visV:
        # P never hashed: direct HIT impossible; ext path only
        if best >= 7:
            best = 0
            info["best_len"] = 0
        take = bool(ext_ok)
    info["take_pred"] = take
    info["visited"] = vis if strided else None
    return info

# ---- encoder runner ----
def run_enc(name, data, alg=0xE05):
    ip = os.path.join(HERE, "inputs", name + ".bin")
    op = os.path.join(HERE, "out", name + ".lz")
    with open(ip, "wb") as f: f.write(data)
    r = subprocess.run([QH5, "enc", ip, op, hex(alg)], capture_output=True, text=True)
    kv = {}
    for tok in r.stdout.strip().split():
        if "=" in tok:
            k, v = tok.split("=", 1); kv[k] = v
    with open(op, "rb") as f: enc = f.read()
    return kv, enc

# ---- S2 walk ----
def walk_blocks(enc):
    """Returns list of blocks; raises on invalid."""
    blocks = []; pos = 0; n = len(enc)
    while True:
        if pos >= n: raise ValueError("no END")
        tag = enc[pos]
        if tag == 0xFF:
            if pos != n - 1: raise ValueError("trailing")
            blocks.append({"tag": 0xFF, "off": pos, "len": 1})
            return blocks
        if tag == 0x00:
            if pos + 5 > n: raise ValueError("trunc raw hdr")
            sz = struct.unpack_from("<I", enc, pos + 1)[0]
            blocks.append({"tag": 0, "off": pos, "len": 5 + sz, "raw": sz})
            pos += 5 + sz
        elif tag == 0x01:
            if pos + 9 > n: raise ValueError("trunc comp hdr")
            ds = struct.unpack_from("<I", enc, pos + 1)[0]
            bo = struct.unpack_from("<H", enc, pos + 5)[0]
            fo = struct.unpack_from("<H", enc, pos + 7)[0]
            blocks.append({"tag": 1, "off": pos, "len": fo + 10, "raw": ds,
                           "bo": bo, "fo": fo})
            pos += fo + 10
        else:
            raise ValueError("badtag %02x" % tag)

def parse_footer(enc, blk):
    fo = blk["off"] + blk["fo"]
    flags, tc, lc, lic, dc = struct.unpack_from("<HHHHH", enc, fo)
    modes = [(flags >> (3 * i)) & 7 for i in range(4)]
    return {"flags": flags, "tc": tc, "lc": lc, "lic": lic, "dc": dc, "modes": modes}

# ---- lane reader (S3.3/S3.4/S3.5 functional bit-offset model) ----
class LaneReader:
    def __init__(self, region, payload_size, lane_start):
        self.region = region  # full stream buffer for slop
        self.r0 = 0           # region start index into region buf
        self.base = None
        self.pay = payload_size
        self.pos = [s * 8 for s in lane_start]  # bit offsets, absolute in region
    @classmethod
    def from_block(cls, enc, blk):
        off = blk["off"]; bo = blk["bo"]; fo = blk["fo"]
        rsize = fo - bo
        if rsize <= 0: return None
        last = enc[off + fo - 1]
        ib = last >> 3
        if not (1 <= ib <= 23): raise ValueError("index_bits %d" % ib)
        isz = max(4, (7 * ib + 12) // 8)
        if rsize <= isz: raise ValueError("region<=index")
        pay = rsize - isz
        lens = []
        for i in range(7):
            bit = i * ib
            w = struct.unpack_from("<I", enc, off + bo + pay + bit // 8)[0]
            lens.append((w >> (bit % 8)) & ((1 << ib) - 1))
        starts = [0]
        for L in lens: starts.append(starts[-1] + L)
        lane_start = starts[:8]
        for s in lane_start:
            if s > pay: raise ValueError("lane start past payload")
        lr = cls(enc, pay, lane_start)
        lr.r0 = off + bo
        lr.ib = ib; lr.isz = isz; lr.lens = lens + [pay - starts[7]]
        return lr
    def read(self, lane, n):
        """Read n bits LSB-first. Returns int; raises if past payload end."""
        if self.pos[lane] + n > self.pay * 8:
            raise ValueError("lane past end")
        v = 0
        for i in range(n):
            bp = self.pos[lane] + i
            byte = self.region[self.r0 + (bp // 8)]
            if (byte >> (bp % 8)) & 1: v |= (1 << i)
        self.pos[lane] += n
        return v

def read_suffixes(enc, blk, dist_syms):
    """Suffix pass: batches of 16, lane i%8 over suffix reads (sb>0 only)."""
    lr = LaneReader.from_block(enc, blk)
    if lr is None:
        if any((s >> 3) > 0 for s in dist_syms):
            raise ValueError("suffix needed, empty bitstream")
        return []
    out = []; i = 0
    for s in dist_syms:
        if i % 16 == 0:
            for L in range(8):
                if lr.pos[L] > lr.pay * 8: raise ValueError("refill bound")
        sb = s >> 3
        if sb == 0:
            out.append(0); i += 1; continue  # slot advances (byte-exact)
        out.append(lr.read(i % 8, sb)); i += 1
    return out

# ---- canonical Huffman (S3.7/S3.8) ----
def _revbits(c, L):
    r = 0
    for i in range(L):
        r = (r << 1) | ((c >> i) & 1)
    return r

def build_huff_table(lengths):
    """lengths[nsym]. Returns (table, max_len). Raises on Kraft violation."""
    nz = [(s, l) for s, l in enumerate(lengths) if l]
    if not nz: raise ValueError("empty huffman table")
    M = max(l for _, l in nz)
    if M > 10: raise ValueError("len>10")
    if sum(1 << (M - l) for _, l in nz) != (1 << M):
        raise ValueError("kraft fail M=%d" % M)
    cnt = [0] * (M + 1)
    for _, l in nz: cnt[l] += 1
    first = [0] * (M + 1)
    code = 0
    for ln in range(1, M + 1):
        code = (code + cnt[ln - 1]) << 1
        first[ln] = code
    nxt = first[:]
    table = [0] * (1 << M)
    for s in range(len(lengths)):
        L = lengths[s]
        if not L: continue
        idx = _revbits(nxt[L], L); nxt[L] += 1
        ent = (s << 8) | L
        st = 1 << L
        i = idx
        while i < (1 << M):
            table[i] = ent; i += st
    return table, M

def huff_decode_run(lr, table, M, count, batch=40):
    """Batched round-robin decode of count symbols. Returns list."""
    out = []
    mask = (1 << M) - 1
    for i in range(count):
        if i % batch == 0:
            for L in range(8):
                if lr.pos[L] > lr.pay * 8: raise ValueError("refill bound")
        lane = i % 8
        # peek M bits without consuming (model: direct bit addressing)
        v = 0
        for k in range(M):
            bp = lr.pos[lane] + k
            if bp >= lr.pay * 8: raise ValueError("table peek past end")
            byte = lr.region[lr.r0 + (bp // 8)]
            if (byte >> (bp % 8)) & 1: v |= (1 << k)
        ent = table[v & mask]
        L = ent & 0xFF
        if not L: raise ValueError("zero-len entry")
        lr.pos[lane] += L
        out.append(ent >> 8)
    return out

def huff_decode_substream(lr, count):
    """S3.8 header (lane 0) + symbol decode. Returns bytes."""
    if lr.pos[0] > lr.pay * 8: raise ValueError("hdr refill1")
    meta = [lr.read(0, 3) for _ in range(11)]
    if lr.pos[0] > lr.pay * 8: raise ValueError("hdr refill2")
    gbits = lr.read(0, 32)
    if gbits == 0: raise ValueError("group_bitmap zero")
    mtab, mm = build_huff_table(meta)
    used = 8 * bin(gbits).count("1")
    lens = huff_decode_run(lr, mtab, mm, used)
    lengths = [0] * 256
    it = iter(lens)
    for g in range(32):
        if (gbits >> g) & 1:
            for k in range(8):
                lengths[8 * g + k] = next(it)
    table, M = build_huff_table(lengths)
    return bytes(huff_decode_run(lr, table, M, count))

# ---- solver (RAW/REPEAT/HUFFMAN symbols; suffixes via lanes) ----
def solve_block(enc, blk, recent, gout):
    """Replay one compressed block. recent=list4 (mutated, stream state).
    gout=[global_out_len] for first-byte rule. Returns token list or {'huffman':True}."""
    f = parse_footer(enc, blk)
    if any(m > 2 for m in f["modes"]):
        raise ValueError("reserved mode")
    off = blk["off"]; bo = blk["bo"]
    cur = off + 9; end = off + bo
    counts = [f["lic"], f["tc"], f["lc"], f["dc"]]
    lr = None
    if any(m == 2 for m in f["modes"]):
        lr = LaneReader.from_block(enc, blk)
        if lr is None: raise ValueError("huffman, empty bitstream")
    subs = []
    for si in range(4):
        m = f["modes"][si]; c = counts[si]
        if m == 0:
            if cur + c > end: raise ValueError("byte cursor overrun")
            subs.append(bytes(enc[cur:cur + c])); cur += c
        elif m == 1:
            if c == 0: subs.append(b""); continue
            if cur + 1 > end: raise ValueError("repeat overrun")
            subs.append(bytes([enc[cur]]) * c); cur += 1
        else:
            subs.append(huff_decode_substream(lr, c))
    lits, toks, lens, dsyms = subs
    # suffix pass shares lane state: reuse lr when present
    if lr is not None:
        suffix = []
        i = 0
        for s in dsyms:
            if i % 16 == 0:
                for L in range(8):
                    if lr.pos[L] > lr.pay * 8: raise ValueError("suf refill")
            sb = s >> 3
            if sb == 0:
                suffix.append(0); i += 1; continue
            suffix.append(lr.read(i % 8, sb)); i += 1
    else:
        suffix = read_suffixes(enc, blk, list(dsyms))
    # replay
    li = 0; ci = 0; di = 0
    out0 = gout[0]
    if gout[0] == 0:
        if len(lits) == 0: raise ValueError("first-byte, no lits")
        li = 1; gout[0] = 1
    evts = []
    for t in toks:
        lit_short = t >> 6; new = (t >> 5) & 1
        if new: len_short = t & 0x1F; esc_len = 31; sel = 4
        else: rep = (t >> 3) & 3; len_short = t & 7; esc_len = 7; sel = rep
        # literal run
        if lit_short != 3: lrun = lit_short
        else:
            if ci >= len(lens): raise ValueError("len cursor")
            e = lens[ci]; ci += 1
            if e == 255:
                if ci + 4 > len(lens): raise ValueError("len u32")
                e = struct.unpack_from("<I", lens, ci)[0]; ci += 4
            lrun = 3 + e
        # match code
        if len_short != esc_len: mc = len_short
        else:
            if ci >= len(lens): raise ValueError("len cursor2")
            e = lens[ci]; ci += 1
            if e == 255:
                if ci + 4 > len(lens): raise ValueError("len u322")
                e = struct.unpack_from("<I", lens, ci)[0]; ci += 4
            mc = esc_len + e
        mlen = mc + 2
        if new:
            if di >= len(dsyms): raise ValueError("dist exhausted")
            s = dsyms[di]; suf = suffix[di]; di += 1
            sb = s >> 3; low3 = s & 7
            d = (8 << sb) + low3 + 8 * suf - 7
        else:
            d = recent[sel]
        # MTF
        if sel == 4:
            recent[3] = recent[2]; recent[2] = recent[1]; recent[1] = recent[0]; recent[0] = d
        else:
            dd = recent[sel]
            for j in range(min(sel, 3), 0, -1): recent[j] = recent[j - 1]
            recent[0] = dd
        li += lrun; gout[0] += lrun + mlen
        evts.append({"tok": t, "lrun": lrun, "new": new, "sel": sel, "d": d,
                     "mlen": mlen, "out": gout[0]})
    return {"footer": f, "events": evts, "li": li, "di": di, "ci": ci,
            "counts": counts, "block_out": gout[0] - out0,
            "subs": subs, "suffix": suffix}

def verify_stream(enc, expect):
    """Full byte-exact decode into one buffer. Returns (ok, info)."""
    blks = walk_blocks(enc)
    out = bytearray()
    recent = [1, 1, 1, 1]
    info = []
    for b in blks:
        if b["tag"] == 0xFF: break
        if b["tag"] == 0:
            out += enc[b["off"] + 5:b["off"] + 5 + b["raw"]]
            info.append("raw%d" % b["raw"]); continue
        gout = [len(out)]
        bstart = len(out)
        sol = solve_block(enc, b, recent, gout)
        lits = sol["subs"][0]; li = 0
        if len(out) == 0:
            out.append(lits[0]); li = 1
        for e in sol["events"]:
            out += lits[li:li + e["lrun"]]; li += e["lrun"]
            for _ in range(e["mlen"]):
                out.append(out[len(out) - e["d"]])
        del out[bstart + b["raw"]:]  # terminator clamp (C17)
        f = sol["footer"]
        c = "C17ok" if len(out) - bstart == b["raw"] else "C17FAIL"
        c += "/C18%s" % ("ok" if li == f["lic"] else "FAIL%d/%d" % (li, f["lic"]))
        c += "/C19%s" % ("ok" if sol["di"] == f["dc"] else "FAIL")
        c += "/C20%s" % ("ok" if sol["ci"] == f["lc"] else "FAIL%d/%d" % (sol["ci"], f["lc"]))
        info.append("c%d/%s/%s" % (b["raw"], sol["footer"]["modes"], c))
    ok = (bytes(out) == expect)
    return ok, info, len(out), len(expect)

def solve_stream(enc):
    blks = walk_blocks(enc)
    recent = [1, 1, 1, 1]; gout = [0]
    out = []
    for b in blks:
        if b["tag"] == 0xFF: break
        if b["tag"] == 0:
            gout[0] += b["raw"]; out.append({"raw": True, "blk": b}); continue
        out.append({"raw": False, "blk": b, "sol": solve_block(enc, b, recent, gout)})
    return out, recent, gout[0]
