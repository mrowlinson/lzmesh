# replay — full token replay from own H-dump + byte-region (S3.9-S3.12, S4.1). Oracle: input bytes.
import sys, struct
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/gap07b8")
import harness as H

def dist_recon(sym, suffix):
    sb = (sym >> 3) & 31; low3 = sym & 7
    return (8 << sb) + low3 + 8 * suffix - 7

def full_decode(encb, b, f):
    # returns dict streams: lit(list), tok, lenb, dsym, suf + lane-used + err
    L = H.lanes(encb, b)
    p = b["pos"]
    # byte-region streams first
    reg = encb[p + 9:p + b["bo"]]
    cur = 0; br = {}
    counts = [f["litc"], f["tc"], f["lc"], f["dc"]]
    for si in range(4):
        m = f["modes"][si]; c = counts[si]
        if m == 0: br[si] = list(reg[cur:cur + c]); cur += c
        elif m == 1: br[si] = [reg[cur]] * c; cur += 1
        else: br[si] = None
    if any(m != 2 for m in f["modes"]) and cur > len(reg): return None, "bycur"
    out = dict(br)
    used = [0] * 8
    if any(m == 2 for m in f["modes"]):
        if L.get("err") or L.get("rs", 0) == 0: return None, "lanes"
        base = p + b["bo"]; pay = L["pay"]
        starts = [0]
        for x in L["lanes"][:-1]: starts.append(starts[-1] + x)
        rds = [H.Lane(encb, base, s, pay) for s in starts]
        def take(li, n):
            used[li] += n
            return rds[li].take(n)
        for r in rds:
            if not r.refill(): return None, "ref0"
        for si in range(4):
            if f["modes"][si] != 2: continue
            if not rds[0].refill(): return None, "href"
            meta = [take(0, 3) for _ in range(11)]
            if not rds[0].refill(): return None, "href2"
            gb = take(0, 32)
            if gb == 0: return None, "gb0"
            mt, e = H.build_table(meta + [0] * 245)
            if mt is None: return None, "meta" + e
            mtab, mmax = mt
            need = 8 * bin(gb).count("1")
            got = []; i = 0
            while len(got) < need:
                for r in rds:
                    if not r.refill(): return None, "bref"
                for k in range(40):
                    if len(got) >= need: break
                    li = i % 8; e2 = mtab[rds[li].w & ((1 << mmax) - 1)]
                    take(li, e2 & 0xFF); got.append(e2 >> 8); i += 1
            lens = [0] * 256; gi = 0
            for g in range(32):
                if gb & (1 << g):
                    for k in range(8): lens[8 * g + k] = got[gi]; gi += 1
            st, e = H.build_table(lens)
            if st is None: return None, "main" + e
            tab, mx = st
            vals = []; i = 0
            while len(vals) < counts[si]:
                for r in rds:
                    if not r.refill(): return None, "sref"
                for k in range(40):
                    if len(vals) >= counts[si]: break
                    li = i % 8; e2 = tab[rds[li].w & ((1 << mx) - 1)]
                    take(li, e2 & 0xFF); vals.append(e2 >> 8); i += 1
            out[si] = vals
        # suffix pass over ALL distances (any symbol mode), S3.6.b
        dsym = out[3]
        suf = []; i = 0
        while i < len(dsym):
            for r in rds:
                if not r.refill(): return None, "sufref"
            for k in range(16):
                if i >= len(dsym): break
                sb = (dsym[i] >> 3) & 31
                suf.append(take(i % 8, sb)); i += 1
        out["suf"] = suf
    else:
        out["suf"] = []
        # suffix pass with no H? lanes empty; dc must be 0 or sb all 0? record
        if f["dc"] > 0:
            # suffix bits read from lanes requires bitstream; rs==0 here -> check sb==0 all
            sbs = [(s >> 3) & 31 for s in out[3]]
            if any(sbs): return None, "suf-nolanes-sb"
            out["suf"] = [0] * f["dc"]
    out["used"] = used
    return out, ""

def replay_block(streams, f, ds, gpos):
    # gpos = global out offset at block start (S4.1 first-byte rule)
    lit, tok, lenb, dsym, suf = streams[0], streams[1], streams[2], streams[3], streams["suf"]
    recent = list(streams.get("recent_in", [1, 1, 1, 1]))
    out = bytearray(); lc = 0; lic = 0; dc = 0
    if gpos == 0:
        if not lit: return None, "fbr-empty"
        out.append(lit[0]); lic = 1
    for t in tok:
        lit_short = (t >> 6) & 3; newd = (t >> 5) & 1
        if newd: rep = None; len_short = t & 31; lim = 31
        else: rep = (t >> 3) & 3; len_short = t & 7; lim = 7
        # decode_len lit
        if lit_short != 3: lrun = lit_short
        else:
            if lc >= len(lenb): return None, "len-exh-lit"
            ex = lenb[lc]; lc += 1
            if ex == 255:
                if lc + 4 > len(lenb): return None, "len-exh-lit32"
                ex = struct.unpack_from("<I", bytes(lenb), lc)[0]; lc += 4
            lrun = 3 + ex
        if lic + lrun > len(lit): return None, "lit-exh"
        growers = min(lrun, ds - len(out))  # block-end clamp (OVER-clamp; bounds -> GAP-06)
        out += bytes(lit[lic:lic + growers]); lic += lrun
        if len_short != lim: mc = len_short
        else:
            if lc >= len(lenb): return None, "len-exh-len"
            ex = lenb[lc]; lc += 1
            if ex == 255:
                if lc + 4 > len(lenb): return None, "len-exh-len32"
                ex = struct.unpack_from("<I", bytes(lenb), lc)[0]; lc += 4
            mc = lim + ex
        mlen = mc + 2
        if newd:
            if dc >= len(dsym): return None, "dist-exh"
            d = dist_recon(dsym[dc], suf[dc]); dc += 1; sel = 4
        else:
            d = recent[rep]; sel = rep
        if d == 0 or d > len(out) + gpos: return None, "C13"
        # match copy (forward, overlap ok); gpos window = prior out handled by caller via prefix
        base = len(out)
        mgrow = min(mlen, ds - base)  # block-end clamp
        for j in range(mgrow):
            out.append(out[base + j - d] if (base + j - d) >= 0 else streams["prefix"][gpos + base + j - d])
        for j in range(min(sel, 3), 0, -1): recent[j] = recent[j - 1]
        recent[0] = d
    streams["recent_in"] = recent
    return bytes(out), {"lic": lic, "lc": lc, "dc": dc}

def replay_stream(src_len_check_src, encb):
    blks, endp, ok, err = H.walk(encb)
    if not ok: return (False, "walk:" + err)
    streams0 = {"recent_in": [1, 1, 1, 1], "prefix": bytearray()}
    gpos = 0; full = bytearray()
    for bi, b in enumerate(blks):
        if b["tag"] == 0:
            full += encb[b["pos"] + 5:b["pos"] + 5 + b["ds"]]
            gpos += b["ds"]; streams0["prefix"] = full
            continue
        f = H.footer(encb, b)
        st, e = full_decode(encb, b, f)
        if st is None: return (False, "b%d dec:%s" % (bi, e))
        st["recent_in"] = streams0["recent_in"]; st["prefix"] = streams0["prefix"]
        r, info = replay_block(st, f, b["ds"], gpos)
        if r is None: return (False, "b%d rep:%s" % (bi, info))
        if len(r) != b["ds"]: return (False, "b%d len %d!=ds %d" % (bi, len(r), b["ds"]))
        full += r; gpos += b["ds"]; streams0["prefix"] = full
        streams0["recent_in"] = st["recent_in"]
    return (True, bytes(full))

if __name__ == "__main__":
    import json
    # args: alg gen n seed kw | --raw <hexfile>? keep simple
    alg = int(sys.argv[1], 0); gen = sys.argv[2]; n = int(sys.argv[3]); seed = int(sys.argv[4])
    kw = json.loads(sys.argv[5]) if len(sys.argv) > 5 else {}
    g = {"text": H.g_text(n, seed), "rand": H.g_rand(n, kw.get("alpha", 256), seed),
         "per": H.g_per(n, kw.get("per", 8), seed),
         "matchdist": H.g_matchdist(n, kw.get("dist", 1000), kw.get("mlen", 500), seed),
         "tailmerge": H.g_tailmerge(n, kw.get("tail", 200), seed),
         "run": H.g_run(n, kw.get("ch", 0x41)), "rawsplit": H.g_rawsplit(n, seed)}[gen]
    e = H.enc(g, alg)
    ok, res = replay_stream(g, e)
    if not ok: print("REPLAY-FAIL", res)
    else: print("REPLAY-OK" if res == g else "REPLAY-MISMATCH len=%d/%d" % (len(res), len(g)))
