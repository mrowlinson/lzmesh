#!/usr/bin/env python3
"""gap05stale probe: own dlopen harness + own block parser. No other inputs."""
import ctypes, os, sys, json, csv, random, hashlib, platform

OUT = os.path.dirname(os.path.abspath(__file__))
LOGD = os.path.join(OUT, "logs")
os.makedirs(LOGD, exist_ok=True)

LIBPATH = "/usr/lib/libcompression.dylib"
lib = ctypes.CDLL(LIBPATH)
lib.compression_encode_buffer.restype = ctypes.c_size_t
lib.compression_encode_buffer.argtypes = [ctypes.c_void_p, ctypes.c_size_t,
    ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]
lib.compression_decode_buffer.restype = ctypes.c_size_t
lib.compression_decode_buffer.argtypes = [ctypes.c_void_p, ctypes.c_size_t,
    ctypes.c_void_p, ctypes.c_size_t, ctypes.c_void_p, ctypes.c_int]

def enc_bytes(data: bytes, alg: int) -> bytes:
    n = len(data)
    dst_sz = max(1024, n * 2 + 1024)
    dst = ctypes.create_string_buffer(dst_sz)
    src = ctypes.create_string_buffer(data, n) if n else None
    src_p = ctypes.addressof(src) if n else 0
    # empty input: pass NULL src with size 0
    r = lib.compression_encode_buffer(ctypes.addressof(dst), dst_sz,
        src_p if n else None, n, None, alg)
    if r == 0 and n != 0:
        # encode returned 0: record empty (caller treats as failure)
        return b""
    return bytes(dst.raw[:r])

def dec_bytes(enc: bytes, cap: int, alg: int) -> tuple:
    dst = ctypes.create_string_buffer(max(1, cap))
    src = ctypes.create_string_buffer(bytes(enc), len(enc))
    r = lib.compression_decode_buffer(ctypes.addressof(dst), cap,
        ctypes.addressof(src), len(enc), None, alg)
    return (r, bytes(dst.raw[:r]) if r else b"")

# corpora: own synthetic only
def gen_text(n, seed):
    rng = random.Random(seed)
    alpha = list(b" etaoinshrdlcumwfgypbvkjxqz")
    w = [18,10,7,6,6,6,5,5,4,4,3,3,2,2,2,2,1,1,1,1,1,1,1,1,1,1,1]
    # pad weights to alpha len
    while len(w) < len(alpha):
        w.append(1)
    w = w[:len(alpha)]
    return bytes(rng.choices(alpha, weights=w, k=n))

def gen_rand8(n, seed):
    rng = random.Random(seed)
    return bytes(rng.choice(b"ABCDEFGH") for _ in range(n))

def gen_per8(n, seed):
    base = (b"ABCDEFGH" * ((n + 7) // 8))[:n]
    b = bytearray(base)
    rng = random.Random(seed * 7919 + 13)
    pos = (seed * 100) % 997
    while pos < n:
        b[pos] = (b[pos] + 1 + (seed % 7)) % 256
        if b[pos] == base[pos]:
            b[pos] = (b[pos] + 1) % 256
        pos += 997
    return bytes(b)

def gen_mix(n, seed):
    h = n // 2
    t = gen_text(h, seed)
    rng = random.Random(seed + 1000)
    r = bytes(rng.getrandbits(8) for _ in range(n - h))
    return t + r

def gen_bin(n, seed):
    rng = random.Random(seed)
    return bytes(rng.choices([0x00, 0xFF], weights=[70, 30], k=n))

def gen_run(n, seed):
    return b"A" * n

GENS = {"TEXT": gen_text, "R8": gen_rand8, "P8": gen_per8, "MIX": gen_mix,
        "BIN": gen_bin, "RUN": gen_run}

# block parser per S2/S3.3
def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def walk(enc):
    blocks = []
    pos = 0
    n = len(enc)
    while True:
        if pos >= n:
            return (blocks, False, "walk-oob")
        tag = enc[pos]
        if tag == 0xFF:
            ok = (pos == n - 1)
            return (blocks, ok, "" if ok else "trailing-bytes")
        elif tag == 0x00:
            if pos + 5 > n: return (blocks, False, "raw-trunc")
            ds = u32(enc, pos + 1)
            blocks.append({"tag": 0, "start": pos, "ds": ds, "end": pos + 5 + ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: return (blocks, False, "comp-trunc")
            ds = u32(enc, pos + 1); bso = u16(enc, pos + 5); fto = u16(enc, pos + 7)
            blocks.append({"tag": 1, "start": pos, "ds": ds, "bso": bso, "fto": fto,
                           "end": pos + fto + 10})
            pos += fto + 10
        else:
            return (blocks, False, f"badtag-{tag:02x}")

def parse_comp(enc, blk):
    s = blk["start"]; ds = blk["ds"]; bso = blk["bso"]; fto = blk["fto"]
    f = s + fto
    flags = u16(enc, f); tok = u16(enc, f+2); lenc = u16(enc, f+4)
    litc = u16(enc, f+6); distc = u16(enc, f+8)
    modes = [(flags >> 0) & 7, (flags >> 3) & 7, (flags >> 6) & 7, (flags >> 9) & 7]
    res = u16(enc, f) >> 12
    region = bytes(enc[s+bso:s+fto])
    R = len(region)
    out = dict(blk); out.update({"flags": flags, "tok": tok, "lenc": lenc,
        "litc": litc, "distc": distc, "modes": modes, "resbits": res,
        "region_size": R})
    if R == 0:
        out.update({"ib": None, "index_size": 0, "payload_size": 0, "lanes": []})
        return out
    ib = region[-1] >> 3
    out["ib"] = ib
    if not (1 <= ib <= 23):
        out["lane_err"] = f"ib-{ib}-oob"
        return out
    idx_sz = max(4, (7 * ib + 12) // 8)
    pay = R - idx_sz
    out.update({"index_size": idx_sz, "payload_size": pay})
    if R <= idx_sz or pay < 0:
        out["lane_err"] = "region-le-index"
        return out
    # S3.3.f: u32 load at payload_size+(i*ib)/8, 4 bytes available in SOURCE
    # buffer (load over-reads into footer; mask discards footer bits). Read from enc.
    lanes = []
    rstart = s + bso
    for i in range(7):
        bit = i * ib; byte = rstart + pay + bit // 8; sh = bit % 8
        if byte + 4 > len(enc):
            out["lane_err"] = f"index-oob-{i}"
            return out
        v = u32(enc, byte) >> sh
        v &= (1 << ib) - 1 if ib < 32 else 0xFFFFFFFF
        lanes.append(v)
    s7 = pay - sum(lanes)
    lanes.append(s7)
    out["lanes"] = lanes
    # validity: starts <= pay, lane7 >= 0
    acc = 0
    for i, L in enumerate(lanes):
        if L < 0:
            out["lane_err"] = f"lane-{i}-neg"
            return out
        if acc > pay:
            out["lane_err"] = f"lane-{i}-start-oob"
            return out
        acc += L
    if acc != pay:
        out["lane_err"] = f"lane-sum-{acc}-vs-pay-{pay}"
        return out
    out["payload"] = region[:pay]
    out["index_bytes"] = region[pay:]
    return out

# Huffman replay for consumed-bits
def revbits(c, L):
    r = 0
    for _ in range(L):
        r = (r << 1) | (c & 1); c >>= 1
    return r

def build_table(lengths):
    n = len(lengths)
    nz = [(s, L) for s, L in enumerate(lengths) if L]
    if not nz: return (None, "empty-table")
    mx = max(L for _, L in nz)
    if mx > 10: return (None, f"maxlen-{mx}")
    # Kraft to 10
    if sum(1 << (10 - L) for _, L in nz) != 1024:
        return (None, "kraft-fail")
    cnt = [0] * (mx + 1)
    for _, L in nz: cnt[L] += 1
    first = [0] * (mx + 1)
    code = 0
    for ln in range(1, mx + 1):
        code = (code + (cnt[ln-1] if ln-1 < len(cnt) else 0)) << 1
        first[ln] = code
    nxt = first[:]
    table = [None] * (1 << mx)
    for s in range(n):
        L = lengths[s]
        if not L: continue
        C = nxt[L]; nxt[L] += 1
        idx = revbits(C, L)
        st = 1 << L
        while idx < (1 << mx):
            table[idx] = (s, L)
            idx += st
    return ((table, mx), "")

class Lanes:
    def __init__(self, payload, lanes):
        self.p = payload; self.lanes = lanes
        self.starts = []
        a = 0
        for L in lanes:
            self.starts.append(a); a += L
        self.pos = [0] * 8  # bits consumed per lane
        self.lastL = [None] * 8; self.lastS = [None] * 8
    def avail(self, i):
        return self.lanes[i] * 8 - self.pos[i]
    def read(self, i, n):
        # returns int LSB-first; advances; raises on overrun
        if n == 0: return 0
        if self.pos[i] + n > self.lanes[i] * 8:
            raise IndexError(f"lane{i}-overrun-need{n}-have{self.avail(i)}")
        val = 0
        for b in range(n):
            abit = self.pos[i] + b
            byte = self.starts[i] + abit // 8
            bit = abit % 8
            if (self.p[byte] >> bit) & 1:
                val |= (1 << b)
        self.pos[i] += n
        return val
    def peek(self, i, n):
        # Real decoder window always has max_len bits (8B look-ahead S3.4.a);
        # table replication makes lookup invariant to bits beyond code length.
        # Zero-fill past lane end; caller checks consumed L <= available.
        if n == 0: return 0
        cap = self.lanes[i] * 8
        val = 0
        for b in range(n):
            abit = self.pos[i] + b
            if abit >= cap:
                break
            byte = self.starts[i] + abit // 8
            bit = abit % 8
            if (self.p[byte] >> bit) & 1:
                val |= (1 << b)
        return val

def decode_huff_stream(LR, count, snap=None):
    # header from lane0, then count symbols round-robin. returns symbols or raises
    meta = [LR.read(0, 3) for _ in range(11)]
    gb = LR.read(0, 32)
    if snap is not None: snap.append(("header", list(LR.pos)))
    if gb == 0: raise ValueError("group-bitmap-zero")
    mt, e = build_table(meta)
    if mt is None: raise ValueError(f"meta-{e}")
    mtab, mmax = mt
    used = 8 * bin(gb).count("1")
    lens_vals = []
    for i in range(used):
        lane = i % 8
        v = LR.peek(lane, mmax)
        ent = mtab[v]
        if ent is None: raise ValueError("meta-miss")
        s, L = ent
        if L > LR.avail(lane): raise IndexError(f"lane{lane}-true-overrun-meta")
        LR.read(lane, L)
        LR.lastL[lane] = L; LR.lastS[lane] = s
        lens_vals.append(s)
    lengths = [0] * 256
    p = 0
    for g in range(32):
        if (gb >> g) & 1:
            for k in range(8):
                lengths[g*8+k] = lens_vals[p]; p += 1
    if snap is not None: snap.append(("packed", list(LR.pos)))
    t, e2 = build_table(lengths)
    if t is None: raise ValueError(f"main-{e2}")
    tab, mx = t
    syms = []
    for i in range(count):
        lane = i % 8
        v = LR.peek(lane, mx)
        ent = tab[v]
        if ent is None: raise ValueError("main-miss")
        s, L = ent
        if L > LR.avail(lane): raise IndexError(f"lane{lane}-true-overrun-main")
        LR.read(lane, L)
        LR.lastL[lane] = L; LR.lastS[lane] = s
        syms.append(s)
    if snap is not None: snap.append(("symbols", list(LR.pos)))
    return syms

def analyze_block(enc, blk):
    """returns dict with pad census + footprint + decode status."""
    res = {"decode": "na", "events": [], "lanes_detail": [], "footprint": []}
    if blk.get("lane_err"):
        res["decode"] = "lane-err:" + blk["lane_err"]
        return res
    R = blk["region_size"]
    modes = blk["modes"]; tok, lenc, litc, distc = blk["tok"], blk["lenc"], blk["litc"], blk["distc"]
    counts = [litc, tok, lenc, distc]
    # byte-region cursor for RAW/REPEAT payloads + footprint distinct
    s = blk["start"]; bso = blk["bso"]
    bytereg = bytes(enc[s+9:s+bso])
    cur = 0
    payloads = [None]*4
    for si in range(4):
        m = modes[si]; c = counts[si]
        if m == 0:  # RAW
            if cur + c > len(bytereg):
                res["decode"] = f"bytereg-oob-si{si}"
                return res
            payloads[si] = bytereg[cur:cur+c]; cur += c
        elif m == 1:  # REPEAT
            if c == 0:
                payloads[si] = b""
            else:
                if cur + 1 > len(bytereg):
                    res["decode"] = f"bytereg-oob-rep{si}"
                    return res
                payloads[si] = bytes([bytereg[cur]]) * c; cur += 1
        else:
            payloads[si] = None
    # footprint flags per substream
    for si in range(4):
        m = modes[si]; c = counts[si]
        fp = False
        if m == 0 and c > 10 and payloads[si] is not None:
            if len(set(payloads[si])) > 1:
                fp = True
        res["footprint"].append(fp)
    res["bytereg_used"] = cur; res["bytereg_size"] = len(bytereg)
    if R == 0:
        # no lanes; check no HUFFMAN
        if any(m == 2 for m in modes):
            res["decode"] = "huffman-but-empty-bs"
            return res
        res["decode"] = "ok-empty"
        return res
    lanes = blk["lanes"]; payload = blk["payload"]
    # quick lane sanity
    if any(L < 0 for L in lanes):
        res["decode"] = "lane-neg"
        return res
    LR = Lanes(payload, lanes)
    syms = [None]*4
    snaps = {}
    try:
        # order lit(0), tok(1), len(2), dist(3)
        for si in [0, 1, 2, 3]:
            m = modes[si]; c = counts[si]
            if m == 2:
                sn = []
                syms[si] = decode_huff_stream(LR, c, sn)
                snaps[si] = sn
            else:
                syms[si] = list(payloads[si]) if payloads[si] is not None else []
        # suffix pass
        dist_syms = syms[3]
        sufvals = []
        for i, dsym in enumerate(dist_syms):
            sb = (dsym >> 3) & 31
            sufvals.append(LR.read(i % 8, sb) if sb else 0)
        snaps["suf"] = list(LR.pos)
        snaps["lastL"] = list(LR.lastL)
        snaps["lastS"] = list(LR.lastS)
        res["decode"] = "ok"
        res["syms"] = syms
        res["sufvals"] = sufvals
        res["snaps"] = snaps
    except (IndexError, ValueError) as e:
        res["decode"] = f"fail:{e}"
        # still record partial consumed for forensics
        res["partial_pos"] = list(LR.pos)
        return res
    # pad census
    starts = LR.starts
    for i in range(8):
        L = lanes[i]; C = LR.pos[i]
        k = L*8 - C
        if L == 0:
            res["lanes_detail"].append({"lane": i, "L": 0, "C": C, "k": 0,
                "final": None, "pad": 0, "event": False})
            continue
        findex = starts[i] + L - 1
        fbyte = payload[findex]
        blkoff = s + bso + starts[i] + L - 1
        if k < 0 or k >= 8:
            ev = True; padv = None
        elif k == 0:
            ev = False; padv = 0
        else:
            consumed_in_final = 8 - k
            padv = fbyte >> consumed_in_final
            ev = (padv != 0)
        d = {"lane": i, "L": L, "C": C, "k": k, "final": fbyte,
             "pad": padv, "blkoff": blkoff, "event": ev}
        res["lanes_detail"].append(d)
        if ev:
            res["events"].append(d)
    return res

def replay_stream(blocks_data):
    """blocks_data: list of ('raw', bytes) or ('comp', lit, tok, lenb, dsyms, suf, ds).
    Returns (output bytes, perblock emits). Raises on structural error.
    Clamps block output at ds (C17); overshoot recorded, not written."""
    recent = [1, 1, 1, 1]
    out = bytearray()
    perblock = []
    for b in blocks_data:
        if b[0] == 'raw':
            out += b[1]
            perblock.append((len(b[1]), len(b[1]), 0))
            continue
        _, lit, tok, lenb, dsyms, suf, ds = b
        bstart = len(out)
        due = 0
        dists = [((8 << ((s >> 3) & 31)) + (s & 7) + 8 * v - 7)
                 for s, v in zip(dsyms, suf)]
        li = ti = lei = di = 0
        if len(out) == 0:
            if not lit: raise ValueError("replay-firstbyte-nolit")
            out.append(lit[0]); li = 1; due += 1
        for t in tok:
            ls = t >> 6; nd = (t >> 5) & 1
            if nd: rep = None; lsh = t & 31; lim = 31
            else: rep = (t >> 3) & 3; lsh = t & 7; lim = 7
            # decode_len lit
            if ls != 3: lrun = ls
            else:
                e = lenb[lei]; lei += 1
                if e == 255:
                    e = lenb[lei] | (lenb[lei+1] << 8) | (lenb[lei+2] << 16) | (lenb[lei+3] << 24)
                    lei += 4
                lrun = 3 + e
            if lsh != lim: mcode = lsh
            else:
                e = lenb[lei]; lei += 1
                if e == 255:
                    e = lenb[lei] | (lenb[lei+1] << 8) | (lenb[lei+2] << 16) | (lenb[lei+3] << 24)
                    lei += 4
                mcode = lim + e
            mlen = mcode + 2
            if nd: d = dists[di]; di += 1; sel = 4
            else: d = recent[rep]; sel = rep
            for j in range(min(sel, 3), 0, -1): recent[j] = recent[j-1]
            recent[0] = d
            due += lrun + mlen
            for _ in range(lrun):
                if len(out) - bstart < ds:
                    out.append(lit[li])
                li += 1
            base = len(out) - d
            if base < 0: raise ValueError("replay-c13")
            for k in range(mlen):
                if len(out) - bstart < ds:
                    out.append(out[base + k])
        # C18-C20 exhaustion (cursors always fully advanced)
        if li != len(lit) or di != len(dists) or lei != len(lenb):
            raise ValueError(f"replay-leftover-li{li}/{len(lit)}-di{di}/{len(dists)}-lei{lei}/{len(lenb)}")
        emits = len(out) - bstart
        perblock.append((emits, ds, due - ds))
    return bytes(out), perblock

CELLS = []
for corp in ["TEXT", "R8", "P8", "MIX", "BIN"]:
    for seed in [1, 2, 3]:
        for lv, tag in [(0xE00, "L00"), (0xE01, "L01"), (0xE05, "L05"), (0xE09, "L09")]:
            CELLS.append((corp, seed, lv, tag))
for lv, tag in [(0xE00, "L00"), (0xE01, "L01"), (0xE05, "L05"), (0xE09, "L09")]:
    CELLS.append(("RUN", 0, lv, tag))

def run_cell(cid, corp, seed, alg, ltag, N=60000):
    data = GENS[corp](N, seed)
    e1 = enc_bytes(data, alg)
    log = {"cell": cid, "corp": corp, "seed": seed, "level": ltag, "alg": hex(alg),
           "n": N, "enc_len": len(e1)}
    if not e1:
        log["mok"] = False; log["mok_why"] = "encode-zero"
        return log
    # decode
    r, d = dec_bytes(e1, N, alg)
    log["dec_ret"] = r
    mok = (r == N and d == data)
    if not mok:
        log["mok"] = False; log["mok_why"] = f"decode-r{r}-match{d==data}"
        return log
    # re-encode determinism
    e2 = enc_bytes(data, alg)
    log["reenc_ident"] = (e1 == e2)
    if e1 != e2:
        log["mok"] = False; log["mok_why"] = "reenc-diverge"
        log["e1sha"] = hashlib.sha256(e1).hexdigest()
        log["e2sha"] = hashlib.sha256(e2).hexdigest()
        return log
    # walk
    blocks, ok, why = walk(e1)
    log["walk_ok"] = ok; log["walk_why"] = why; log["nblocks"] = len(blocks)
    sds = sum(b["ds"] for b in blocks)
    log["sum_ds"] = sds
    if not ok or sds != N:
        log["mok"] = False; log["mok_why"] = f"walk-{why}-sum{sds}"
        return log
    # parse + analyze each compressed block
    log["blocks"] = []
    log["events"] = []
    log["lanes_total"] = 0; log["lanes_nonempty"] = 0
    log["comp_nonempty_bs"] = 0
    rdata = []
    for bi, b in enumerate(blocks):
        if b["tag"] == 0:
            log["blocks"].append({"bi": bi, "tag": 0, "ds": b["ds"]})
            rdata.append(('raw', bytes(e1[b["start"]+5:b["start"]+5+b["ds"]])))
            continue
        pb = parse_comp(e1, b)
        ab = analyze_block(e1, pb)
        rec = {"bi": bi, "tag": 1, "ds": pb["ds"], "bso": pb["bso"], "fto": pb["fto"],
               "flags": pb.get("flags"), "modes": pb.get("modes"),
               "tok": pb.get("tok"), "lenc": pb.get("lenc"),
               "litc": pb.get("litc"), "distc": pb.get("distc"),
               "ib": pb.get("ib"), "region": pb.get("region_size"),
               "lanes": pb.get("lanes"), "decode": ab["decode"],
               "footprint": ab.get("footprint"),
               "lanes_detail": ab.get("lanes_detail"),
               "snaps": ab.get("snaps")}
        log["blocks"].append(rec)
        if pb.get("region_size", 0) > 0:
            log["comp_nonempty_bs"] += 1
        if ab["decode"] == "ok":
            sy = ab["syms"]
            rdata.append(('comp', sy[0], sy[1], sy[2], sy[3], ab["sufvals"], pb["ds"]))
        elif ab["decode"] == "ok-empty":
            # RAW/REPEAT-only block: symbols live in byte region; re-derive
            s0 = b["start"]; bso0 = pb["bso"]
            Breg = bytes(e1[s0+9:s0+bso0])
            cur0 = 0; pl = []
            for si in range(4):
                m0 = pb["modes"][si]
                c0 = [pb["litc"], pb["tok"], pb["lenc"], pb["distc"]][si]
                if m0 == 0: pl.append(list(Breg[cur0:cur0+c0])); cur0 += c0
                elif m0 == 1 and c0: pl.append([Breg[cur0]] * c0); cur0 += 1
                else: pl.append([])
            rdata.append(('comp', pl[0], pl[1], pl[2], pl[3], [0]*len(pl[3]), pb["ds"]))
        for ld in ab.get("lanes_detail", []):
            log["lanes_total"] += 1
            if ld["L"] > 0: log["lanes_nonempty"] += 1
        for ev in ab.get("events", []):
            er = {"bi": bi, "ds": pb["ds"], "level": ltag, "corp": corp, "seed": seed,
                  "lane": ev["lane"], "L": ev["L"], "C": ev["C"], "k": ev["k"],
                  "final": ev["final"], "pad": ev["pad"], "blkoff": ev.get("blkoff"),
                  "modes": pb.get("modes"), "tok": pb.get("tok"),
                  "lenc": pb.get("lenc"), "litc": pb.get("litc"),
                  "distc": pb.get("distc"), "footprint": ab.get("footprint"),
                  "decode": ab["decode"]}
            log["events"].append(er)
    # independent replay validation (own Huffman decode -> LZ77 -> input?)
    allok = all(str(x.get("decode","")).startswith("ok") for x in log["blocks"] if x.get("tag")==1)
    if allok:
        try:
            rout, pbk = replay_stream(rdata)
            log["replay"] = "match" if rout == data else f"MISMATCH-out{len(rout)}"
            log["overshoot"] = [x[2] for x in pbk]
        except Exception as e:
            log["replay"] = f"fail:{e}"
    else:
        log["replay"] = "skipped-decode-fail"
    log["mok"] = True
    log["eshat"] = hashlib.sha256(e1).hexdigest()[:16]
    return log

def main():
    only = sys.argv[1:]  # optional cell id filter
    rows = []
    allevents = []
    nblocks_comp = 0; nlanes = 0
    for idx, (corp, seed, alg, ltag) in enumerate(CELLS, start=1):
        cid = f"{idx:03d}-{corp}-S{seed}-{ltag}"
        if only and not any(o in cid for o in only):
            continue
        try:
            log = run_cell(idx, corp, seed, alg, ltag)
        except Exception as e:
            import traceback
            log = {"cell": idx, "corp": corp, "seed": seed, "level": ltag,
                   "mok": False, "mok_why": f"exc:{e}",
                   "trace": traceback.format_exc()}
        with open(os.path.join(LOGD, f"cell-{idx:03d}.json"), "w") as f:
            json.dump(log, f, indent=1)
        rows.append(log)
        allevents.extend(log.get("events", []))
        print(f"{cid} mok={log.get('mok')} enc={log.get('enc_len')} "
              f"blocks={log.get('nblocks')} events={len(log.get('events', []))} "
              f"replay={log.get('replay')} "
              f"decode={[b.get('decode') for b in log.get('blocks', []) if b.get('tag')==1]}",
              flush=True)
    # summary csv
    with open(os.path.join(OUT, "SUMMARY.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cell", "corp", "seed", "level", "enc_len", "nblocks",
                    "comp_nonempty", "lanes_nonempty", "events", "mok", "why"])
        for l in rows:
            w.writerow([l.get("cell"), l.get("corp"), l.get("seed"), l.get("level"),
                        l.get("enc_len"), l.get("nblocks"),
                        l.get("comp_nonempty_bs"), l.get("lanes_nonempty"),
                        len(l.get("events", [])), l.get("mok"),
                        l.get("mok_why", "")])
    with open(os.path.join(OUT, "EVENTS.json"), "w") as f:
        json.dump(allevents, f, indent=1)
    # totals
    tot_lanes = sum(l.get("lanes_nonempty", 0) for l in rows if l.get("mok"))
    tot_comp = sum(l.get("comp_nonempty_bs", 0) for l in rows if l.get("mok"))
    mokn = sum(1 for l in rows if l.get("mok"))
    print(f"TOTAL mok={mokn}/{len(rows)} comp_nonempty_blocks={tot_comp} "
          f"nonempty_lanes={tot_lanes} events={len(allevents)}")

if __name__ == "__main__":
    main()
