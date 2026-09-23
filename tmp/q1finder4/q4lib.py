"""q4lib.py — own builders + minimal S2/S3 parser. No copy. From Part A only."""
import struct, subprocess, os

Q4 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder4"
QH4 = Q4 + "/qh4"

def xorshift64(state):
    while True:
        state ^= (state << 13) & 0xFFFFFFFFFFFFFFFF
        state ^= state >> 7
        state ^= (state << 17) & 0xFFFFFFFFFFFFFFFF
        yield state & 0xFFFFFFFFFFFFFFFF

def filler(n, seed):
    g = xorshift64(seed or 0x123456789ABCDEF)
    b = bytearray()
    while len(b) < n:
        v = next(g)
        b += struct.pack("<Q", v)
    return bytes(b[:n])

def plant(buf, off, data):
    buf[off:off+len(data)] = data

def build_single(N=8000, P=1000, d=12, K=12, seed=1):
    """seeded filler + island Q=[P-d,P-d+K) == P=[P,P+K), guards, helpers."""
    f = bytearray(filler(N, seed))
    isl = bytes(filler(K, seed * 2 + 7)) if K else b""
    # ensure island differs from filler at Q and P (avoid accidental longer)
    Q = P - d
    plant(f, Q, isl); plant(f, P, isl)
    # guards: Q-1 != P-1, Q+K != P+K
    if Q - 1 >= 0 and P - 1 >= 0:
        if f[Q-1] == f[P-1]:
            f[P-1] ^= 0xFF
            if f[P-1] == f[Q-1]: f[P-1] ^= 0x01
    if Q + K < N and P + K < N:
        if f[Q+K] == f[P+K]:
            if Q + K == P:
                f[P+K] ^= 0xFF
            else:
                f[Q+K] ^= 0xFF
    # helpers: post d8L16 at P+64/128 + big d8L64 at 7000/7200
    for H in (P + 64, P + 128):
        if 0 <= H - 8 and H + 16 <= N:
            seg = bytes(f[H-8:H+16])
            # make periodic helper: copy [H-8,H) to [H,H+16)? simple: repeat 8B
            pat = bytes(f[H-8:H])
            for i in range(16):
                f[H+i] = pat[i % 8]
    for H in (7000, 7200):
        if 0 <= H - 8 and H + 64 <= N:
            pat = bytes(f[H-8:H])
            for i in range(64):
                f[H+i] = pat[i % 8]
    return bytes(f)

def build_ncollide(N=8000, P=1000, ds=(12, 28, 40, 52), L=12, seed=1):
    f = bytearray(filler(N, seed))
    isl = bytes(filler(L, seed * 2 + 7)) if L else b""
    Qs = [P - d for d in ds]
    for Q in Qs:
        plant(f, Q, isl)
    plant(f, P, isl)
    for Q in Qs:
        if Q - 1 >= 0 and f[Q-1] == f[P-1]:
            f[Q-1] ^= 0xFF
        if Q + L < N and P + L < N and f[Q+L] == f[P+L]:
            if Q + L == P:
                f[P+L] ^= 0xFF
            else:
                f[Q+L] ^= 0xFF
    for H in (P + 64, P + 128):
        if 0 <= H - 8 and H + 16 <= N:
            pat = bytes(f[H-8:H])
            for i in range(16):
                f[H+i] = pat[i % 8]
    for H in (7000, 7200):
        if 0 <= H - 8 and H + 64 <= N:
            pat = bytes(f[H-8:H])
            for i in range(64):
                f[H+i] = pat[i % 8]
    return bytes(f)

def run_cell(name, data, lvl=0xE05, trials=7, dump_scratch=False):
    pin = f"{Q4}/inputs/{name}.bin"
    pout = f"{Q4}/out/{name}.lz"
    pdec = f"{Q4}/out/{name}.dec"
    open(pin, "wb").write(data)
    cmd = [QH4, "enc", pin, pout, pdec, hex(lvl), str(trials)]
    if dump_scratch:
        cmd += [f"{Q4}/logs/scratch/{name}.escr", f"{Q4}/logs/scratch/{name}.dscr"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    out = (r.stdout or "") + (r.stderr or "")
    # parse lvl line
    info = {}
    for tok in out.split():
        if "=" in tok:
            k, v = tok.split("=", 1)
            info[k] = v
    info["_raw"] = out.strip()
    info["_rc"] = r.returncode
    lz = open(pout, "rb").read() if os.path.exists(pout) else b""
    info["lzlen"] = len(lz)
    return info, lz

def walk_blocks(lz):
    """S2.8 walk. Returns list of (tag,off,len,raw_size) + endpos."""
    pos = 0; blocks = []
    n = len(lz)
    while True:
        if pos >= n: return blocks, -1  # truncated
        tag = lz[pos]
        if tag == 0xFF:
            return blocks, pos
        elif tag == 0x00:
            if pos + 5 > n: return blocks, -2
            rs = struct.unpack_from("<I", lz, pos + 1)[0]
            blocks.append(("raw", pos, 5 + rs, rs))
            pos += 5 + rs
        elif tag == 0x01:
            if pos + 9 > n: return blocks, -2
            rs = struct.unpack_from("<I", lz, pos + 1)[0]
            foff = struct.unpack_from("<H", lz, pos + 7)[0]
            blocks.append(("comp", pos, foff + 10, rs))
            pos += foff + 10
        else:
            return blocks, -3

def parse_comp_block(lz, boff):
    """Parse footer/modes/counts. Returns dict or None."""
    rs = struct.unpack_from("<I", lz, boff + 1)[0]
    bitoff = struct.unpack_from("<H", lz, boff + 5)[0]
    foff = struct.unpack_from("<H", lz, boff + 7)[0]
    fbase = boff + foff
    flags, tc, lc, lic, dc = struct.unpack_from("<HHHHH", lz, fbase)
    modes = [(flags >> (3 * i)) & 7 for i in range(4)]
    return {"raw_size": rs, "bitoff": bitoff, "foff": foff, "flags": flags,
            "tc": tc, "lc": lc, "lic": lic, "dc": dc, "modes": modes,
            "byte_region": bytes(lz[boff+9:boff+bitoff])}

def solve_raw_repeat(lz, boff, cap=12):
    """Solve single comp block RAW/REPEAT only. Returns tokens list + dists or None/HUFFMAN."""
    p = parse_comp_block(lz, boff)
    if any(m == 2 for m in p["modes"]):
        return {"huffman": True, "footer": p}
    if any(m > 2 for m in p["modes"]):
        return None
    br = p["byte_region"]; cur = 0
    subs = []
    for si in range(4):
        cnt = [p["lic"], p["tc"], p["lc"], p["dc"]][si]
        m = p["modes"][si]
        if si == 3:
            # distances: symbol bytes only here (suffix brute-forced later)
            if m == 0:
                syms = br[cur:cur+cnt]; cur += cnt
            elif m == 1:
                syms = bytes([br[cur]]) * cnt if cnt else b""; cur += 1 if cnt else 0
            else: return None
            subs.append(syms)
            continue
        if m == 0:
            subs.append(br[cur:cur+cnt]); cur += cnt
        elif m == 1:
            subs.append(bytes([br[cur]]) * cnt if cnt else b""); cur += 1 if cnt else 0
        else: return None
    lits, toks, lens, dsyms = subs
    # token precompute + replay with brute-force distance suffix (tot<=cap)
    # returns first byte-exact solution
    import itertools
    # length cursor shared
    def decode_len_seq(toklist):
        lcur = 0; out = []
        for tb in toklist:
            lit_s = (tb >> 6) & 3; nd = (tb >> 5) & 1
            lim = 31 if nd else 7
            len_s = tb & 0x1F if nd else tb & 7
            lr = lit_s; mc = len_s
            if lit_s == 3:
                if lcur >= len(lens): return None
                e = lens[lcur]; lcur += 1
                if e == 255:
                    if lcur + 4 > len(lens): return None
                    e = struct.unpack_from("<I", lens, lcur)[0]; lcur += 4
                lr = 3 + e
            if len_s == lim:
                if lcur >= len(lens): return None
                e = lens[lcur]; lcur += 1
                if e == 255:
                    if lcur + 4 > len(lens): return None
                    e = struct.unpack_from("<I", lens, lcur)[0]; lcur += 4
                mc = lim + e
            out.append((lr, mc + 2, nd))
        if lcur != len(lens): return None
        return out
    seq = decode_len_seq(toks)
    if seq is None: return None
    # distance symbols -> (sb, low3)
    dinfos = [((b >> 3) & 31, b & 7) for b in dsyms]
    tot = sum(sb for sb, _ in dinfos)
    if tot > cap: return {"needcap": True, "tot": tot, "footer": p}
    # brute force suffix combos (2^tot)
    ndsyms = len(dinfos)
    # suffix bit order: lane i mod 8 — but values unknown without lane parse.
    # For RAW/REPEAT blocks with small tot, suffix bits are in bitstream region;
    # without lane model we brute-force all 2^tot assignments (like Q1FINDER3).
    # Reconstruct dist = (8<<sb)+low3+8*suf-7
    outlen = p["raw_size"]
    for mask in range(1 << tot):
        dists = []
        bit = 0
        for sb, low3 in dinfos:
            suf = 0
            for k in range(sb):
                if (mask >> bit) & 1: suf |= (1 << k)
                bit += 1
            dists.append((8 << sb) + low3 + 8 * suf - 7)
        # replay
        out = bytearray(); lit_cur = 0; d_cur = 0; recent = [1, 1, 1, 1]
        # S4.1 first-byte
        if len(lits) == 0: break
        out.append(lits[0]); lit_cur = 1
        ok = True; evts = []
        for ti, tb in enumerate(toks):
            lr, ml, nd = seq[ti]
            if lit_cur + lr > len(lits): ok = False; break
            start = len(out)
            # S4.4.b clamp to block raw_size (terminator eff0)
            lr_out = min(lr, outlen - len(out))
            out += lits[lit_cur:lit_cur+lr_out]; lit_cur += lr
            if lr_out < lr:
                # literals truncated by block end: only legal if output filled
                if len(out) != outlen: ok = False; break
            if nd:
                if d_cur >= len(dists): ok = False; break
                d = dists[d_cur]; d_cur += 1; sel = 4
            else:
                sel = (tb >> 3) & 3; d = recent[sel]
            # move-to-front
            for j in range(min(sel, 3), 0, -1): recent[j] = recent[j-1]
            recent[0] = d
            if d == 0 or d > len(out): ok = False; break
            ml_out = min(ml, outlen - len(out))
            for k in range(ml_out):
                out.append(out[len(out)-d])
            evts.append((start, lr, ml, d, sel, nd))
        if not ok: continue
        if len(out) != outlen: continue
        if lit_cur != len(lits): continue
        if d_cur != len(dists): continue
        return {"footer": p, "seq": seq, "dists": dists, "evts": evts,
                "toks": toks, "tot": tot, "mask": mask}
    return None

def classify_P(sol, P):
    """Classify pos P: S(d)/LIT/COVER/TERM. Single-block, out offset == input offset."""
    if sol is None: return "FAIL"
    if sol.get("huffman"): return "HUFFMAN"
    if sol.get("needcap"): return "NEED-CAP"
    for ti, (start, lr, ml, d, sel, nd) in enumerate(sol["evts"]):
        lit_end = start + lr
        m_start = lit_end; m_end = m_start + ml
        if start <= P < lit_end: return f"LIT(ti{ti})"
        if m_start <= P < m_end:
            if ml == 2 and sel == 0 and ti == len(sol["evts"]) - 1:
                return f"TERM(ti{ti},d{d})"
            return f"S(ti{ti},d{d},L{ml},sel{sel})"
    # P in first-byte?
    if P == 0: return "FIRST"
    return "COVER?"
