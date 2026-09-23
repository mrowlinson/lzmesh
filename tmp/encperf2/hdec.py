#!/usr/bin/env python3
"""hdec.py — own Huffman-lane substream decoder (S3.3-S3.8 grammar, allowed 02 window).
Usage: hdec.py <encoded.bin> <expected_input.bin> [--dump N]
Extends tchan.py: decodes HUFFMAN-mode substreams (meta header on lane0, round-robin
symbols, distance-suffix pass), then replays per S3.9-S3.12/S4.1 and PROVES replay bytes
== expected slice. Sequential lane reader (batch refills transparent for decode order).
Prints per block: modes/counts, symbol-sha8 per substream, token table (first N, default 12,
--dump 0 = all), verify line. Exit 0 all replay-match; 1 mismatch.
"""
import struct, sys, hashlib
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from tchan import parse_blocks, lane_starts, u16, u32

class Lanes:
    def __init__(self, region, offs):
        self.r = region; self.bit = [o * 8 for o in offs]
    def read(self, lane, n):
        v = 0
        for i in range(n):
            p = self.bit[lane]
            byte = self.r[p // 8] if p // 8 < len(self.r) else 0
            v |= ((byte >> (p % 8)) & 1) << i
            self.bit[lane] += 1
        return v
    def peek(self, lane, n):
        v = self.read(lane, n); self.bit[lane] -= n; return v
    def skip(self, lane, n): self.bit[lane] += n

def revbits(c, L):
    r = 0
    for i in range(L): r |= ((c >> i) & 1) << (L - 1 - i)
    return r

def build_table(lengths):
    """lengths[s] in 0..10. Returns (table, maxlen). Raises on Kraft violation."""
    ml = max(lengths)
    if ml == 0: raise ValueError("empty table")
    if ml > 10: raise ValueError(f"maxlen {ml} > 10")
    if sum(1 << (10 - L) for L in lengths if L) != 1024:
        raise ValueError("kraft != 1024")
    cnt = [0] * (ml + 1)
    for L in lengths:
        if L: cnt[L] += 1
    code, first = 0, [0] * (ml + 1)
    for ln in range(1, ml + 1):
        code = (code + cnt[ln - 1]) << 1
        first[ln] = code
    nxt = first[:]
    table = [None] * (1 << ml)
    for s, L in enumerate(lengths):
        if not L: continue
        idx = revbits(nxt[L], L); nxt[L] += 1
        e = (s << 8) | L
        while idx < (1 << ml):
            table[idx] = e; idx += 1 << L
    if any(e is None for e in table): raise ValueError("incomplete table fill")
    return table, ml

def dec_sym(lanes, lane, table, ml):
    idx = lanes.peek(lane, ml)
    e = table[idx]
    L, s = e & 0xFF, e >> 8
    lanes.skip(lane, L)
    return s

def dec_huffman_substream(lanes, count):
    """Full S3.8: returns list of count symbols."""
    lanes.read(0, 0)  # refill markers are transparent to sequential reader
    meta = [lanes.read(0, 3) for _ in range(11)]
    gb = lanes.read(0, 32)
    if gb == 0: raise ValueError("group_bitmap zero")
    mtab, mml = build_table(meta + [0] * (256 - 11)) if False else (None, None)
    # meta table over 11 symbols only
    mtab11, mml11 = build_table11(meta)
    used = 8 * bin(gb).count("1")
    lens = [0] * 256
    vals = [dec_sym(lanes, i % 8, mtab11, mml11) for i in range(used)]
    vi = 0
    for g in range(32):
        if gb & (1 << g):
            for k in range(8):
                lens[8 * g + k] = vals[vi]; vi += 1
    table, ml = build_table(lens)
    return [dec_sym(lanes, j % 8, table, ml) for j in range(count)], (meta, gb, lens)

def build_table11(meta):
    ml = max(meta)
    if ml == 0: raise ValueError("empty meta")
    # Kraft over 11-symbol alphabet: pad with zeros to 256-shape? No: meta is its own
    # canonical code; validate completeness on its own maxlen: sum 2^(ml-len) == 2^ml.
    if sum(1 << (ml - L) for L in meta if L) != (1 << ml):
        raise ValueError(f"meta kraft fail ml={ml} meta={meta}")
    cnt = [0] * (ml + 1)
    for L in meta:
        if L: cnt[L] += 1
    code = 0; first = [0] * (ml + 1)
    for ln in range(1, ml + 1):
        code = (code + cnt[ln - 1]) << 1; first[ln] = code
    nxt = first[:]
    table = [None] * (1 << ml)
    for s, L in enumerate(meta):
        if not L: continue
        idx = revbits(nxt[L], L); nxt[L] += 1
        e = (s << 8) | L
        while idx < (1 << ml):
            table[idx] = e; idx += 1 << L
    return table, ml

def decode_block_full(b, blk, stream_off, hist=b""):
    base, ds = blk["pos"], blk["ds"]
    bo, fo = blk["bo"], blk["fo"]
    flags = blk["flags"]
    modes = [(flags >> s) & 7 for s in (0, 3, 6, 9)]
    counts = [blk["litc"], blk["tok"], blk["lenc"], blk["disc"]]
    br = b[base+9:base+bo]
    region = bytearray(b[base+bo:base+fo])
    offs, pay = lane_starts(region)
    if offs is None and any(m == 2 for m in modes):
        return {"err": "bad lane index"}
    lanes = Lanes(region, offs) if offs else None
    cur, syms = 0, {}
    order = ["lit", "tok", "len", "dis"]
    for nm, md, cnt in zip(order, modes, counts):
        if md == 0: syms[nm] = list(br[cur:cur+cnt]); cur += cnt
        elif md == 1:
            v = br[cur] if cnt else 0
            if cnt: cur += 1
            syms[nm] = [v] * cnt
        elif md == 2:
            s, _ = dec_huffman_substream(lanes, cnt)
            syms[nm] = s
        else: return {"err": f"reserved mode {md} on {nm}"}
    # distance suffix pass (S3.6.b/S3.11): lane (k mod 8), sequential
    toks, lits, lens, diss = syms["tok"], syms["lit"], syms["len"], syms["dis"]
    lz, rows = 0, []
    def dec_len(short, esc):
        nonlocal lz
        if short != esc: return short
        e = lens[lz]; lz += 1
        if e == 255:
            e = struct.unpack_from('<I', bytes(lens), lz)[0]; lz += 4
        return esc + e
    for ti, t in enumerate(toks):
        ls = t >> 6; nd = (t >> 5) & 1
        if nd: lsh, lim, rep = t & 31, 31, None
        else: rep, lsh, lim = (t >> 3) & 3, t & 7, 7
        lr = dec_len(ls, 3); mc = dec_len(lsh, lim)
        rows.append({"i": ti, "tok": t, "lr": lr, "nd": nd, "rep": rep, "mc": mc, "ml": mc + 2})
    di, dc = 0, 0
    for r in rows:
        if r["nd"]:
            s = diss[dc]; dc += 1
            sb, low3 = s >> 3, s & 7
            suf = lanes.read(di % 8, sb) if sb else 0
            r["dis"] = (8 << sb) + low3 + 8 * suf - 7
            r["dsym"] = s; r["sb"] = sb; r["suf"] = suf; di += 1
    out = bytearray(); lcur = 0
    if stream_off == 0:
        if not lits: return {"err": "first-byte no lits"}
        out.append(lits[0]); lcur = 1
    recent = [1, 1, 1, 1]
    for r in rows:
        room = ds - len(out)
        take_lr = min(r["lr"], max(room, 0))
        out += bytes(lits[lcur:lcur + take_lr]); lcur += r["lr"]
        if r["nd"]: d = r["dis"]; recent = [d] + recent[:3]
        else:
            d = recent[r["rep"]]; sel = r["rep"]
            for j in range(min(sel, 3), 0, -1): recent[j] = recent[j-1]
            recent[0] = d
        r["dused"] = d
        room = ds - len(out)
        for k in range(min(r["ml"], max(room, 0))):
            src = len(hist) + len(out) - d
            if src < 0: return {"err": f"bad distance {d} at out {len(out)} hist {len(hist)}"}
            win = hist + out
            out.append(win[src])
        r["pre_clamp_len"] = r["lr"] + r["ml"]
    return {"modes": modes, "counts": counts, "syms": syms, "rows": rows,
            "replay": bytes(out), "lit_used": lcur, "len_used": lz, "dis_used": dc,
            "recent_out": recent,
            "ok": (len(out) == ds and lcur == len(lits) and dc == len(diss) and lz == len(lens))}

def sha8(lst): return hashlib.sha256(bytes(lst)).hexdigest()[:8]

def main():
    if len(sys.argv) < 3: print(__doc__); return 2
    N = 12
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--dump" in sys.argv:
        N = int(sys.argv[sys.argv.index("--dump") + 1])
    enc = open(args[0], "rb").read(); exp = open(args[1], "rb").read()
    blocks, term_ok = parse_blocks(enc)
    print(f"blocks={len(blocks)} term_ok={term_ok}")
    if not term_ok: return 1
    rc, off, recent = 0, 0, [1, 1, 1, 1]
    for bi, blk in enumerate(blocks):
        if blk["tag"] == 0:
            seg = enc[blk["pos"]+5:blk["pos"]+5+blk["ds"]]
            ok = seg == exp[off:off+blk["ds"]]
            print(f"blk{bi} RAW ds={blk['ds']} bytes_match={ok}")
            if not ok: rc = 1
            off += blk["ds"]; continue
        try:
            r = decode_block_full(enc, blk, off)
        except Exception as e:
            print(f"blk{bi} DECODE-FAIL {e!r}"); return 1
        if "err" in r:
            print(f"blk{bi} ERR {r['err']}"); return 1
        # recent carry: decode_block_full replays blk0-style recent; multi-block streams
        # need chaining — recompute replay with incoming recent when off>0
        if off > 0:
            lits = r["syms"]["lit"]; rows = r["rows"]
            out = bytearray(); lcur = 0
            rec = list(recent)
            for row in rows:
                room = blk["ds"] - len(out)
                out += bytes(lits[lcur:lcur + min(row["lr"], max(room, 0))]); lcur += row["lr"]
                if row["nd"]: d = row["dis"]; rec = [d] + rec[:3]
                else:
                    d = rec[row["rep"]]; sel = row["rep"]
                    for j in range(min(sel, 3), 0, -1): rec[j] = rec[j-1]
                    rec[0] = d
                row["dused"] = d
                src = len(out) - d
                room = blk["ds"] - len(out)
                for k in range(min(row["ml"], max(room, 0))): out.append(out[src + k])
            r["replay"] = bytes(out); r["lit_used"] = lcur; r["recent_out"] = rec
            r["ok"] = (len(out) == blk["ds"] and lcur == len(lits))
        mn = lambda v: "RAW" if v == 0 else ("REP" if v == 1 else ("HUF" if v == 2 else f"R{v}"))
        ss = r["syms"]
        print(f"blk{bi} C ds={blk['ds']} bl={blk['bl']} modes={'/'.join(mn(v) for v in r['modes'])} "
              f"tok={blk['tok']} len={blk['lenc']} lit={blk['litc']} dis={blk['disc']}")
        print(f"  symsha lit={sha8(ss['lit'])} tok={sha8(ss['tok'])} len={sha8(ss['len'])} dis={sha8(ss['dis'])} "
              f"ok_all={r['ok']}")
        ok = r["replay"] == exp[off:off+blk["ds"]]
        print(f"  replay_match={ok} ({len(r['replay'])}B vs ds {blk['ds']})")
        if not (ok and r["ok"]): rc = 1
        lim = r["rows"] if N == 0 else r["rows"][:N]
        for row in lim:
            d = f"NEWDIS d={row['dused']} (sym={row.get('dsym',0):02x} sb={row.get('sb',0)} suf={row.get('suf',0)})" if row["nd"] else f"rep{row['rep']} d={row['dused']}"
            print(f"    t{row['i']}: tok={row['tok']:02x} litrun={row['lr']} {d} matchlen={row['ml']} (code {row['mc']})")
        if N and len(r["rows"]) > N: print(f"    ... +{len(r['rows'])-N} more")
        recent = r["recent_out"]; off += blk["ds"]
    print(f"total={off} expected={len(exp)} match_all={off==len(exp)}")
    return rc

if __name__ == "__main__":
    sys.exit(main())
