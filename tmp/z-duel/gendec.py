#!/usr/bin/env python3
"""G1: GEN COMP decoder for oracle bytes. Extracts streams/tables/pads.

Layout (decoder-pinned): fetch order lit,tok,len,dist.
RAW/REPEAT from body [9,bo). HUF: per substream from lane0@continued:
11x3b meta + 32b bitmap, used vals round-robin j%8, count data round-robin j%8.
Suffix: slot i -> lane i%8, sb bits LSB-first, continued bitpos.
"""
import struct
import sys


def parse_index(bs):
    ib = bs[-1] >> 3
    assert 1 <= ib <= 23, ib
    isize = max(4, (7 * ib + 12) >> 3)
    assert isize < len(bs), (isize, len(bs))
    payload = len(bs) - isize
    idx = bs[payload:]
    fields = []
    for f in range(7):
        v = 0
        for b in range(ib):
            bi = f * ib + b
            v |= ((idx[bi >> 3] >> (bi & 7)) & 1) << b
        fields.append(v)
    starts, acc = [], 0
    for f in fields:
        starts.append(acc)
        acc += f
    assert acc <= payload, (acc, payload)
    starts.append(acc)
    lens = fields + [payload - acc]
    assert sum(lens) == payload
    return lens, starts, payload, isize, ib


class Lane:
    def __init__(self, data):
        self.d = data
        self.pos = 0  # bitpos

    def cap(self):
        return len(self.d) * 8

    def read(self, n):
        assert self.pos + n <= self.cap(), (self.pos, n, self.cap())
        v = 0
        for b in range(n):
            p = self.pos + b
            v |= ((self.d[p >> 3] >> (p & 7)) & 1) << b
        self.pos += n
        return v

    def pads(self):
        """(databits, padbits_value, m, k) for last byte."""
        m = self.pos & 7
        total = self.cap()
        assert self.pos <= total
        if self.pos == total:
            return self.pos, 0, 0, 0
        assert total - self.pos < 8, (total, self.pos)
        k = (8 - m) & 7
        last = self.d[-1]
        pad = (last >> m) & ((1 << k) - 1) if k else 0
        return self.pos, pad, m, k


def canon_table(lens, maxlen):
    tab = {}
    code = 0
    for ln in range(1, maxlen + 1):
        for s, l in enumerate(lens):
            if l != ln:
                continue
            rev = 0
            for k in range(ln):
                rev |= ((code >> k) & 1) << (ln - 1 - k)
            tab[(rev, ln)] = s
            code += 1
        code <<= 1
    return tab


def decode_sym(lane, tab, maxlen):
    v = 0
    for ln in range(1, maxlen + 1):
        v |= lane.read(1) << (ln - 1)
        if (v, ln) in tab:
            return tab[(v, ln)]
    raise AssertionError("no sym")


def decode_block(b):
    """Decode single COMP block. Returns dict or raises."""
    assert b[0] == 1
    ds, bo, fo = struct.unpack_from("<IHH", b, 1)
    assert fo + 11 == len(b), (fo, len(b))
    modes, tokc, lenc, litc, distc = struct.unpack_from("<HHHHH", b, fo)
    assert b[fo + 10] == 0xFF
    m = {"lit": modes & 7, "tok": (modes >> 3) & 7,
         "len": (modes >> 6) & 7, "dist": (modes >> 9) & 7}
    counts = {"lit": litc, "tok": tokc, "len": lenc, "dist": distc}
    body = b[9:bo]
    off = 0
    streams = {}
    order = ["lit", "tok", "len", "dist"]
    for s in order:
        n = counts[s]
        if m[s] == 2:
            streams[s] = None
            continue
        if m[s] == 0:
            streams[s] = bytes(body[off:off + n])
            assert len(streams[s]) == n
            off += n
        elif m[s] == 1:
            assert n > 0
            streams[s] = bytes([body[off]]) * n
            off += 1
        else:
            raise AssertionError(f"bad mode {m[s]}")
    tables = {}
    lanes = None
    if fo > bo:
        lanes, starts, payload, isize, ib = parse_index(b[bo:fo])
        lanebytes = b[bo:bo + payload]
        L = [Lane(lanebytes[starts[i]:starts[i] + lanes[i]]) for i in range(8)]
        for s in order:
            if m[s] != 2:
                continue
            n = counts[s]
            assert n > 0
            mlens = [L[0].read(3) for _ in range(11)]
            assert max(mlens) <= 5
            bm = L[0].read(32)
            assert bm != 0
            used = 8 * bin(bm).count("1")
            mtab = canon_table(mlens, 5)
            vals = [decode_sym(L[i % 8], mtab, 5) for i in range(used)]
            assert max(vals) <= 10
            main = [0] * 256
            p = 0
            for g in range(32):
                if (bm >> g) & 1:
                    for k in range(8):
                        main[8 * g + k] = vals[p]
                        p += 1
            stab = canon_table(main, 10)
            data = bytes(decode_sym(L[i % 8], stab, 10) for i in range(n))
            streams[s] = data
            tables[s] = {"mlens": mlens, "bitmap": bm, "used": used,
                         "vals": vals, "lens": main}
        # suffix consumption (dist order): need dsym stream
        if distc:
            dsym = streams["dist"]
            assert dsym is not None and len(dsym) == distc
            for i, d in enumerate(dsym):
                sb = d >> 3
                if sb:
                    L[i % 8].read(sb)
        padinfo = [L[i].pads() for i in range(8)]
    else:
        padinfo = None
        payload, isize, ib = 0, 0, 0
    return {"ds": ds, "bo": bo, "fo": fo, "modes": m, "counts": counts,
            "streams": streams, "tables": tables, "lanes": lanes,
            "padinfo": padinfo, "payload": payload, "isize": isize, "ib": ib,
            "body_off": off, "body_len": len(body)}


if __name__ == "__main__":
    for path in sys.argv[1:]:
        b = open(path, "rb").read()
        try:
            r = decode_block(b)
        except AssertionError as e:
            print(f"{path}: DECODE-FAIL {e}")
            continue
        print(f"{path}: ds={r['ds']} bo={r['bo']} fo={r['fo']} modes={r['modes']} counts={r['counts']} lanes={r['lanes']}")
        for s, t in r["tables"].items():
            print(f"  {s}: used={t['used']} mlens={t['mlens']} nzmain={sum(1 for x in t['lens'] if x)}")
        if r["padinfo"]:
            for i, (pos, pad, m, k) in enumerate(r["padinfo"]):
                print(f"  lane{i}: bits={pos} pad=0x{pad:x} m={m} k={k}")
