#!/usr/bin/env python3
# u34 throwaway HUF decoder: single-token (tc=1) lit-HUF dc=0 goldens.
# Sources (allow-listed only): Q11-ANSWERS.md bytes + S3.3/S3.7/S3.8 text
# + lzmesh_enc.c layout order (u35_emit deal i%8, canon LSB-first).
# Verifies by: index inversion, Kraft, pack1-length round-trip (via C
# re-encode IDENT check in reenc.c), footer param match.
import re, struct, sys, os

Q11 = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q11/Q11-ANSWERS.md"
OUT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/u34"
WANT = ["h1", "h2", "i1", "i2", "j1", "j3", "k3", "l1"]  # tc=1 clean lit-HUF
# tc>1 but lanes=lit-HUF-only (only m1==2; tok/len stored, dc=0):
# decode LIT SUBSTREAM (litc syms, not input): header/pads/meta/ties.
WANT_LIT = ["h3", "i3", "i4", "j2", "k1", "k2"]


def parse_q11():
    txt = open(Q11).read()
    vecs = {}
    for m in re.finditer(r"### (\w+) tag=(\d+) out=(\d+) n=(\d+) u=(\d+)\n"
                         r"modes=(0x[0-9a-f]+) m=(\d+) tc=(\d+) lc=(\d+) "
                         r"litc=(\d+) dc=(\d+) bo=(\d+) fo=(\d+) ib=(\d+) "
                         r"ds=(\d+) body=(\d+)B\nFULL: ([0-9a-f]+)", txt):
        name = m.group(1)
        if name not in WANT + WANT_LIT:
            continue
        vecs[name] = dict(tag=int(m.group(2)), out=int(m.group(3)),
                          n=int(m.group(4)), u=int(m.group(5)),
                          modes=int(m.group(6), 16), mstate=m.group(7),
                          tc=int(m.group(8)), lc=int(m.group(9)),
                          litc=int(m.group(10)), dc=int(m.group(11)),
                          bo=int(m.group(12)), fo=int(m.group(13)),
                          ib=int(m.group(14)), ds=int(m.group(15)),
                          full=bytes.fromhex(m.group(17)))
    return vecs


def canon_decode_init(lens, maxlen):
    count = [0] * (maxlen + 1)
    for l in lens:
        if l:
            count[l] += 1
    first = [0] * (maxlen + 1)
    code = 0
    for l in range(1, maxlen + 1):
        code = (code + count[l - 1]) << 1
        first[l] = code
    bylen = {}
    for s, l in enumerate(lens):
        if l:
            bylen.setdefault(l, []).append(s)
    return count, first, bylen


class BitLane:
    def __init__(self, data):
        self.d = data
        self.p = 0
        self.nbits = len(data) * 8

    def get(self, n):
        v = 0
        for i in range(n):
            if self.p >= self.nbits:
                raise ValueError("lane overrun")
            b = (self.d[self.p >> 3] >> (self.p & 7)) & 1
            v |= b << i
            self.p += 1
        return v


def dec_sym(lanes, seq, count, first, bylen, maxlen):
    # seq: list of lane idxs cycling (round-robin positions advance per lane)
    c = 0
    for ln in range(1, maxlen + 1):
        lane = seq.pop(0)
        seq.append(lane)
        b = lanes[lane].get(1)
        c = (c << 1) | b
        if c - first[ln] < count[ln] and c >= first[ln]:
            return bylen[ln][c - first[ln]]
    raise ValueError("bad code")


def decode(name, v):
    full = v["full"]
    assert full[0] == 0x01 and v["tag"] == 1
    ds, bo, fo = struct.unpack_from("<IHH", full, 1)
    assert (ds, bo, fo) == (v["ds"], v["bo"], v["fo"]), (ds, bo, fo)
    assert len(full) == v["out"], (len(full), v["out"])
    tok = full[9]
    litonly_pre = (name in WANT_LIT)
    if not litonly_pre:
        assert tok == 0xc0, hex(tok)
        assert bo == 9 + 1 + v["lc"], (bo, v["lc"])
    region = full[bo:fo]
    footer = full[fo:fo + 10]
    assert full[fo + 10] == 0xff
    modes, tc, lc, litc, dc = struct.unpack("<HHHHH", footer)
    assert (modes, tc, lc, litc, dc) == (v["modes"], v["tc"], v["lc"],
                                         v["litc"], v["dc"]), "footer"
    litonly = (name in WANT_LIT)
    if litonly:
        assert dc == 0 and tc > 1
        # stored prefix: tok (REPEAT 1B iff m2==1 else tc) + len lc (m3==0)
        m2 = int(v["mstate"][1])
        tokB = 1 if m2 == 1 else tc
        assert bo == 9 + tokB + lc, (bo, tokB, lc)
        nsyms = litc
    else:
        assert tc == 1 and dc == 0
        assert tok == 0xc0, hex(tok)
        assert bo == 9 + 1 + v["lc"], (bo, v["lc"])
        nsyms = ds
    # index invert (S3.3 + pack1_index_pack order)
    ib = region[-1] >> 3
    assert ib == v["ib"], (ib, v["ib"])
    size = max(4, (7 * ib + 12) >> 3)
    idx = region[len(region) - size:]
    assert (idx[-1] >> 3) == ib
    # last byte top5 = ib check vs pack
    lanes_len = []
    bit = 0
    raw = int.from_bytes(idx, "little")
    for f in range(7):
        lanes_len.append((raw >> bit) & ((1 << ib) - 1))
        bit += ib
    topbit = size * 8 - 5
    assert ((raw >> topbit) & 31) == ib
    payload = len(region) - size
    lanes_len.append(payload - sum(lanes_len))
    assert all(x > 0 for x in lanes_len), lanes_len
    # split lanes
    lanes = []
    off = 0
    for L in lanes_len:
        lanes.append(BitLane(region[off:off + L]))
        off += L
    assert off == payload
    # S3.8 header: 11x3b meta + 32b bitmap from lane0
    mlens = [lanes[0].get(3) for _ in range(11)]
    assert max(mlens) <= 7
    bm = lanes[0].get(32)
    assert bm != 0
    pop = bin(bm).count("1")
    used = 8 * pop
    # meta table + used vals round-robin i%8
    mc, mf, mb = canon_decode_init(mlens, 5)
    # kraft check meta: sum 2^(10-2l)? use 1024 units (S3.8 Kraft 1024)
    ks = sum(1 << (10 - 2 * l) for l in mlens if l)
    vals = []
    seq = list(range(8))
    # val[i] from lane (i&7): seq cycles 0..7 in order
    for i in range(used):
        exp = i & 7
        assert seq[0] == exp
        # dec_sym consumes one lane per BIT; need per-val lane schedule:
        # val i entirely from lane i&7 (u35_put: start[i&7] whole code)
        lane = seq[0]
        c = 0
        for ln in range(1, 6):
            b = lanes[lane].get(1)
            c = (c << 1) | b
            if c >= mf[ln] and c - mf[ln] < mc[ln]:
                vals.append(mb[ln][c - mf[ln]])
                break
        else:
            raise ValueError("bad meta code")
        seq.append(seq.pop(0))
    # scatter ascending
    lens = [0] * 256
    p = 0
    for g in range(32):
        if (bm >> g) & 1:
            for j in range(8):
                lens[g * 8 + j] = vals[p]
                p += 1
    assert p == used
    km = sum(1 << (10 - l) for l in lens if l)
    # main syms: ds symbols round-robin continuing
    cc, cf, cb = canon_decode_init(lens, 10)
    syms = bytearray()
    for i in range(nsyms):
        lane = seq[0]
        assert lane == (i + used) & 7  # continuity check
        c = 0
        for ln in range(1, 11):
            b = lanes[lane].get(1)
            c = (c << 1) | b
            if c >= cf[ln] and c - cf[ln] < cc[ln]:
                syms.append(cb[ln][c - cf[ln]])
                break
        else:
            raise ValueError("bad main code at sym %d" % i)
        seq.append(seq.pop(0))
    # bit counts + pads
    bitc = [l.p for l in lanes]
    tot = sum(bitc)
    pads = []
    for k in range(8):
        C = bitc[k]
        L = lanes_len[k]
        m = C & 7
        kk = (8 - m) & 7
        fb = lanes[k].d[-1]
        data = fb & ((1 << m) - 1) if m else 0
        pad = (fb >> m) & ((1 << kk) - 1) if kk else 0
        # P field per S5.6 final=data|(P<<m): P = fb>>m (kk bits)
        pads.append((L, m, kk, fb, pad))
    # freq
    freq = [0] * 256
    for s in syms:
        freq[s] += 1
    nz = sum(1 for f in freq if f)
    return dict(lanes_len=lanes_len, idxsz=size, mlens=mlens, bm=bm,
                used=used, lens=lens, syms=bytes(syms), bitc=bitc,
                tot=tot, pads=pads, freq=freq, nz=nz, kmeta=ks,
                kmain=km, tok=tok)


def main():
    vecs = parse_q11()
    assert set(vecs) == set(WANT + WANT_LIT), set(vecs)
    for name in WANT + WANT_LIT:
        v = vecs[name]
        try:
            r = decode(name, v)
        except Exception as e:
            print(f"{name}: DECODE-FAIL {e}")
            continue
        tag = "lit" if name in WANT_LIT else "vec"
        open(f"{OUT}/{tag}_{name}.bin", "wb").write(r["syms"])
        open(f"{OUT}/lens_{name}.bin", "wb").write(bytes(r["lens"]))
        open(f"{OUT}/gold_{name}.bin", "wb").write(v["full"])
        nn = v["litc"] if name in WANT_LIT else v["ds"]
        print(f"{name}: n={nn} lanes={r['lanes_len']} "
              f"idx={r['idxsz']} meta={r['mlens']} bm={r['bm']:#x} "
              f"used={r['used']} nz={r['nz']} totbits={r['tot']} "
              f"8n={8 * nn} kept={r['tot'] < 8 * nn} "
              f"kmeta={r['kmeta']} kmain={r['kmain']}")
        print(f"  lens-nz: {sorted(set(x for x in r['lens'] if x))} "
              f"freq-range: {min(f for f in r['freq'] if f)}.."
              f"{max(r['freq'])}")
        print(f"  pads(L,m,k,fb,P): {r['pads']}")


if __name__ == "__main__":
    main()
