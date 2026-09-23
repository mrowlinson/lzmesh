#!/usr/bin/env python3
"""tokdump — own HUFFMAN-lane parser/dumper from 02 S2/S3/S4 (gap07b2). Own code.
Usage: tokdump.py <encfile> <expectedfile> [--tokout F] [--no-firstbyte]
       [--reset-recents] [--quiet]
Exit 0 always; verdicts on stdout as CHK lines. Full token rows to --tokout.
"""
import struct
import sys


class Reject(Exception):
    pass


def u16(b, o):
    return b[o] | (b[o + 1] << 8)


def u32(b, o):
    return b[o] | (b[o + 1] << 8) | (b[o + 2] << 16) | (b[o + 3] << 24)


def build_canon(lengths, alpha):
    """lengths[s]=L or 0 over alphabet range(alpha). Returns dict or raises."""
    ml = 0
    for L in lengths:
        if L > ml:
            ml = L
    if ml == 0:
        raise Reject("empty-table")
    if ml > 10:
        raise Reject("maxlen>10")
    kraft = 0
    for L in lengths:
        if L:
            kraft += 1 << (10 - L)
    count = [0] * (ml + 1)
    for L in lengths:
        if L:
            count[L] += 1
    first = [0] * (ml + 1)
    code = 0
    for L in range(1, ml + 1):
        code = (code + count[L - 1]) << 1
        first[L] = code
    syms = {}
    for s, L in enumerate(lengths):
        if L:
            syms.setdefault(L, []).append(s)
    return {"maxlen": ml, "kraft": kraft, "count": count, "first": first,
            "syms": syms}


def decode_one(t, getbit):
    code = 0
    for L in range(1, t["maxlen"] + 1):
        code = (code << 1) | getbit()
        c = t["count"][L]
        if c and t["first"][L] <= code < t["first"][L] + c:
            return t["syms"][L][code - t["first"][L]]
    raise Reject("bad-code")


class Lanes:
    def __init__(self, payload, starts, lens):
        self.bytes = payload
        # bit positions: byte starts scaled to bits (BUGFIX: was bytes)
        self.pos = [s * 8 for s in starts]
        self.lens = lens  # byte lengths per lane
        self.starts = starts

    def getbit(self, lane):
        p = self.pos[lane]
        by = p // 8
        if by >= self.starts[lane] + self.lens[lane]:
            raise Reject("lane-overrun")
        v = (self.bytes[by] >> (p % 8)) & 1
        self.pos[lane] = p + 1
        return v

    def getbits(self, lane, n):
        v = 0
        for i in range(n):
            v |= self.getbit(lane) << i
        return v


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        print("usage: tokdump.py encfile expectedfile [--tokout F] ...")
        return 2
    encf, expf = args[0], args[1]
    tokout = None
    no_firstbyte = False
    reset_recents = False
    quiet = False
    dbg = False
    i = 2
    while i < len(args):
        if args[i] == "--tokout":
            tokout = args[i + 1]
            i += 2
        elif args[i] == "--no-firstbyte":
            no_firstbyte = True
            i += 1
        elif args[i] == "--reset-recents":
            reset_recents = True
            i += 1
        elif args[i] == "--quiet":
            quiet = True
            i += 1
        elif args[i] == "--dbg":
            dbg = True
            i += 1
        else:
            i += 1
    enc = open(encf, "rb").read()
    exp = open(expf, "rb").read()
    out = bytearray()
    recents = [1, 1, 1, 1]
    n = len(enc)
    pos = 0
    nb = 0
    chks = []  # (name, pred, meas, ok)
    tokrows = []  # (block, idx, tok, litrun, new, rep, short, mlen, dist)
    huff_infos = []  # per HUFFMAN substream dict
    lasttoks = []  # per comp block (tok,new,rep,mlen)
    fails = []

    def chk(name, pred, meas):
        chks.append((name, pred, meas, str(pred) == str(meas)))

    try:
        while True:
            if pos >= n:
                raise Reject("no-term")
            tag = enc[pos]
            if tag == 0xFF:
                break
            if tag == 0x00:
                if pos + 5 > n:
                    raise Reject("C1-raw")
                ds = u32(enc, pos + 1)
                if ds == 0:
                    raise Reject("raw-ds0")
                if pos + 5 + ds > n:
                    raise Reject("raw-trunc")
                out += enc[pos + 5:pos + 5 + ds]
                nb += 1
                pos += 5 + ds
                continue
            if tag != 0x01:
                raise Reject("badtag")
            # compressed block
            bstart = pos
            remaining = n - pos
            if remaining < 9:
                raise Reject("C1")
            ds = u32(enc, pos + 1)
            bo = u16(enc, pos + 5)
            fo = u16(enc, pos + 7)
            if ds == 0:
                raise Reject("C2")
            if ds > 0x7FFFFFFF:
                raise Reject("C3")
            if bo < 9:
                raise Reject("C4")
            if bo > fo:
                raise Reject("C5")
            if not (fo < ds):
                raise Reject("C6")
            if not (fo + 10 < remaining):
                raise Reject("C7")
            bend = pos + fo + 10
            blk = enc[pos:bend]
            flags = u16(enc, pos + fo)
            tok_c = u16(enc, pos + fo + 2)
            len_c = u16(enc, pos + fo + 4)
            lit_c = u16(enc, pos + fo + 6)
            dist_c = u16(enc, pos + fo + 8)
            if tok_c == 0:
                raise Reject("C8")
            if tok_c > ds:
                raise Reject("C9")
            if len_c > ds:
                raise Reject("C10")
            if lit_c > ds:
                raise Reject("C11")
            if dist_c > tok_c:
                raise Reject("C12")
            modes = [(flags >> (3 * k)) & 7 for k in range(4)]
            for m in modes:
                if m > 2:
                    raise Reject("resmode")
            resv = (flags >> 12) & 15
            if resv != 0:
                fails.append("resvbits=%x" % resv)
            cur = 9
            streams = [None] * 4
            counts = [lit_c, tok_c, len_c, dist_c]
            need_huff = False
            for k in range(4):
                if modes[k] == 2:
                    need_huff = True
                    continue
                c = counts[k]
                if c == 0:
                    if modes[k] != 0:
                        fails.append("b%d sub%d empty-nonraw" % (nb, k))
                    streams[k] = b""
                    continue
                if modes[k] == 0:
                    if cur + c > bo:
                        raise Reject("cursor")
                    streams[k] = blk[cur:cur + c]
                    cur += c
                else:
                    if cur + 1 > bo:
                        raise Reject("cursor")
                    streams[k] = blk[cur:cur + 1] * c
                    cur += 1
            if cur > bo:
                raise Reject("cursor")
            region = blk[bo:fo]
            ib = None
            laneb = None
            lanes = None
            if len(region) == 0:
                if need_huff:
                    raise Reject("S3.2.c")
            else:
                ib = region[-1] >> 3
                if not (1 <= ib <= 23):
                    raise Reject("S3.3.a")
                rsz = len(region)
                isz = max(4, (7 * ib + 12) // 8)
                if not (rsz > isz):
                    raise Reject("S3.3.b")
                payload = region[:rsz - isz]
                idx = region[rsz - isz:]
                laneb = []
                for li in range(7):
                    bit = li * ib
                    val = 0
                    for kk in range(ib):
                        bp = bit + kk
                        if bp // 8 < len(idx):
                            val |= ((idx[bp // 8] >> (bp % 8)) & 1) << kk
                    laneb.append(val)
                starts = [0]
                for li in range(7):
                    starts.append(starts[-1] + laneb[li])
                if any(s > len(payload) for s in starts):
                    raise Reject("S3.3.d")
                lane7 = len(payload) - starts[7]
                if lane7 < 0:
                    raise Reject("S3.3.d7")
                laneb.append(lane7)
                starts = starts[:8]
                if dbg:
                    print("DBG b=%d rsz=%d isz=%d ib=%d payload=%d lanes=%s" %
                          (nb, rsz, isz, ib, len(payload), laneb))
                    print("DBG idx=%s" % idx.hex(" "))
                for li in range(7):  # S3.3.f loads: 4B within source
                    off = len(payload) + (li * ib) // 8
                    if bstart + bo + off + 4 > n:
                        fails.append("b%d S3.3.f-load%d" % (nb, li))
                import math
                mx = max(laneb)
                if mx >= 1 and ib != math.floor(math.log2(mx)) + 1:
                    fails.append("b%d S3.3.e ib%d-mx%d" % (nb, ib, mx))
                lanes = Lanes(payload, starts, laneb)
                order = [0, 1, 2, 3] if need_huff else []
                for k in order:
                    if modes[k] != 2:
                        continue
                    meta = [lanes.getbits(0, 3) for _ in range(11)]
                    gbm = lanes.getbits(0, 32)
                    if gbm == 0:
                        raise Reject("S3.8.a")
                    mt = build_canon(meta + [0] * (256 - 11), 256)
                    if mt["kraft"] != 1024:
                        raise Reject("meta-kraft")
                    if max(meta) > 7:
                        raise Reject("meta>7")
                    used = 8 * bin(gbm).count("1")
                    got = [decode_one(mt, lambda L=(j % 8): lanes.getbit(L))
                           for j in range(used)]
                    if any(g > 10 for g in got):
                        raise Reject("len>10")
                    lengths = [0] * 256
                    p = 0
                    for g in range(32):
                        if (gbm >> g) & 1:
                            for t8 in range(8):
                                lengths[8 * g + t8] = got[p]
                                p += 1
                    supp_out = [s for s, L in enumerate(lengths)
                                if L and not ((gbm >> (s // 8)) & 1)]
                    if supp_out:
                        raise Reject("S3.8.c")
                    maint = build_canon(lengths, 256)
                    if dbg:
                        print("DBG b=%d sub=%d meta=%s metak=%d gbm=%08x "
                              "used=%d got=%s" %
                              (nb, k, meta, mt["kraft"], gbm, used, got))
                        print("DBG kraft=%d maxlen=%d lens=%s" %
                              (maint["kraft"], maint["maxlen"],
                               [(s, L) for s, L in enumerate(lengths) if L]))
                    if maint["kraft"] != 1024:
                        raise Reject("main-kraft")
                    c = counts[k]
                    syms = [decode_one(maint, lambda L=(j % 8): lanes.getbit(L))
                            for j in range(c)]
                    streams[k] = bytes(syms)
                    huff_infos.append({"b": nb, "sub": k, "count": c,
                                       "meta_max": max(meta),
                                       "groups": bin(gbm).count("1"),
                                       "maxlen": maint["maxlen"]})
            lit_b, tok_b, len_b, dist_syms = streams
            if not quiet:
                print("BLK %d comp ds=%d bo=%d fo=%d flags=%04x modes=%d%d%d%d "
                      "tok=%d len=%d lit=%d dist=%d ib=%s lanes=%s" %
                      (nb, ds, bo, fo, flags, modes[0], modes[1], modes[2],
                       modes[3], tok_c, len_c, lit_c, dist_c,
                       str(ib) if ib else "-",
                       str(laneb) if laneb else "-"))
            # distance suffix pass
            new_idx = []
            for ti, tv in enumerate(tok_b):
                if (tv >> 5) & 1:
                    new_idx.append(ti)
            if len(new_idx) > dist_c:
                raise Reject("C14")
            suffixes = []
            if new_idx:
                for sk, ti in enumerate(new_idx):
                    sb = dist_syms[sk] >> 3
                    if sb == 0:
                        suffixes.append(0)
                    else:
                        if lanes is None:
                            raise Reject("suffix-nolanes")
                        suffixes.append(lanes.getbits(sk % 8, sb))
            dists = []
            for sk in range(len(new_idx)):
                sb = dist_syms[sk] >> 3
                low3 = dist_syms[sk] & 7
                dists.append((8 << sb) + low3 + 8 * suffixes[sk] - 7)
            # replay
            if reset_recents:
                recents = [1, 1, 1, 1]
            out0 = len(out)
            bend_out = out0 + ds
            lit_cur = 0
            len_cur = 0
            new_used = 0
            if out0 == 0 and not no_firstbyte:
                if lit_c == 0:
                    raise Reject("S4.1.b")
                out.append(lit_b[0])
                lit_cur = 1
            ti = 0
            while len(out) < bend_out and ti < tok_c:
                tv = tok_b[ti]
                ls = tv >> 6
                newf = (tv >> 5) & 1
                if newf:
                    lshort = tv & 0x1F
                    lim = 31
                    rep = -1
                else:
                    rep = (tv >> 3) & 3
                    lshort = tv & 7
                    lim = 7
                if ls != 3:
                    lit_run = ls
                else:
                    if len_cur >= len_c:
                        raise Reject("C16")
                    e0 = len_b[len_cur]
                    len_cur += 1
                    if e0 == 255:
                        if len_cur + 4 > len_c:
                            raise Reject("C16")
                        e0 = struct.unpack_from("<I", len_b, len_cur)[0]
                        len_cur += 4
                    lit_run = 3 + e0
                if lshort != lim:
                    mcode = lshort
                else:
                    if len_cur >= len_c:
                        raise Reject("C16")
                    e0 = len_b[len_cur]
                    len_cur += 1
                    if e0 == 255:
                        if len_cur + 4 > len_c:
                            raise Reject("C16")
                        e0 = struct.unpack_from("<I", len_b, len_cur)[0]
                        len_cur += 4
                    mcode = lim + e0
                mlen = mcode + 2
                if lit_cur + lit_run > lit_c:
                    raise Reject("C15")
                # copies clamp at block end (terminator len2 pad overhang);
                # cursors advance by FULL amounts (C18/C20 still exact).
                room = bend_out - len(out)
                lc = lit_run if lit_run < room else room
                if lc < 0:
                    lc = 0
                out += lit_b[lit_cur:lit_cur + lc]
                lit_cur += lit_run
                if newf:
                    if new_used >= dist_c:
                        raise Reject("C14")
                    d = dists[new_used]
                    new_used += 1
                    sel = 4
                else:
                    d = recents[rep]
                    sel = rep
                if d == 0 or d > len(out):
                    raise Reject("C13")
                for jj in range(min(sel, 3), 0, -1):
                    recents[jj] = recents[jj - 1]
                recents[0] = d
                room = bend_out - len(out)
                mc = mlen if mlen < room else room
                if mc < 0:
                    mc = 0
                base = len(out) - d
                # exact forward-overlap copy, vectorized: pattern repeats
                pat = bytes(out[base:base + d])
                out += (pat * ((mc + d - 1) // d))[:mc]
                tokrows.append((nb, ti, tv, lit_run, newf, rep, lshort,
                                mlen, d))
                ti += 1
                if len(out) > bend_out:
                    raise Reject("overrun")
                if len(out) == bend_out and ti < tok_c:
                    raise Reject("C21")
            if len(out) != bend_out:
                raise Reject("C17")
            if lit_cur != lit_c:
                raise Reject("C18")
            if new_used != dist_c:
                raise Reject("C19")
            if len_cur != len_c:
                raise Reject("C20")
            lv = tok_b[tok_c - 1]
            ln = (lv >> 5) & 1
            lasttoks.append((nb, lv, ln, (lv >> 3) & 3 if not ln else -1,
                             tokrows[-1][7] if tokrows and
                             tokrows[-1][0] == nb else -1))
            nb += 1
            pos = bend
    except Reject as r:
        print("REJECT %s" % r)
        try:
            print("PART nb=%d ti=%s out=%d bend=%s litcur=%s lencur=%s "
                  "newused=%s" % (nb, ti, len(out), bend_out, lit_cur,
                                  len_cur, new_used))
            for r in tokrows[-6:]:
                print("PTAIL b=%d i=%d tok=%02x lit=%d new=%d rep=%d "
                      "short=%d mlen=%d dist=%d" % r)
            escs = []
            for ei, ev in enumerate(tok_b):
                ls3 = (ev >> 6) == 3
                nf = (ev >> 5) & 1
                lm = 31 if nf else 7
                ms = (ev & 0x1F) if nf else (ev & 7)
                if ls3 or ms == lm:
                    escs.append((ei, ev, ls3, ms == lm))
            print("LENB %s ESCS %s" % (len_b.hex(" "), escs))
            lcp = 0
            for a, b in zip(bytes(out), exp):
                if a != b:
                    break
                lcp += 1
            print("LCP %d/%d" % (lcp, len(exp)))
        except Exception:
            pass
        print("CHK mok-r 1 0")
        return 0
    if pos >= n or enc[pos] != 0xFF or pos != n - 1:
        print("REJECT framing")
        print("CHK mok-r 1 0")
        return 0
    mok = 1 if bytes(out) == exp else 0
    print("SUM nblocks=%d out=%d exp=%d mok-r=%d huff=%d toks=%d fails=%d" %
          (nb, len(out), len(exp), mok, len(huff_infos), len(tokrows),
           len(fails)))
    for f in fails:
        print("FAIL %s" % f)
    for h in huff_infos:
        print("HUFF b=%d sub=%d count=%d meta_max=%d groups=%d maxlen=%d" %
              (h["b"], h["sub"], h["count"], h["meta_max"], h["groups"],
               h["maxlen"]))
    for lt in lasttoks:
        print("LAST b=%d tok=%02x new=%d rep=%d mlen=%d" % lt)
    if tokrows and not quiet:
        show = tokrows if len(tokrows) <= 40 else tokrows[:10] + tokrows[-10:]
        for r in show:
            print("TOK b=%d i=%d tok=%02x lit=%d new=%d rep=%d short=%d "
                  "mlen=%d dist=%d" % r)
        if len(tokrows) > 40:
            print("TOK ... (%d rows total)" % len(tokrows))
    if tokout:
        with open(tokout, "w") as f:
            for r in tokrows:
                f.write("%d %d %02x %d %d %d %d %d %d\n" % r)
    for (nm, pr, me, ok) in chks:
        print("CHK %s %s %s" % (nm, pr, me))
    print("CHK mok-r 1 %d" % mok)


if __name__ == "__main__":
    main()