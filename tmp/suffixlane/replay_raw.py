#!/usr/bin/env python3
"""Full replay of all-RAW-symbol streams (M4): token grammar + escapes + suffixes + MTF.
Suffix reader (hypothesis under test): separate pass, suffix i from lane i%8,
LSB-first, sb_i bits each, starting at bit 0 of each lane (nosym streams).
Distance = (8<<sb)+low3+8*suffix-7.
"""
import sys

D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/suffixlane"
sys.path.insert(0, D)
from parse import walk_stream, parse_footer, parse_lanes, byte_region_split


class LaneReader:
    def __init__(self, data):
        self.d = data
        self.pos = 0  # bit offset

    def read(self, n):
        v = 0
        for k in range(n):
            p = self.pos + k
            v |= ((self.d[p // 8] >> (p % 8)) & 1) << k
        self.pos += n
        return v


def replay(enc_path, in_path):
    enc = open(enc_path, "rb").read()
    want = open(in_path, "rb").read()
    blocks, end = walk_stream(enc)
    assert end == len(enc) - 1, "walk inexact"
    out = bytearray()
    recent = [1, 1, 1, 1]
    for bi, blk in enumerate(blocks):
        if blk["kind"] == "raw":
            out.extend(enc[blk["pos"] + 5: blk["pos"] + 5 + blk["decoded"]])
            continue
        f = parse_footer(enc, blk)
        br = byte_region_split(enc, blk, f)
        # expand symbols (RAW/REPEAT only in this script)
        syms = {}
        for nm, mode_k, cnt_k in (("lit", "mode_lit", "literal_count"),
                                  ("tok", "mode_tok", "token_count"),
                                  ("len", "mode_len", "length_count"),
                                  ("dist", "mode_dist", "distance_count")):
            m, c = f[mode_k], f[cnt_k]
            assert m != 2, f"blk{bi}.{nm} HUFFMAN — out of scope for this script"
            v = br[nm]
            syms[nm] = bytes([v[0]]) * c if m == 1 else bytes(v)
            assert len(syms[nm]) == c, (nm, len(syms[nm]), c)
        Ln = parse_lanes(enc, blk)
        base = blk["pos"] + blk["bso"]
        lanes = []
        if Ln.get("empty"):
            lanes = [LaneReader(b"")] * 8
        else:
            for j in range(8):
                s = Ln["lane_starts"][j]
                ln = Ln["lane_lens"][j]
                lanes.append(LaneReader(enc[base + s: base + s + ln]))
        # suffix pass: separate, i%8, sb bits LSB-first
        dists = []
        for i, s in enumerate(syms["dist"]):
            sb, low3 = s >> 3, s & 7
            suf = lanes[i % 8].read(sb) if sb else 0
            dd = (8 << sb) + low3 + 8 * suf - 7
            dists.append(dd)
        print(f"blk{bi}: reconstructed dists ({len(dists)}): {dists}")
        # replay tokens
        litcur = 0
        lencur = 0
        dc = 0
        start = len(out)
        lits = syms["lit"]
        if len(out) == 0:  # first-byte rule
            assert len(lits) > 0
            out.append(lits[0])
            litcur = 1
        for t in syms["tok"]:
            lit_short = t >> 6
            new_dist = (t >> 5) & 1
            if new_dist:
                len_short = t & 31
                limit = 31
            else:
                rep = (t >> 3) & 3
                len_short = t & 7
                limit = 7
            # literal run
            if lit_short != 3:
                run = lit_short
            else:
                e = syms["len"][lencur]; lencur += 1
                if e == 255:
                    import struct
                    e = struct.unpack_from("<I", syms["len"], lencur)[0]; lencur += 4
                run = 3 + e
            room = blk["decoded"] - (len(out) - start)
            out.extend(lits[litcur:litcur + min(run, max(room, 0))]); litcur += run
            # match
            if len_short != limit:
                code = len_short
            else:
                e = syms["len"][lencur]; lencur += 1
                if e == 255:
                    import struct
                    e = struct.unpack_from("<I", syms["len"], lencur)[0]; lencur += 4
                code = limit + e
            mlen = code + 2
            if new_dist:
                dd = dists[dc]; dc += 1
                sel = 4
            else:
                dd = recent[rep]
                sel = rep
            assert 1 <= dd <= len(out), f"C13 fail d={dd} written={len(out)}"
            room = blk["decoded"] - (len(out) - start)
            for k in range(min(mlen, max(room, 0))):
                out.append(out[len(out) - dd])
            for j in range(min(sel, 3), 0, -1):
                recent[j] = recent[j - 1]
            recent[0] = dd
        assert len(out) - start == blk["decoded"], (len(out) - start, blk["decoded"])
        assert litcur == len(lits), f"lit {litcur}/{len(lits)}"
        assert dc == len(dists), f"dc {dc}/{len(dists)}"
        assert lencur == len(syms["len"]), f"len {lencur}/{len(syms['len'])}"
        print(f"blk{bi}: replay OK decoded={blk['decoded']} recent={recent}")
    print(f"output {len(out)} bytes, want {len(want)} bytes, EQUAL={bytes(out) == want}")
    return bytes(out) == want


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else f"{D}/md_out_m4.lzmesh"
    b = sys.argv[2] if len(sys.argv) > 2 else f"{D}/md_in_m4.bin"
    ok = replay(a, b)
    print("REPLAY", "PASS" if ok else "FAIL")
