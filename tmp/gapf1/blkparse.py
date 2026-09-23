#!/usr/bin/env python3
"""gapf1 block parser. own code from LZMESH docs/02 S2/S3 (READ-ALLOW).
Parses stream: raw/compressed blocks + END. For compressed blocks with
RAW/REPEAT-only modes, fully replays tokens -> (lit_run, match_len, dist, new_dist).
HUFFMAN blocks: header/mode/counts only, tokens=HUFFMAN-SKIP.
Usage: blkparse.py <encfile> ; prints parse lines + JSON to stdout companion.
"""
import struct, sys, json

def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def u32(b, o): return struct.unpack_from('<I', b, o)[0]

def parse_stream(b):
    out = {"len": len(b), "blocks": [], "end_pos": None, "walk_ok": False}
    pos = 0
    n = len(b)
    while pos < n:
        tag = b[pos]
        if tag == 0xFF:
            out["end_pos"] = pos
            out["walk_ok"] = (pos == n - 1)
            break
        elif tag == 0x00:
            if pos + 5 > n: out["error"] = f"raw header overrun @{pos}"; break
            ds = u32(b, pos + 1)
            out["blocks"].append({"type": "raw", "pos": pos, "ds": ds, "total": 5 + ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: out["error"] = f"comp header overrun @{pos}"; break
            ds = u32(b, pos + 1); bo = u16(b, pos + 5); fo = u16(b, pos + 7)
            blk = {"type": "comp", "pos": pos, "ds": ds, "bo": bo, "fo": fo, "total": fo + 10}
            fpos = pos + fo
            if fpos + 10 > n:
                blk["error"] = "footer overrun"; out["blocks"].append(blk); break
            flags = u16(b, fpos); tc = u16(b, fpos+2); lc = u16(b, fpos+4)
            litc = u16(b, fpos+6); dc = u16(b, fpos+8)
            modes = [(flags >> (3*i)) & 7 for i in range(4)]
            blk.update({"flags": flags, "tc": tc, "lc": lc, "litc": litc, "dc": dc,
                        "modes": modes, "mode_names": [["RAW","REPEAT","HUFFMAN"][m] if m < 3 else f"RSV{m}" for m in modes],
                        "reserved": (flags >> 12) & 15,
                        "region": fo - bo})
            # byte region split
            cur = pos + 9; bend = pos + bo
            br = {}
            ok = True
            for si, (cnt, m) in enumerate(zip([litc, tc, lc, dc], modes)):
                key = ["lit", "tok", "len", "dist"][si]
                if m == 0:  # RAW
                    need = cnt
                    br[key] = {"mode": "RAW", "off": cur - pos, "bytes": bytes(b[cur:cur+need]) if cur+need <= n else b""}
                    cur += need
                elif m == 1:  # REPEAT
                    br[key] = {"mode": "REPEAT", "off": cur - pos, "byte": b[cur] if cur < n else None, "count": cnt}
                    cur += 1 if True else 0  # REPEAT consumes 1 byte even if count==0? per S3.2: 1 byte from region; count0+REPEAT unusual
                    # NOTE: if count==0 and REPEAT, encoder wouldn't emit; but be liberal: consume 1 only if count>0
                    if cnt == 0: cur -= 1  # consumed nothing
                elif m == 2:
                    br[key] = {"mode": "HUFFMAN", "count": cnt}
                else:
                    br[key] = {"mode": f"RSV{m}"}; ok = False
            blk["byte_region"] = {k: ({kk: (vv.hex() if isinstance(vv, bytes) else vv) for kk, vv in v.items()}) for k, v in br.items()}
            blk["br_end_off"] = cur - pos
            blk["br_overrun"] = cur > bend
            # replay if TOK/LEN/DIST readable (LIT may be HUFFMAN: contents unneeded,
            # verdicts use token bytes + length_bytes + dist syms + lit_run COUNTS only)
            if all(m in (0, 1) for m in (modes[1], modes[2], modes[3])) and ok and cur <= bend:
                try:
                    dsyms = list(get_stream(br, "dist", dc))
                    if modes[0] == 2 and any(((s >> 3) & 31) > 0 for s in dsyms):
                        blk["replay"] = None
                        blk["replay_note"] = "SUFFIX-UNKNOWN"
                    else:
                        suf = decode_suffixes(b, pos, bo, fo, dsyms)
                        blk["suffixes"] = suf
                        toks = replay(br, tc, lc, litc, dc, ds, suf)
                        blk["replay"] = toks
                except Exception as ex:
                    blk["replay_error"] = f"{type(ex).__name__}: {ex}"
            else:
                blk["replay"] = None
                if any(m == 2 for m in (modes[1], modes[2], modes[3])):
                    blk["replay_note"] = "HUFFMAN-SKIPTOK"
                elif modes[0] == 2:
                    blk["replay_note"] = "UNEXPECTED"
            out["blocks"].append(blk)
            pos += fo + 10
        else:
            out["error"] = f"bad tag 0x{tag:02x} @{pos}"; break
    else:
        out["error"] = "no END"
    return out

def decode_suffixes(enc, base, bo, fo, syms):
    """Decode distance suffix values from lane bitstream. S3.3/S3.5/S3.11.
    syms: list of dist symbol bytes (RAW/REPEAT only). Returns list of suffix ints.
    Lanes start at bit 0 (no HUFFMAN substreams consumed bits in our cells; caller
    guarantees TOK/LEN/DIST-substream-decode consumed 0 lane bits — TRUE only when
    no HUFFMAN among LIT/TOK/LEN/DIST-symbol sections. If LIT=HUFFMAN, lane
    positions are UNKNOWN → raise. Our cells keep LIT RAW/REPEAT (verified)."""
    import struct as _st
    region = bytes(enc[base + bo:base + fo])
    if not syms:
        return []
    if len(region) == 0:
        if any(((s >> 3) & 31) > 0 for s in syms):
            raise ValueError("sb>0 but empty bitstream")
        return [0] * len(syms)
    index_bits = region[-1] >> 3
    if not (1 <= index_bits <= 23):
        raise ValueError(f"index_bits {index_bits} out of range")
    index_size = max(4, (7 * index_bits + 12) // 8)
    if len(region) <= index_size:
        raise ValueError("region <= index")
    payload = region[:len(region) - index_size]
    idx = region[len(region) - index_size:]
    lane_len = []
    for i in range(7):
        bit = i * index_bits
        # load u32le at payload_size + bit//8 within region coords
        o = len(payload) + bit // 8
        u = _st.unpack_from('<I', region, o)[0] if o + 4 <= len(region) else None
        if u is None:
            # emulate partial load (should not happen per S3.3.f)
            u = 0
            for k in range(4):
                if o + k < len(region):
                    u |= region[o + k] << (8 * k)
        lane_len.append((u >> (bit % 8)) & ((1 << index_bits) - 1))
    s = sum(lane_len)
    if s > len(payload):
        raise ValueError("lane starts exceed payload")
    lane_len.append(len(payload) - s)
    offs = [0]
    for L in lane_len[:-1]:
        offs.append(offs[-1] + L)

    def read_bits(lane, bitpos, n):
        v = 0
        for k in range(n):
            p = bitpos + k
            by = offs[lane] + p // 8
            if by >= len(payload):
                raise ValueError("suffix bit overrun")
            v |= ((payload[by] >> (p % 8)) & 1) << k
        return v

    bitpos = [0] * 8
    out = []
    for i, sb_sym in enumerate(syms):
        sb = (sb_sym >> 3) & 31
        lane = i % 8
        out.append(read_bits(lane, bitpos[lane], sb) if sb else 0)
        bitpos[lane] += sb
    return out

def get_stream(br, key, count):
    e = br[key]
    if e["mode"] == "HUFFMAN": return bytes(count)  # dummy: contents unused by verdict
    if e["mode"] == "RAW":
        v = e["bytes"]
        if isinstance(v, bytes): return v
        return bytes.fromhex(v) if v else b""
    else: return bytes([e["byte"]]) * count if e["byte"] is not None else b"\x00" * count

def replay(br, tc, lc, litc, dc, ds, suffixes=None):
    lits = get_stream(br, "lit", litc)
    toks = get_stream(br, "tok", tc)
    lens = get_stream(br, "len", lc)
    dists = get_stream(br, "dist", dc)
    assert len(lits) == litc and len(toks) == tc and len(lens) == lc and len(dists) == dc
    # length cursor over lens; dist sym cursor; suffix bits unavailable in RAW (sb must be 0 else need lanes)
    # For RAW dist syms: suffix_bits from sym[7:3]; suffix value would come from lanes.
    # If any sym has suffix_bits>0 and bitstream empty -> suffix=0? Actually suffix bits live in lanes;
    # with empty bitstream suffix must be 0-length. If sb>0 with empty lanes, replay partial: compute dist with suffix=0 and flag.
    out = {"lits_hex": lits.hex(), "toks_hex": toks.hex(), "lens_hex": lens.hex(), "dists_hex": dists.hex(),
           "tokens": [], "suffix_assumed_zero": False}
    li = 0; le_cur = 0; di = 0
    recent = [1, 1, 1, 1]
    first_byte = True  # caller must know global offset; for single-block streams offset0 rule fires
    for ti, tb in enumerate(toks):
        lit_short = (tb >> 6) & 3; new_dist = (tb >> 5) & 1
        if new_dist: len_limit = 31; len_short = tb & 31; rep_idx = None
        else: len_limit = 7; len_short = tb & 7; rep_idx = (tb >> 3) & 3
        # decode_len for lit
        if lit_short != 3: lit_run = lit_short
        else:
            if le_cur >= len(lens): raise ValueError(f"len cursor exhaust (lit) @tok{ti}")
            ex = lens[le_cur]; le_cur += 1
            if ex == 255:
                if le_cur + 4 > len(lens): raise ValueError("u32 overrun (lit)")
                ex = struct.unpack_from('<I', lens, le_cur)[0]; le_cur += 4
            lit_run = 3 + ex
        if len_short != len_limit: mc = len_short
        else:
            if le_cur >= len(lens): raise ValueError(f"len cursor exhaust (match) @tok{ti}")
            ex = lens[le_cur]; le_cur += 1
            if ex == 255:
                if le_cur + 4 > len(lens): raise ValueError("u32 overrun (match)")
                ex = struct.unpack_from('<I', lens, le_cur)[0]; le_cur += 4
            mc = len_limit + ex
        mlen = mc + 2
        if new_dist:
            if di >= len(dists): raise ValueError(f"dist exhaust @tok{ti}")
            sb = (dists[di] >> 3) & 31; low3 = dists[di] & 7
            suffix = (suffixes[di] if suffixes is not None else 0)
            di += 1
            if suffixes is None and sb > 0: out["suffix_assumed_zero"] = True
            dist = (8 << sb) + low3 + 8 * suffix - 7
            sel = 4
        else:
            dist = recent[rep_idx]; sel = rep_idx; sb = None; low3 = None
        # MTF update
        if new_dist: d = dist
        else: d = recent[sel]
        for j in range(min(sel, 3), 0, -1): recent[j] = recent[j-1]
        recent[0] = d
        out["tokens"].append({"i": ti, "byte": f"{tb:02x}", "lit_run": lit_run,
                              "new_dist": new_dist, "rep": rep_idx, "mc": mc, "mlen": mlen,
                              "dist": dist, "sb": sb, "low3": low3,
                              "suffix": (suffix if new_dist else None),
                              "recent_after": list(recent)})
    out["len_used"] = le_cur; out["len_total"] = len(lens)
    out["dist_used"] = di; out["dist_total"] = len(dists)
    out["lit_total"] = len(lits)
    return out

if __name__ == "__main__":
    b = open(sys.argv[1], 'rb').read()
    r = parse_stream(b)
    print(json.dumps(r, indent=1))
