#!/usr/bin/env python3
"""OF-05 lane parser + distance predictor/forger (own code, own dir).
Hypothesis chain under test: S2.3/S2.5 framing+footer, S3.2 cursor,
S3.3 lane index, S3.6 suffix pass order, S3.9/S3.10 token replay, S3.11 formula.
Every prediction is checked against planted ground truth before any forge
conclusion is drawn from that sample.
"""
import struct, sys

def u16(b): return b[0] | (b[1] << 8)
def u32(b): return b[0] | (b[1] << 8) | (b[2] << 16) | (b[3] << 24)

def walk_blocks(s):
    """Own framing walk (S2.8 hypothesis). Returns list of (pos,tag,decoded)."""
    pos, out = 0, []
    n = len(s)
    while True:
        if pos >= n: raise ValueError("no terminator")
        t = s[pos]
        if t == 0xFF:
            if pos != n - 1: raise ValueError("trailing bytes")
            return out
        elif t == 0x00:
            ds = u32(s[pos+1:pos+5]); out.append((pos, t, ds)); pos += 5 + ds
        elif t == 0x01:
            ds = u32(s[pos+1:pos+5]); fo = u16(s[pos+7:pos+9])
            out.append((pos, t, ds)); pos += fo + 10
        else:
            raise ValueError("bad tag 0x%02x" % t)

def parse_comp(s, pos):
    ds = u32(s[pos+1:pos+5]); bo = u16(s[pos+5:pos+7]); fo = u16(s[pos+7:pos+9])
    f = pos + fo
    flags = u16(s[f:f+2]); tc = u16(s[f+2:f+4]); lc = u16(s[f+4:f+6])
    litc = u16(s[f+6:f+8]); dc = u16(s[f+8:f+10])
    modes = [(flags >> (3*i)) & 7 for i in range(4)]
    return {"pos": pos, "ds": ds, "bo": bo, "fo": fo, "flags": flags,
            "tc": tc, "lc": lc, "litc": litc, "dc": dc, "modes": modes}

def byte_cursor(info):
    """S3.2 hypothesis: substream payload file offsets. Returns dict or None."""
    cur = 9
    counts = [info["litc"], info["tc"], info["lc"], info["dc"]]
    res = {}
    for k, nm in enumerate(["lit", "tok", "len", "dis"]):
        m, c = info["modes"][k], counts[k]
        if m == 0: res[nm] = (cur, c); cur += c
        elif m == 1: res[nm] = (cur, 1 if c else 0); cur += (1 if c else 0)
        elif m == 2: res[nm] = (None, 0)
        else: return None
    res["cursor_end"] = cur
    return res

def parse_lanes(src, rpos, region):
    """S3.3 hypothesis. Returns (payload_bytes, lanestarts, index_bits).
    Field loads are u32le from the SOURCE (S3.3.f + S3.4.a: 4 bytes available
    within remaining source, may extend past region into footer)."""
    n = len(region)
    if n == 0: return (b"", [0]*8, 0)
    ib = region[-1] >> 3
    if not (1 <= ib <= 23): raise ValueError("index_bits=%d" % ib)
    idx_size = max(4, (7*ib + 12)//8)
    if n <= idx_size: raise ValueError("region<=index")
    pay = n - idx_size
    lens = []
    for i in range(7):
        bit = i*ib; by = bit//8; sh = bit % 8
        a = rpos + pay + by
        if a + 4 > len(src): raise ValueError("index load past source end")
        v = (u32(src[a:a+4]) >> sh) & ((1 << ib) - 1)
        lens.append(v)
    starts = [0]
    for v in lens: starts.append(starts[-1] + v)
    if any(x > pay for x in starts): raise ValueError("lane start>pay")
    lens.append(pay - starts[-1])
    starts.append(pay)
    return (region[:pay], starts, ib)

def lane_bit(pay, start, p):
    b = pay[start + p//8]
    return (b >> (p % 8)) & 1

def lane_bits_val(pay, start, p0, k):
    v = 0
    for i in range(k):
        v |= lane_bit(pay, start, p0+i) << i
    return v

def predict_distances(s, info, cur):
    """Predict all new distances. Requires dis symbols in byte_region and
    zero lane start offsets (no HUFFMAN anywhere). Returns list of dicts."""
    if info["modes"][3] not in (0, 1): raise ValueError("dis huffman")
    if any(m == 2 for m in info["modes"]): raise ValueError("huffman present")
    pos = info["pos"]
    doff, dn = cur["dis"]
    if info["dc"] == 0: return []
    if info["modes"][3] == 0:
        syms = list(s[pos+doff:pos+doff+info["dc"]])
    else:
        syms = [s[pos+doff]] * info["dc"]
    region = bytes(s[pos+info["bo"]:pos+info["fo"]])
    pay, starts, ib = parse_lanes(s, pos+info["bo"], region)
    out = []
    lanecur = [0]*8
    for j, sym in enumerate(syms):
        k = sym >> 3; lo = sym & 7
        ln = j % 8
        suf = lane_bits_val(pay, starts[ln], lanecur[ln], k)
        d = (8 << k) + lo + 8*suf - 7
        out.append({"j": j, "sym": sym, "k": k, "lo": lo, "lane": ln,
                    "bitpos": lanecur[ln], "suf": suf, "d": d,
                    "sym_off": (pos+doff+j) if info["modes"][3]==0 else pos+doff})
        lanecur[ln] += k
    return out

def replay_tokens(s, info, cur, block_start_out, first_block_global0):
    """S3.9/S3.10/S4.1 hypothesis replay. Returns (tokens, total_written).
    tokens: list of (lit_run, new_dist, sel, match_len)."""
    if info["modes"][1] == 2 or info["modes"][2] == 2: raise ValueError("tok/len huffman")
    pos = info["pos"]
    toff, _ = cur["tok"]; loff, _ = cur["len"]
    if info["modes"][1] == 0: toks = list(s[pos+toff:pos+toff+info["tc"]])
    else: toks = [s[pos+toff]] * info["tc"]
    if info["modes"][2] == 0: lb = list(s[pos+loff:pos+loff+info["lc"]])
    else: lb = [s[pos+loff]] * info["lc"]
    li = [0]
    def dlen(short, esc):
        if short != esc: return short
        e = lb[li[0]]; li[0] += 1
        if e == 255:
            v = u32(bytes(lb[li[0]:li[0]+4])); li[0] += 4
            return esc + v
        return esc + e
    toks_out = []
    lit_consumed = 0; written = 0
    if first_block_global0:
        if info["litc"] == 0: raise ValueError("firstbyte but litc==0")
        lit_consumed += 1; written += 1
    for t in toks:
        lr = dlen((t >> 6) & 3, 3)
        if (t >> 5) & 1:
            mc = dlen(t & 31, 31); toks_out.append((lr, 1, 4, mc+2))
        else:
            sel = (t >> 3) & 3; mc = dlen(t & 7, 7)
            toks_out.append((lr, 0, sel, mc+2))
        lit_consumed += lr; written += lr + toks_out[-1][3]
    return toks_out, written, lit_consumed, li[0]

def main(path):
    s = open(path, "rb").read()
    blocks = walk_blocks(s)
    print("blocks=%d total_decoded=%d size=%d" % (len(blocks), sum(b[2] for b in blocks), len(s)))
    outpos = 0
    for bi, (pos, tag, ds) in enumerate(blocks):
        if tag != 0x01:
            outpos += ds; continue
        info = parse_comp(s, pos)
        cur = byte_cursor(info)
        print("b%d@%d ds=%d bo=%d fo=%d flags=0x%04x modes=%s counts(t/l/lit/d)=%d/%d/%d/%d cursor_end=%s" % (
            bi, pos, ds, info["bo"], info["fo"], info["flags"], info["modes"],
            info["tc"], info["lc"], info["litc"], info["dc"],
            cur["cursor_end"] if cur else "RES?"))
        if cur is None: outpos += ds; continue
        try:
            pd = predict_distances(s, info, cur)
            for r in pd:
                print("  dis[%d] sym=0x%02x k=%d lo=%d lane=%d bit=%d suf=%d d=%d sym_off=%d" % (
                    r["j"], r["sym"], r["k"], r["lo"], r["lane"], r["bitpos"], r["suf"], r["d"], r["sym_off"]))
        except ValueError as e:
            print("  predict: SKIP (%s)" % e)
        try:
            toks, written, litc_used, lused = replay_tokens(s, info, cur, outpos, outpos == 0)
            ok = (written == ds and litc_used == info["litc"] and lused == info["lc"])
            print("  replay: ntok=%d written=%d(ds=%d) litused=%d(litc=%d) lenused=%d(lc=%d) CONSISTENT=%s" % (
                len(toks), written, ds, litc_used, info["litc"], lused, info["lc"], ok))
            # match dst for each new_dist token
            w = outpos + (1 if outpos == 0 else 0)
            di = 0
            for (lr, nd, sel, ml) in toks:
                w += lr
                if nd:
                    print("  newdist#%d match_dst=%d (match_len=%d)" % (di, w, ml)); di += 1
                w += ml
        except ValueError as e:
            print("  replay: SKIP (%s)" % e)
        outpos += ds

if __name__ == "__main__":
    main(sys.argv[1])
