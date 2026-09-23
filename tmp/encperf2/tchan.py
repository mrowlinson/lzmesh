#!/usr/bin/env python3
"""tchan.py — own token-channel dump for ALL-RAW/REPEAT blocks (S3 grammar, allowed 02 window).
Usage: tchan.py <encoded.bin> [expected_input.bin]
Parses container; per compressed block extracts substream payloads (RAW/REPEAT exact;
HUFFMAN reported as opaque with count); decodes tokens (S3.9) + escapes (S3.10) +
distances incl. lane suffix bits (S3.11, sequential lane reader); replays (S4.1 first-byte
rule + S4.4 overlap copy) and verifies replay length == ds and full consumption (C18-C20).
If expected_input given, verifies replay bytes == expected slice (PROOF of decode).
Limits: blocks with any HUFFMAN symbol substream -> counts + raw payloads only (no Huffman decode);
suffix values then omitted (lane start unknown). ALL-RAW/REPEAT blocks -> full token table.
Exit 0 all blocks verified; 1 any mismatch; 2 usage.
"""
import struct, sys

def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def u32(b, o): return struct.unpack_from('<I', b, o)[0]

def parse_blocks(b):
    pos, n, out = 0, len(b), []
    while True:
        tag = b[pos]
        if tag == 0xFF:
            return out, (pos == n - 1)
        if tag == 0x00:
            ds = u32(b, pos + 1)
            out.append({"tag": 0, "pos": pos, "bl": 5 + ds, "ds": ds})
            pos += 5 + ds
        elif tag == 0x01:
            ds, bo, fo = u32(b, pos + 1), u16(b, pos + 5), u16(b, pos + 7)
            flags, tok, lenc, litc, disc = struct.unpack_from('<HHHHH', b, pos + fo)
            out.append({"tag": 1, "pos": pos, "bl": fo + 10, "ds": ds, "bo": bo, "fo": fo,
                        "flags": flags, "tok": tok, "lenc": lenc, "litc": litc, "disc": disc})
            pos += fo + 10
        else:
            return out, False

def lane_starts(region):
    """Return (lane_byte_offsets[8], payload_size) or (None, 0) if empty region."""
    r = len(region)
    if r == 0: return [0]*8, 0
    ib = region[-1] >> 3
    if not (1 <= ib <= 23): return None, r
    idx_size = max(4, (7 * ib + 12) // 8)
    if idx_size >= r: return None, r
    pay = r - idx_size
    lens = []
    for i in range(7):
        bitpos = i * ib
        bytepos = pay + bitpos // 8
        v = struct.unpack_from('<I', bytes(region[bytepos:bytepos+4].ljust(4, b'\0')))[0]
        lens.append((v >> (bitpos % 8)) & ((1 << ib) - 1))
    lens.append(pay - sum(lens))
    offs = [0]*8
    for i in range(1, 8): offs[i] = offs[i-1] + lens[i-1]
    return offs, pay

class LaneBits:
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

def decode_block(b, blk, stream_off):
    """Returns dict with payloads, tokens table, replay bytes, verify flags."""
    base = blk["pos"]; ds = blk["ds"]
    bo, fo = blk["bo"], blk["fo"]
    flags = blk["flags"]
    modes = [(flags >> s) & 7 for s in (0, 3, 6, 9)]
    counts = [blk["litc"], blk["tok"], blk["lenc"], blk["disc"]]
    names = ["lit", "tok", "len", "dis"]
    br = b[base+9:base+bo]
    region = bytearray(b[base+bo:base+fo])
    cur = 0
    pay, opaque = {}, []
    for ni, (nm, md, cnt) in enumerate(zip(names, modes, counts)):
        if md == 0:  # RAW
            pay[nm] = bytes(br[cur:cur+cnt]); cur += cnt
        elif md == 1:  # REPEAT
            v = br[cur:cur+1] if cnt else b""
            if cnt: cur += 1
            pay[nm] = bytes(v) * cnt if cnt else b""
        else:  # HUFFMAN or reserved
            pay[nm] = None; opaque.append(nm)
    res = {"modes": modes, "counts": counts, "pay": pay, "opaque": opaque,
           "br_used": cur, "br_len": len(br)}
    if opaque:
        return res
    # token decode
    toks, lits, lens, dissyms = pay["tok"], pay["lit"], pay["len"], pay["dis"]
    lcur, dcur = 0, 0
    # length cursor shared for lit-run and match-len escapes, in token order
    lz = 0
    def dec_len(short, esc):
        nonlocal lz
        if short != esc: return short
        e = lens[lz]; lz += 1
        if e == 255:
            e = struct.unpack_from('<I', lens, lz)[0]; lz += 4
        return esc + e
    # distance suffixes: lanes start at 0 (no prior lane use in all-RAW/REP block)
    offs, _ = lane_starts(region)
    lb = LaneBits(region, offs) if offs else None
    # first pass: decode token fields (need escapes in order); distances need suffix in order
    rows = []
    for ti, t in enumerate(toks):
        lit_short = t >> 6; nd = (t >> 5) & 1
        if nd: len_short, lim, rep = t & 31, 31, None
        else: rep, len_short, lim = (t >> 3) & 3, t & 7, 7
        lr = dec_len(lit_short, 3)
        mc = dec_len(len_short, lim)
        ml = mc + 2
        rows.append({"i": ti, "tok": t, "lr": lr, "nd": nd, "rep": rep, "mc": mc, "ml": ml})
    # distance symbols in order, one per nd token; suffix read in same order lane i%8
    di = 0
    for r in rows:
        if r["nd"]:
            s = dissyms[dcur]; dcur += 1
            sb, low3 = s >> 3, s & 7
            suf = lb.read(di % 8, sb) if (lb and sb) else 0
            r["dis"] = (8 << sb) + low3 + 8 * suf - 7
            r["dsym"] = s; r["sb"] = sb; r["suf"] = suf
            di += 1
    res["rows"] = rows
    res["len_used"] = lz; res["dis_used"] = dcur
    # replay
    out = bytearray()
    if stream_off == 0:
        if not lits: res["replay_err"] = "first-byte-rule-no-lits"; return res
        out.append(lits[0]); lcur = 1
    recent = res.get("recent_in", [1, 1, 1, 1])
    recent = list(recent)
    for r in rows:
        out += lits[lcur:lcur + r["lr"]]; lcur += r["lr"]
        if r["nd"]:
            d = r["dis"]
            for j in range(min(4 - 1, 3), 0, -1): pass
            recent = [d] + recent[:3]
        else:
            d = recent[r["rep"]]
            sel = r["rep"]
            for j in range(min(sel, 3), 0, -1): recent[j] = recent[j-1]
            recent[0] = d
        r["dused"] = d
        src = len(out) - d
        for k in range(r["ml"]):
            out.append(out[src + k])
    res["replay"] = bytes(out)
    res["lit_used"] = lcur
    res["recent_out"] = recent
    res["ok_len"] = (len(out) == ds)
    res["ok_lit"] = (lcur == len(lits))
    res["ok_dis"] = (dcur == len(dissyms))
    res["ok_len_cur"] = (lz == len(lens))
    return res

def main():
    if len(sys.argv) < 2:
        print(__doc__); return 2
    enc = open(sys.argv[1], "rb").read()
    exp = open(sys.argv[2], "rb").read() if len(sys.argv) > 2 else None
    blocks, term_ok = parse_blocks(enc)
    print(f"blocks={len(blocks)} term_ok={term_ok}")
    if not term_ok: return 1
    rc, off, recent = 0, 0, [1, 1, 1, 1]
    for bi, blk in enumerate(blocks):
        if blk["tag"] == 0:
            print(f"blk{bi} RAW ds={blk['ds']}")
            if exp:
                seg = enc[blk["pos"]+5:blk["pos"]+5+blk["ds"]]
                ok = seg == exp[off:off+blk["ds"]]
                print(f"  bytes_match={ok}")
                if not ok: rc = 1
            off += blk["ds"]; continue
        r = decode_block(enc, blk, off)
        r["recent_in"] = recent
        # re-run replay with incoming recent (decode_block used default; fix by re-decoding)
        # NOTE: decode_block replays with recent [1,1,1,1]; for blk>0 re-decode needed.
        # Simple: monkey-patch by re-calling with injected recent via res hack:
        # (recompute replay only — payloads unchanged)
        if off > 0 or recent != [1, 1, 1, 1]:
            r2 = decode_block(enc, blk, 0 if False else off)
            # redo replay with correct recent:
            lits = r["pay"]["lit"]; rows = r["rows"]
            out = bytearray(); lcur = 0
            if off == 0 and lits: out.append(lits[0]); lcur = 1
            rec = list(recent)
            for row in rows:
                out += lits[lcur:lcur + row["lr"]]; lcur += row["lr"]
                if row["nd"]:
                    d = row["dis"]; rec = [d] + rec[:3]
                else:
                    d = rec[row["rep"]]; sel = row["rep"]
                    for j in range(min(sel, 3), 0, -1): rec[j] = rec[j-1]
                    rec[0] = d
                row["dused"] = d
                src = len(out) - d
                for k in range(row["ml"]): out.append(out[src + k])
            r["replay"] = bytes(out); r["lit_used"] = lcur; r["recent_out"] = rec
            r["ok_len"] = (len(out) == blk["ds"]); r["ok_lit"] = (lcur == len(lits))
        mn = lambda v: "RAW" if v == 0 else ("REP" if v == 1 else ("HUF" if v == 2 else f"R{v}"))
        print(f"blk{bi} C ds={blk['ds']} bl={blk['bl']} modes={'/'.join(mn(v) for v in r['modes'])} "
              f"tok={blk['tok']} len={blk['lenc']} lit={blk['litc']} dis={blk['disc']} opaque={r['opaque']}")
        if r["opaque"]:
            print("  (huffman-present: counts only)")
            off += blk["ds"]; recent = [1, 1, 1, 1]; continue
        print(f"  br_used={r['br_used']}/{r['br_len']} len_used={r['len_used']}/{len(r['pay']['len'])} "
              f"dis_used={r['dis_used']}/{len(r['pay']['dis'])} lit_used={r.get('lit_used')}/{len(r['pay']['lit'])} "
              f"ok_len={r['ok_len']} ok_lit={r['ok_lit']} ok_dis={r['ok_dis']} ok_lencur={r['ok_len_cur']}")
        if exp is not None:
            ok = r["replay"] == exp[off:off+blk["ds"]]
            print(f"  replay_bytes_match={ok} (replay {len(r['replay'])}B vs ds {blk['ds']})")
            if not ok: rc = 1
        if not (r["ok_len"] and r["ok_lit"] and r["ok_dis"] and r["ok_len_cur"]): rc = 1
        for row in r["rows"]:
            if row["nd"]:
                print(f"    t{row['i']}: tok={row['tok']:02x} litrun={row['lr']} NEWDIS d={row['dused']} "
                      f"(sym={row['dsym']:02x} sb={row['sb']} suf={row['suf']}) matchlen={row['ml']} (code {row['mc']})")
            else:
                print(f"    t{row['i']}: tok={row['tok']:02x} litrun={row['lr']} rep{row['rep']} d={row['dused']} "
                      f"matchlen={row['ml']} (code {row['mc']})")
        recent = r["recent_out"]; off += blk["ds"]
    if exp is not None:
        print(f"total replayed={off} expected={len(exp)} match_all={off==len(exp)}")
        if off != len(exp): rc = 1
    return rc

if __name__ == "__main__":
    sys.exit(main())
