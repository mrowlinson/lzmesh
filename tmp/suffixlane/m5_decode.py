#!/usr/bin/env python3
"""M5: HUFFMAN distance (+tokens,+lengths) decode. Implements S3.7/S3.8/S3.5/S3.6
as hypotheses; verifies by exact replay + exact lane accounting.
Model flags discriminate restart-vs-continue and separate-vs-interleaved.
"""
import sys

D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/suffixlane"
sys.path.insert(0, D)
from parse import walk_stream, parse_footer, parse_lanes, byte_region_split
from replay_raw import LaneReader
from craft_multi import craft, encode


def reverse_bits(c, L):
    r = 0
    for k in range(L):
        r |= ((c >> k) & 1) << (L - 1 - k)
    return r


def build_canonical(lengths):
    """lengths[sym] -> (perlen dict {L:{revcode:sym}}, maxlen). Kraft-checked."""
    maxl = max(lengths)
    assert 1 <= maxl <= 10, f"maxlen {maxl}"
    kraft = sum(1 << (10 - L) for L in lengths if L)
    assert kraft == 1024, f"kraft {kraft}"
    cnt = [0] * 11
    for L in lengths:
        if L:
            cnt[L] += 1
    code = 0
    first = {}
    for ln in range(1, maxl + 1):
        code = (code + cnt[ln - 1]) << 1
        first[ln] = code
    nxt = dict(first)
    perlen = {}
    for sym, L in enumerate(lengths):
        if L:
            c = nxt[L]
            nxt[L] += 1
            perlen.setdefault(L, {})[reverse_bits(c, L)] = sym
    return perlen, maxl


def decode_one(lane, perlen, maxl):
    rev = 0
    for L in range(1, maxl + 1):
        rev |= lane.read(1) << (L - 1)
        hit = perlen.get(L, {}).get(rev)
        if hit is not None:
            return hit, L
    raise AssertionError("no Huffman match (desync)")


class Model:
    def __init__(self, lanes, restart=True, interleave=False):
        self.lanes = lanes
        self.restart = restart
        self.interleave = interleave
        self.pos = 0  # global round-robin position (continue mode)
        self.trace = []  # (stream, idx, lane, nbits)

    def lane_for(self, i):
        return (i % 8) if self.restart else (self.pos % 8)

    def decode_run(self, stream, perlen, maxl, n):
        out = []
        for i in range(n):
            ln = self.lane_for(i)
            s, L = decode_one(self.lanes[ln], perlen, maxl)
            self.trace.append((stream, i, ln, L))
            out.append(s)
            self.pos += 1
        return out

    def decode_header(self, stream):
        l0 = self.lanes[0]
        meta = [l0.read(3) for _ in range(11)]
        for v in meta:
            self.trace.append((stream + ":meta", 0, 0, 3))
        gb = l0.read(32)
        self.trace.append((stream + ":gbm", 0, 0, 32))
        assert gb != 0, "group_bitmap zero"
        mper, mmax = build_canonical(meta)
        used = 8 * bin(gb).count("1")
        vals = self.decode_run(stream + ":lens", mper, mmax, used)
        lengths = [0] * 256
        k = 0
        for g in range(32):
            if (gb >> g) & 1:
                for t in range(8):
                    lengths[8 * g + t] = vals[k]
                    k += 1
        return build_canonical(lengths)

    def batch_check(self, stream, n, batch):
        """Necessity check for S3.5 batch discipline: per-lane bits per batch <= 57."""
        worst = 0
        for b0 in range(0, n, batch):
            per = [0] * 8
            for (st, i, ln, L) in [t for t in self.trace if t[0] == stream]:
                if b0 <= i < b0 + batch:
                    per[ln] += L
            worst = max(worst, max(per))
        return worst


def decode_block(enc, blk, restart=True, interleave=False):
    f = parse_footer(enc, blk)
    br = byte_region_split(enc, blk, f)
    Ln = parse_lanes(enc, blk)
    base = blk["pos"] + blk["bso"]
    lanes = []
    if Ln.get("empty"):
        assert all(f[k] != 2 for k in ("mode_lit", "mode_tok", "mode_len", "mode_dist")), "HUFFMAN+empty"
        lanes = [LaneReader(b"")] * 8
    else:
        for j in range(8):
            s = Ln["lane_starts"][j]
            ln = Ln["lane_lens"][j]
            lanes.append(LaneReader(enc[base + s: base + s + ln]))
    m = Model(lanes, restart, interleave)
    syms = {}
    order = (("lit", "mode_lit", "literal_count"), ("tok", "mode_tok", "token_count"),
             ("len", "mode_len", "length_count"), ("dist", "mode_dist", "distance_count"))
    dist_perlen = None
    for nm, mk, ck in order:
        md, c = f[mk], f[ck]
        if md != 2:
            v = br[nm]
            syms[nm] = bytes([v[0]]) * c if md == 1 else bytes(v)
            continue
        perlen, maxl = m.decode_header(nm)
        if nm == "dist":
            dist_perlen, dist_maxl = perlen, maxl
            if interleave:
                continue  # symbols decoded jointly below
        syms[nm] = bytes(m.decode_run(nm, perlen, maxl, c))
    # suffix pass
    dists = []
    if interleave:
        dsyms = []
        for j in range(f["distance_count"]):
            ln = m.lane_for(j)
            sym, L = decode_one(m.lanes[ln], dist_perlen, dist_maxl)
            m.trace.append(("dist", j, ln, L))
            dsyms.append(sym)
            sb, low3 = sym >> 3, sym & 7
            suf = m.lanes[ln].read(sb) if sb else 0
            m.trace.append(("suf", j, ln, sb))
            dists.append((8 << sb) + low3 + 8 * suf - 7)
            m.pos += 1
        syms["dist"] = bytes(dsyms)
    else:
        for i, s in enumerate(syms["dist"]):
            ln = (i % 8) if restart else (m.pos % 8)
            sb, low3 = s >> 3, s & 7
            suf = lanes[ln].read(sb) if sb else 0
            m.trace.append(("suf", i, ln, sb))
            dists.append((8 << sb) + low3 + 8 * suf - 7)
            m.pos += 1
    # accounting: predicted bytes vs observed
    acct = []
    for j in range(8):
        bits = lanes[j].pos
        pred = (bits + 7) // 8 if bits else 0
        obs = 0 if Ln.get("empty") else Ln["lane_lens"][j]
        acct.append((bits, pred, obs, pred == obs))
    return {"footer": f, "syms": syms, "dists": dists, "acct": acct,
            "lanes": Ln, "model": m}


def replay_with(syms_blk, dists_blk, enc_path, want_path):
    """Replay using decoded streams for comp blocks (single-block streams here)."""
    enc = open(enc_path, "rb").read()
    want = open(want_path, "rb").read()
    blocks, end = walk_stream(enc)
    assert end == len(enc) - 1
    out = bytearray()
    recent = [1, 1, 1, 1]
    for bi, blk in enumerate(blocks):
        if blk["kind"] == "raw":
            out.extend(enc[blk["pos"] + 5: blk["pos"] + 5 + blk["decoded"]])
            continue
        S = syms_blk[bi]
        dists = dists_blk[bi]
        lits, toks, lens = S["lit"], S["tok"], S["len"]
        litcur = lencur = dc = 0
        start = len(out)
        if len(out) == 0:
            out.append(lits[0]); litcur = 1
        for t in toks:
            lit_short = t >> 6
            new_dist = (t >> 5) & 1
            if new_dist:
                len_short, limit = t & 31, 31
            else:
                rep, len_short, limit = (t >> 3) & 3, t & 7, 7
            if lit_short != 3:
                run = lit_short
            else:
                e = lens[lencur]; lencur += 1
                if e == 255:
                    import struct
                    e = struct.unpack_from("<I", lens, lencur)[0]; lencur += 4
                run = 3 + e
            room = blk["decoded"] - (len(out) - start)
            out.extend(lits[litcur:litcur + min(run, max(room, 0))]); litcur += run
            if len_short != limit:
                code = len_short
            else:
                e = lens[lencur]; lencur += 1
                if e == 255:
                    import struct
                    e = struct.unpack_from("<I", lens, lencur)[0]; lencur += 4
                code = limit + e
            mlen = code + 2
            if new_dist:
                dd = dists[dc]; dc += 1; sel = 4
            else:
                dd = recent[rep]; sel = rep
            assert 1 <= dd <= len(out), f"C13 d={dd}"
            room = blk["decoded"] - (len(out) - start)
            for k in range(min(mlen, max(room, 0))):
                out.append(out[len(out) - dd])
            for j in range(min(sel, 3), 0, -1):
                recent[j] = recent[j - 1]
            recent[0] = dd
        assert len(out) - start == blk["decoded"]
        assert litcur == len(lits) and dc == len(dists) and lencur == len(lens)
    return bytes(out) == want


def craft_m5():
    import random as _r
    B = 31000
    ll = [40 + ((j * 13) % 41) for j in range(42)]
    P0 = [B + sum(ll[:j]) for j in range(42)]
    cyc = [0, 1, 2, 3, 4]  # low3 cycle -> 5 distinct sb=8 symbols
    for attempt in range(200):
        rng = _r.Random(5000 + attempt)
        dl = []
        for j in range(42):
            lo = max(2041, P0[j] - B + 64)
            cands = [dd for dd in range(lo, 4090)
                     if ((dd + 7) & 7) == cyc[j % 5] and (dd + 7).bit_length() - 1 - 3 == 8
                     and dd > ll[j]]
            dl.append(rng.choice(cands))
        data, P, hz = craft(dl, ll, seed=9000 + attempt, B=B)
        if not hz:
            return data, dl, 9000 + attempt, hz
    raise AssertionError("no clean seed")


if __name__ == "__main__":
    data, dl, seed, hz = craft_m5()
    print(f"M5 seed={seed} hazards:", hz or "none")
    enc, line = encode(data, "m5")
    print(" ", line)
    blocks, end = walk_stream(enc)
    for i, blk in enumerate(blocks):
        if blk["kind"] == "comp":
            f = parse_footer(enc, blk)
            print(f"blk{i} tok={f['token_count']} dc={f['distance_count']} "
                  f"modes={f['mode_lit']}/{f['mode_tok']}/{f['mode_len']}/{f['mode_dist']} "
                  f"lit={f['literal_count']} lc={f['length_count']}")
    # restart + separate (spec model)
    try:
        S, Dd = {}, {}
        for i, blk in enumerate(blocks):
            if blk["kind"] == "comp":
                r = decode_block(enc, blk, restart=True, interleave=False)
                S[i], Dd[i] = r["syms"], r["dists"]
                print(f"blk{i} acct(bits,pred,obs,ok)={r['acct']}")
                print(f"blk{i} dists={Dd[i]}")
                print(f"blk{i} planted={dl}")
                print(f"blk{i} batchworst tok={r['model'].batch_check('tok', f['token_count'], 40)} "
                      f"len={r['model'].batch_check('len', f['length_count'], 40)} "
                      f"dist={r['model'].batch_check('dist', f['distance_count'], 40)} "
                      f"suf={r['model'].batch_check('suf', f['distance_count'], 16)}")
        ok = replay_with(S, Dd, f"{D}/md_out_m5.lzmesh", f"{D}/md_in_m5.bin")
        print("RESTART+SEPARATE replay:", "PASS" if ok else "FAIL")
    except AssertionError as e:
        print("RESTART+SEPARATE failed:", e)
