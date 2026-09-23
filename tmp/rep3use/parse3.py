#!/usr/bin/env python3
"""parse3.py — S2/S3 RAW+REPEAT + lane suffix parser for rep3use. All writes in tmp/rep3use."""
import struct, sys

def u16le(b, o): return b[o] | (b[o+1] << 8)
def u32le(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

class Lane:
    def __init__(self, data):
        self.d = data  # bytes
        self.bitpos = 0
    def read(self, n):
        if n == 0: return 0
        v = 0
        for i in range(n):
            p = self.bitpos + i
            byte = p // 8
            bit = p % 8
            if byte < len(self.d):
                b = (self.d[byte] >> bit) & 1
            else:
                # over-read beyond lane slice: spec allows 8-byte lookahead into following bytes.
                # For our parser, treat missing as 0 but flag. Real encoder pads lanes, shouldn't happen for valid suffix.
                b = 0
            v |= (b << i)
        self.bitpos += n
        return v

def parse_bitstream_lanes(block, b_off, f_off, whole, block_start):
    """Return list of 8 Lane objects. block = compressed block bytes (from tag to footer end excl next). whole+block_start for over-read."""
    region = block[b_off:f_off]
    rsz = len(region)
    if rsz == 0:
        return [Lane(b"") for _ in range(8)], {"index_bits": None, "index_size": 0, "payload_size": 0, "lane_lens": [0]*8}
    index_bits = region[-1] >> 3
    if not (1 <= index_bits <= 23):
        raise ValueError(f"index_bits {index_bits} out of range")
    index_size = max(4, (7 * index_bits + 12) // 8)
    if rsz <= index_size:
        raise ValueError(f"region {rsz} <= index_size {index_size}")
    payload_size = rsz - index_size
    # index bytes = region[payload_size:]
    # fields LSB-first contiguous. Need u32le loads that may over-read into footer. Use whole stream bytes.
    # whole is full file bytes, block_start is offset of block tag in whole.
    # bitstream region starts at block_start+b_off. Index starts at block_start+b_off+payload_size.
    idx_base = block_start + b_off + payload_size
    lane_lens = []
    for i in range(7):
        bit = i * index_bits
        byte_off = idx_base + bit // 8
        shift = bit % 8
        # load 4 bytes from whole (pad 0 if beyond)
        v = 0
        for k in range(4):
            o = byte_off + k
            vv = whole[o] if 0 <= o < len(whole) else 0
            v |= (vv << (8*k))
        v = (v >> shift) & ((1 << index_bits) - 1 if index_bits < 32 else 0xFFFFFFFF)
        lane_lens.append(v)
    s = sum(lane_lens)
    lane7 = payload_size - s
    lane_lens.append(lane7)
    if any(x < 0 for x in lane_lens):
        raise ValueError(f"neg lane lens {lane_lens} payload {payload_size}")
    # slice payload
    payload = region[:payload_size]
    lanes = []
    off = 0
    for i in range(8):
        ln = lane_lens[i]
        if off + ln > len(payload):
            raise ValueError(f"lane {i} over payload")
        lanes.append(Lane(payload[off:off+ln]))
        off += ln
    if off != payload_size:
        raise ValueError(f"lane sum {off} != payload {payload_size}")
    return lanes, {"index_bits": index_bits, "index_size": index_size, "payload_size": payload_size, "lane_lens": lane_lens}

def dist_from_sym(sym, suffix):
    sb = sym >> 3
    low3 = sym & 7
    return (8 << sb) + low3 + 8 * suffix - 7

def sym_from_dist(d):
    v = d + 7
    import math
    sb = v.bit_length() - 1 - 3
    low3 = v & 7
    sym = (sb << 3) | low3
    suffix = (v >> 3) & ((1 << sb) - 1) if sb > 0 else 0
    return sym, sb, suffix

def parse_stream(path):
    data = open(path, "rb").read()
    pos = 0
    blocks = []
    n = len(data)
    while True:
        if pos >= n:
            raise ValueError("no END")
        tag = data[pos]
        if tag == 0xFF:
            if pos != n - 1:
                raise ValueError(f"END at {pos} but len {n}, trailing {n-1-pos}")
            blocks.append({"type": "END", "pos": pos})
            break
        elif tag == 0x00:
            if pos + 5 > n: raise ValueError("trunc raw hdr")
            ds = u32le(data, pos+1)
            if ds == 0: raise ValueError("raw ds 0")
            if pos + 5 + ds > n: raise ValueError("trunc raw data")
            blocks.append({"type": "RAW", "pos": pos, "ds": ds, "data": data[pos+5:pos+5+ds]})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: raise ValueError("trunc comp hdr")
            ds = u32le(data, pos+1)
            b_off = u16le(data, pos+5)
            f_off = u16le(data, pos+7)
            if not (b_off >= 9 and b_off <= f_off): raise ValueError(f"off b{b_off} f{f_off}")
            if not (f_off + 10 < (n - pos)): raise ValueError(f"C7 f{f_off} rem{n-pos}")
            # footer
            fp = pos + f_off
            flags = u16le(data, fp+0)
            tc = u16le(data, fp+2)
            lc = u16le(data, fp+4)
            litc = u16le(data, fp+6)
            dc = u16le(data, fp+8)
            modes = [(flags >> 0) & 7, (flags >> 3) & 7, (flags >> 6) & 7, (flags >> 9) & 7]
            # byte region
            bread_end = pos + b_off
            cur = pos + 9
            subs = {}
            counts = [litc, tc, lc, dc]
            names = ["lits", "toks", "lens", "dists_syms"]
            for si in range(4):
                cnt = counts[si]
                m = modes[si]
                if si == 3:
                    # distances symbols: RAW/REPEAT from byte region; HUFFMAN from lanes (not impl for symbols, only suffix)
                    if m == 0:
                        if cur + cnt > bread_end: raise ValueError("byte cursor over")
                        subs[names[si]] = list(data[cur:cur+cnt]); cur += cnt
                    elif m == 1:
                        if cnt == 0:
                            subs[names[si]] = []
                        else:
                            if cur + 1 > bread_end: raise ValueError("byte cursor over rep")
                            subs[names[si]] = [data[cur]] * cnt; cur += 1
                    elif m == 2:
                        subs[names[si]] = None  # need huffman decode — not supported here
                    else:
                        raise ValueError(f"bad mode {m}")
                else:
                    if m == 0:
                        if cur + cnt > bread_end: raise ValueError(f"byte over si{si}")
                        subs[names[si]] = list(data[cur:cur+cnt]); cur += cnt
                    elif m == 1:
                        if cnt == 0:
                            subs[names[si]] = []
                        else:
                            if cur + 1 > bread_end: raise ValueError("byte over rep")
                            subs[names[si]] = [data[cur]] * cnt; cur += 1
                    elif m == 2:
                        subs[names[si]] = None
                    else:
                        raise ValueError("bad mode")
            # lanes + suffix
            block_bytes = data[pos:pos+f_off+10]
            try:
                lanes, linfo = parse_bitstream_lanes(block_bytes, b_off, f_off, data, pos)
            except Exception as e:
                raise ValueError(f"lane parse: {e}")
            # decode dist suffix if dist syms known and all RAW/REPEAT (lanes at 0) OR huffman? For now only if syms known.
            dists = None
            suffixes = None
            if subs["dists_syms"] is not None:
                # check if any huffman substream would have advanced lanes — if so, can't assume bitpos 0
                has_huff = any(m == 2 for m in modes[:3]) or modes[3] == 2
                # For our tests, expect no huffman. If huffman present, suffix start unknown -> flag.
                suffixes = []
                dists = []
                for i, sym in enumerate(subs["dists_syms"]):
                    sb = sym >> 3
                    lane = lanes[i % 8]
                    sfx = lane.read(sb)
                    suffixes.append(sfx)
                    dists.append(dist_from_sym(sym, sfx))
            blk = {"type": "COMP", "pos": pos, "ds": ds, "b_off": b_off, "f_off": f_off,
                   "flags": flags, "modes": modes, "tc": tc, "lc": lc, "litc": litc, "dc": dc,
                   "lits": subs["lits"], "toks": subs["toks"], "lens": subs["lens"],
                   "dsyms": subs["dists_syms"], "suffixes": suffixes, "dists": dists,
                   "linfo": linfo, "byte_used": cur - (pos+9), "byte_avail": b_off - 9}
            blocks.append(blk)
            pos += f_off + 10
        else:
            raise ValueError(f"bad tag {tag:02x} at {pos}")
    return data, blocks

def decode_token(tok):
    lit_short = (tok >> 6) & 3
    new_dist = (tok >> 5) & 1
    if new_dist == 0:
        rep = (tok >> 3) & 3
        len_short = tok & 7
        lim = 7
    else:
        rep = None
        len_short = tok & 0x1F
        lim = 31
    return lit_short, new_dist, rep, len_short, lim

def replay_block(blk, out, recent, lens_cursor_state=None):
    """Replay one COMP block tokens. out = bytearray of stream output so far. recent = [4] list. Returns (ok, msg, new_recent, consumed)."""
    if blk["type"] != "COMP": raise ValueError("not comp")
    toks = blk["toks"]; lits = blk["lits"]; lens = blk["lens"]; dists = blk["dists"]
    if toks is None or lits is None or lens is None or dists is None:
        return False, "HUFFMAN present, no replay", recent, None
    lit_off = 0
    len_cur = 0
    dist_off = 0
    block_start_len = len(out)
    # first-byte rule
    if len(out) == 0:
        if len(lits) == 0:
            return False, "C first-byte lit0", recent, None
        out.append(lits[0]); lit_off = 1
    # per-token
    trace = []
    for ti, tok in enumerate(toks):
        lit_short, new_dist, rep, len_short, lim = decode_token(tok)
        # decode lit run
        if lit_short != 3:
            lit_run = lit_short
        else:
            if len_cur >= len(lens): return False, f"C16 tok{ti} lit esc over", recent, None
            extra = lens[len_cur]; len_cur += 1
            if extra == 255:
                if len_cur + 4 > len(lens): return False, "C16 u32 over", recent, None
                extra = lens[len_cur] | (lens[len_cur+1] << 8) | (lens[len_cur+2] << 16) | (lens[len_cur+3] << 24)
                len_cur += 4
            lit_run = 3 + extra
        if new_dist == 1:
            ls = len_short; esc = 31
        else:
            ls = len_short; esc = 7
        if ls != esc:
            mc = ls
        else:
            if len_cur >= len(lens): return False, f"C16 tok{ti} len esc over", recent, None
            extra = lens[len_cur]; len_cur += 1
            if extra == 255:
                if len_cur + 4 > len(lens): return False, "C16 u32 over2", recent, None
                extra = lens[len_cur] | (lens[len_cur+1] << 8) | (lens[len_cur+2] << 16) | (lens[len_cur+3] << 24)
                len_cur += 4
            mc = esc + extra
        mlen = mc + 2
        # distance
        if new_dist == 1:
            if dist_off >= len(dists): return False, f"C14 tok{ti}", recent, None
            d = dists[dist_off]; dist_off += 1
            sel = 4
        else:
            d = recent[rep]; sel = rep
        # lit copy first (distance checked after lits, per S4.3: total written includes current lit run)
        if lit_off + lit_run > len(lits):
            return False, f"C15 tok{ti} lit {lit_off}+{lit_run}>{len(lits)}", recent, None
        for k in range(lit_run):
            out.append(lits[lit_off]); lit_off += 1
        # checks C13 after lits
        if d == 0 or d > len(out):
            return False, f"C13 tok{ti} d{d} outlen{len(out)}", recent, None
        # move-to-front
        m = sel if sel < 3 else 3
        for j in range(m, 0, -1):
            recent[j] = recent[j-1]
        recent[0] = d
        # emit match byte-by-byte forward
        for k in range(mlen):
            out.append(out[len(out)-d])
        trace.append((tok, lit_run, mlen, d, sel))
        # C21-ish: if block filled exactly and tokens remain? checked after
        if len(out) - block_start_len == blk["ds"]:
            # must be last token? If more tokens remain, C21 fail (unless truncated by cap, not here)
            if ti != len(toks) - 1:
                return False, f"C21 tok{ti} filled early", recent, trace
            break
        if len(out) - block_start_len > blk["ds"]:
            return False, f"C17 over tok{ti}", recent, trace
    # end checks
    if len(out) - block_start_len != blk["ds"]:
        return False, f"C17 {len(out)-block_start_len}!={blk['ds']}", recent, trace
    if lit_off != len(lits):
        return False, f"C18 {lit_off}!={len(lits)}", recent, trace
    if dist_off != len(dists):
        return False, f"C19 {dist_off}!={len(dists)}", recent, trace
    if len_cur != len(lens):
        return False, f"C20 {len_cur}!={len(lens)}", recent, trace
    return True, "ok", recent, trace

def replay_stream(path):
    data, blocks = parse_stream(path)
    out = bytearray()
    recent = [1, 1, 1, 1]
    for b in blocks:
        if b["type"] == "END": break
        if b["type"] == "RAW":
            out.extend(b["data"])
            # raw leaves recent unchanged (S3.12.c)
        else:
            ok, msg, recent, trace = replay_block(b, out, recent)
            b["replay_ok"] = ok; b["replay_msg"] = msg; b["trace"] = trace; b["recent_after"] = list(recent)
            if not ok:
                b["recent_before_fail"] = list(recent)
                # stop? continue to collect
                pass
    return data, blocks, bytes(out), recent

if __name__ == "__main__":
    p = sys.argv[1]
    data, blocks, out, recent = replay_stream(p)
    print(f"file={p} len={len(data)} blocks={len(blocks)} outlen={len(out)} recent={recent}")
    for i, b in enumerate(blocks):
        if b["type"] == "END":
            print(f" [{i}] END @ {b['pos']}")
        elif b["type"] == "RAW":
            print(f" [{i}] RAW @ {b['pos']} ds={b['ds']}")
        else:
            print(f" [{i}] COMP @ {b['pos']} ds={b['ds']} b={b['b_off']} f={b['f_off']} flags={b['flags']:04x} modes={b['modes']} tc={b['tc']} lc={b['lc']} litc={b['litc']} dc={b['dc']} byte_used={b['byte_used']}/{b['byte_avail']} linfo={b['linfo']}")
            if b.get("toks") is None:
                print("   HUFFMAN toks, skip")
            else:
                print(f"   toks={' '.join(f'{x:02x}' for x in b['toks'])}")
                print(f"   lits({len(b['lits'])})={bytes(b['lits'])[:64]!r}{'...' if len(b['lits'])>64 else ''}")
                print(f"   lens={b['lens'][:32]}")
                print(f"   dsyms={b['dsyms']} suffixes={b['suffixes']} dists={b['dists']}")
                print(f"   replay {b.get('replay_ok')} {b.get('replay_msg')} trace={b.get('trace')}")
