#!/usr/bin/env python3
"""S2/S3 parser + replay per allowed spec windows (02 lines1-1001, 03, 10 s10.2).
Reads only files passed as argv (ours). No other input.
Usage: parse2b.py <encoded.bin> [--replay <orig.bin>] [--dump]
Exit 0 + prints block/substream/token summary.
"""
import struct
import sys

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def rev_bits(c, L):
    r = 0
    for _ in range(L):
        r = (r << 1) | (c & 1)
        c >>= 1
    return r

class Huff:
    def __init__(self, lengths):
        self.lengths = list(lengths)
        nz = [(i, L) for i, L in enumerate(lengths) if L]
        if not nz:
            raise ValueError("huff: no lengths")
        for _, L in nz:
            if L > 10:
                raise ValueError("huff: len>10")
        s = sum(1 << (10 - L) for _, L in nz)
        if s != 1024:
            raise ValueError(f"huff: kraft {s} != 1024")
        self.max_len = max(L for _, L in nz)
        cnt = [0] * 11
        for _, L in nz:
            cnt[L] += 1
        first = [0] * 11
        code = 0
        for ln in range(1, 11):
            code = (code + cnt[ln-1]) << 1
            first[ln] = code
        nxt = list(first)
        self.table = [None] * (1 << self.max_len)
        for sym in range(len(lengths)):
            L = lengths[sym]
            if not L:
                continue
            c = nxt[L]
            nxt[L] += 1
            idx = rev_bits(c, L)
            step = 1 << L
            ent = (sym << 8) | L
            j = idx
            while j < len(self.table):
                self.table[j] = ent
                j += step

    def dec_one(self, rd):
        w = rd.peek(self.max_len)
        ent = self.table[w]
        if ent is None:
            raise ValueError("huff: empty slot")
        L = ent & 0xFF
        rd.eat(L)
        return ent >> 8

class Lane:
    def __init__(self, data: bytes):
        self.v = int.from_bytes(data, "little") if data else 0
        self.nbits = len(data) * 8
        self.pos = 0
    def peek(self, n):
        if n == 0:
            return 0
        if self.pos + n > self.nbits:
            raise ValueError(f"lane overrun pos={self.pos} n={n} size={self.nbits}")
        return (self.v >> self.pos) & ((1 << n) - 1)
    def eat(self, n):
        self.pos += n
    def read(self, n):
        x = self.peek(n)
        self.pos += n
        return x

def parse_lanes(region: bytes):
    if len(region) == 0:
        return None
    ib = region[-1] >> 3
    if not (1 <= ib <= 23):
        raise ValueError(f"index_bits {ib} out of range")
    isize = max(4, (7 * ib + 12) // 8)
    if not (len(region) > isize):
        raise ValueError("region <= index")
    psz = len(region) - isize
    idx = region[psz:]
    ival = int.from_bytes(idx, "little")
    lens = [(ival >> (i * ib)) & ((1 << ib) - 1) for i in range(7)]
    s = sum(lens)
    if s > psz:
        raise ValueError(f"lane lens sum {s} > payload {psz}")
    lens.append(psz - s)
    off = 0
    lanes = []
    for L in lens:
        lanes.append(Lane(region[off:off+L]))
        off += L
    return {"index_bits": ib, "index_size": isize, "payload": psz,
            "lens": lens, "lanes": lanes}

def decode_huff_substream(lanes, count):
    if lanes is None:
        raise ValueError("huff needs bitstream")
    l0 = lanes[0]
    meta = [l0.read(3) for _ in range(11)]
    gb = l0.read(32)
    if gb == 0:
        raise ValueError("group_bitmap zero")
    mh = Huff(meta + [0] * 245)
    used = 8 * bin(gb).count("1")
    vals = []
    for k in range(used):
        vals.append(mh.dec_one(lanes[k % 8]))
    lengths = [0] * 256
    p = 0
    for g in range(32):
        if gb & (1 << g):
            for j in range(8):
                lengths[8*g+j] = vals[p]
                p += 1
    h = Huff(lengths)
    out = []
    for j in range(count):
        out.append(h.dec_one(lanes[j % 8]))
    return {"syms": out, "meta": meta, "gb": gb, "lengths": lengths,
            "maxlen": h.max_len}

def parse_stream(path):
    b = open(path, "rb").read()
    pos = 0
    blocks = []
    n = len(b)
    while True:
        if pos >= n:
            raise ValueError("no END")
        tag = b[pos]
        if tag == 0xFF:
            if pos != n - 1:
                raise ValueError(f"END at {pos} but len {n}")
            break
        if tag == 0x00:
            if pos + 5 > n:
                raise ValueError("trunc raw hdr")
            ds = u32(b, pos+1)
            if ds == 0:
                raise ValueError("raw ds 0")
            blocks.append({"tag": 0, "off": pos, "ds": ds, "total": 5+ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n:
                raise ValueError("trunc comp hdr")
            ds = u32(b, pos+1)
            bo = u16(b, pos+5)
            fo = u16(b, pos+7)
            rem = n - pos
            if ds == 0 or ds > 0x7FFFFFFF or bo < 9 or bo > fo or not (fo < ds) or not (fo+10 < rem):
                raise ValueError(f"C1-C7 fail ds={ds} bo={bo} fo={fo} rem={rem}")
            fbase = pos + fo
            flags = u16(b, fbase)
            tc = u16(b, fbase+2)
            lc = u16(b, fbase+4)
            litc = u16(b, fbase+6)
            dc = u16(b, fbase+8)
            if tc == 0 or tc > ds or lc > ds or litc > ds or dc > tc:
                raise ValueError(f"C8-C12 fail tc={tc} lc={lc} litc={litc} dc={dc} ds={ds}")
            modes = [(flags >> 0) & 7, (flags >> 3) & 7, (flags >> 6) & 7, (flags >> 9) & 7]
            for m in modes:
                if m > 2:
                    raise ValueError(f"mode {modes} reserved")
            byreg = b[pos+9:pos+bo]
            region = b[pos+bo:pos+fo]
            cur = 0
            subs = {}
            counts = [litc, tc, lc, dc]
            names = ["lit", "tok", "len", "dist"]
            for si in range(4):
                m = modes[si]
                c = counts[si]
                if m == 2:
                    subs[names[si]] = None  # huffman later
                elif c == 0:
                    subs[names[si]] = []
                elif m == 0:
                    if cur + c > len(byreg):
                        raise ValueError("byte region overrun")
                    subs[names[si]] = list(byreg[cur:cur+c])
                    cur += c
                elif m == 1:
                    if cur + 1 > len(byreg):
                        raise ValueError("byte region overrun rep")
                    subs[names[si]] = [byreg[cur]] * c
                    cur += 1
            if cur > len(byreg):
                raise ValueError("byte cursor")
            li = parse_lanes(region) if len(region) else None
            if any(m == 2 for m in modes) and li is None:
                raise ValueError("huff needs bitstream")
            lanes = li["lanes"] if li else None
            hinfo = {}
            order = [("lit", litc, 0), ("tok", tc, 1), ("len", lc, 2), ("dist", dc, 3)]
            for nm, c, si in order:
                if modes[si] == 2:
                    r = decode_huff_substream(lanes, c)
                    subs[nm] = r["syms"]
                    hinfo[nm] = {k: r[k] for k in ("meta", "gb", "maxlen")}
            # distance suffix pass (always from lanes when any suffix_bits>0)
            dists = []
            sufs = []
            if dc:
                need = any((s >> 3) > 0 for s in subs["dist"])
                if need and lanes is None:
                    raise ValueError("suffix needs lanes")
                for i, s in enumerate(subs["dist"]):
                    sb = s >> 3
                    lo = s & 7
                    v = lanes[i % 8].read(sb) if sb else 0
                    sufs.append(v)
                    dists.append((8 << sb) + lo + 8 * v - 7)
            else:
                dists = []
            blocks.append({"tag": 1, "off": pos, "ds": ds, "bo": bo, "fo": fo,
                           "total": fo+10, "flags": flags, "modes": modes,
                           "tc": tc, "lc": lc, "litc": litc, "dc": dc,
                           "subs": subs, "dists": dists, "sufs": sufs,
                           "lane": None if li is None else {k: li[k] for k in ("index_bits", "index_size", "payload", "lens")},
                           "hinfo": hinfo,
                           "lanepos": None if lanes is None else [l.pos for l in lanes],
                           "lanebits": None if lanes is None else [l.nbits for l in lanes]})
            pos += fo + 10
        else:
            raise ValueError(f"bad tag {tag:#x} at {pos}")
    return {"bytes": b, "blocks": blocks}

def replay(blocks, verbose=False):
    out = bytearray()
    recent = [1, 1, 1, 1]
    toks_all = []
    clamps = []
    for bi, blk in enumerate(blocks):
        if blk["tag"] == 0:
            continue  # caller splices raw (single-comp paths only use this)
        lit = blk["subs"]["lit"]
        tok = blk["subs"]["tok"]
        lb = blk["subs"]["len"]
        dd = blk["dists"]
        lip = 0
        lep = 0
        dp = 0
        start = len(out)
        if len(out) == 0:
            if not lit:
                raise ValueError("S4.1.b")
            out.append(lit[0])
            lip = 1
        for ti, t in enumerate(tok):
            rb = list(recent)
            pre_out = len(out)
            lit_short = (t >> 6) & 3
            new = (t >> 5) & 1
            if new:
                ls = t & 0x1F
                lim = 31
                rep = None
            else:
                rep = (t >> 3) & 3
                ls = t & 7
                lim = 7
            def dl(short, esc):
                nonlocal lep
                if short != esc:
                    return short
                if lep >= len(lb):
                    raise ValueError("C16")
                e = lb[lep]
                lep += 1
                if e == 255:
                    if lep + 4 > len(lb):
                        raise ValueError("C16.u32")
                    e = lb[lep] | (lb[lep+1] << 8) | (lb[lep+2] << 16) | (lb[lep+3] << 24)
                    lep += 4
                return esc + e
            lr = dl(lit_short, 3)
            mc = dl(ls, lim)
            ml = mc + 2
            if new:
                if dp >= len(dd):
                    raise ValueError("C14")
                d = dd[dp]
                dp += 1
                sel = 4
                kind = "NEW"
            else:
                d = recent[rep]
                sel = rep
                kind = f"REP{rep}"
            if lip + lr > len(lit):
                raise ValueError("C15")
            # update recent (move-to-front)
            if new:
                dd0 = d
                for j in range(3, 0, -1):
                    recent[j] = recent[j-1]
                recent[0] = dd0
            else:
                dd0 = recent[sel]
                for j in range(min(sel, 3), 0, -1):
                    recent[j] = recent[j-1]
                recent[0] = dd0
            # MEASURED (2B): final terminator's L2 may overshoot ds; Apple
            # decoder stops at ds (cap51700 still returns ds sum). Clamp here.
            have = len(out) - start
            allow = blk["ds"] - have
            take = lr + ml
            dropped = 0
            if take > allow:
                dropped = take - allow
                clamps.append({"blk": bi, "idx": ti, "tok": t, "drop": dropped})
                if ti != len(tok) - 1:
                    raise ValueError(f"C21 blk{bi} filled at tok{ti}, toks remain")
                if dropped > ml:
                    raise ValueError(f"CLAMP-LIT blk{bi} tok{ti}: drop {dropped} > L {ml}")
            out.extend(lit[lip:lip+lr])
            lip += lr
            if d == 0 or d > len(out):
                raise ValueError(f"C13 d={d} written={len(out)}")
            emit_ml = ml - dropped
            for _ in range(emit_ml):
                out.append(out[len(out)-d])
            toks_all.append({"blk": bi, "idx": ti, "tok": t, "kind": kind,
                             "D": d, "L": ml, "lit": lr, "mc": mc,
                             "pre": pre_out, "mstart": pre_out + lr,
                             "emitted": lr + emit_ml, "dropped": dropped,
                             "recent_before": rb, "recent_after": list(recent)})
            if dropped:
                break
        # end checks C17-C20 (non-truncated)
        if len(out) != start + blk["ds"]:
            raise ValueError(f"C17 blk{bi}: wrote {len(out)-start} want {blk['ds']}")
        if lip != len(lit):
            raise ValueError(f"C18 blk{bi}: lip {lip}/{len(lit)}")
        if dp != len(dd):
            raise ValueError(f"C19 blk{bi}: dp {dp}/{len(dd)}")
        if lep != len(lb):
            raise ValueError(f"C20 blk{bi}: lep {lep}/{len(lb)}")
    return {"out": bytes(out), "toks": toks_all, "clamps": clamps}

def main():
    args = sys.argv[1:]
    if not args:
        print("usage: parse2b.py <enc.bin> [--replay <orig>] [--dump]", file=sys.stderr)
        return 2
    enc = args[0]
    want_replay = None
    dump = "--dump" in args
    if "--replay" in args:
        want_replay = args[args.index("--replay")+1]
    r = parse_stream(enc)
    bs = r["blocks"]
    print(f"file={enc} len={len(r['bytes'])} blocks={len(bs)}")
    for i, bl in enumerate(bs):
        if bl["tag"] == 0:
            print(f"blk{i}: RAW ds={bl['ds']} total={bl['total']}")
        else:
            print(f"blk{i}: COMP ds={bl['ds']} bo={bl['bo']} fo={bl['fo']} total={bl['total']} "
                  f"flags=0x{bl['flags']:04x} modes(l/t/L/d)={bl['modes']} "
                  f"tc={bl['tc']} lc={bl['lc']} litc={bl['litc']} dc={bl['dc']} "
                  f"lanes={None if bl['lane'] is None else bl['lane']['lens']} "
                  f"ib={None if bl['lane'] is None else bl['lane']['index_bits']}")
            if bl["hinfo"]:
                for k, v in bl["hinfo"].items():
                    print(f"  huff.{k}: maxlen={v['maxlen']} gb=0x{v['gb']:08x} meta={v['meta']}")
            print(f"  toks={' '.join(f'{t:02x}' for t in bl['subs']['tok'][:64])}"
                  f"{' ...' if len(bl['subs']['tok']) > 64 else ''}")
            print(f"  dists={bl['dists'][:16]}{' ...' if len(bl['dists']) > 16 else ''}")
            if bl["lanepos"] is not None:
                print(f"  lanepos={bl['lanepos']} lanebits={bl['lanebits']}")
    # replay compressed blocks; splice raw blocks from stream bytes
    comp = [b for b in bs if b["tag"] == 1]
    # handle raw blocks in replay by injecting literal passthrough
    full_out = bytearray()
    # simplest: replay in block order using stream bytes for raw
    sb = r["bytes"]
    recent_holder = [1, 1, 1, 1]
    all_toks = []
    for bl in bs:
        if bl["tag"] == 0:
            d = sb[bl["off"]+5:bl["off"]+5+bl["ds"]]
            full_out.extend(d)
        else:
            # replay single block with running recent/out — emulate by temp replay
            # run replay() on prefix? instead inline: call replay on [bl] with injected state
            # hack: temporarily replay with global state via manual loop
            # reuse replay() by stitching: we replay comp blocks sequentially sharing recent/out
            # implement here by calling module replay on one block with patched initial state
            import types
            # manual: set up closure state
            # easiest: accumulate comp blocks and replay jointly with raw spliced as pre-output
            pass
    if comp and all(b["tag"] == 1 for b in bs):
        rr = replay(bs)
        print(f"replay: out={len(rr['out'])} toks={len(rr['toks'])}")
        for t in rr["toks"][:80]:
            print(f"  t{t['idx']:02d} {t['tok']:02x} {t['kind']:4s} D={t['D']} L={t['L']} lit={t['lit']} rb={t['recent_before']}")
        if len(rr["toks"]) > 80:
            print(f"  ... +{len(rr['toks'])-80} toks")
        if want_replay:
            orig = open(want_replay, "rb").read()
            print(f"replay_match={rr['out'] == orig} orig={len(orig)}")
    elif dump:
        print("mixed/raw replay skipped (single-comp only)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
