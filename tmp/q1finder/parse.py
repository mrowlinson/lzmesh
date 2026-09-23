#!/usr/bin/env python3
"""parse.py — minimal LZMESH container/footer/byte-region parser + replay.
From allowed Part A windows only (S2/S3.9/S3.10/S3.11/S3.12/S4.1).
Handles RAW/REPEAT tok/len/dist/lit only. HUFFMAN -> mark, no solve.
Distances via brute-force suffix combos + replay check (no lane parse).
"""
import struct, sys

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def walk(enc):
    """return (blocks, end_pos, ok). blocks: list of dicts."""
    pos = 0
    blocks = []
    n = len(enc)
    while True:
        if pos >= n: return blocks, pos, False
        tag = enc[pos]
        if tag == 0xFF:
            return blocks, pos, (pos == n - 1)
        elif tag == 0x00:
            if pos + 5 > n: return blocks, pos, False
            ds = u32(enc, pos + 1)
            blocks.append({"tag": 0, "pos": pos, "ds": ds, "blen": 5 + ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: return blocks, pos, False
            ds = u32(enc, pos + 1)
            bo = u16(enc, pos + 5)
            fo = u16(enc, pos + 7)
            blocks.append({"tag": 1, "pos": pos, "ds": ds, "bo": bo, "fo": fo, "blen": fo + 10})
            pos += fo + 10
        else:
            return blocks, pos, False

def parse_footer(enc, blk):
    base = blk["pos"]
    fo = blk["fo"]
    fpos = base + fo
    flags = u16(enc, fpos)
    tc = u16(enc, fpos + 2)
    lc = u16(enc, fpos + 4)
    litc = u16(enc, fpos + 6)
    dc = u16(enc, fpos + 8)
    modes = [(flags >> 0) & 7, (flags >> 3) & 7, (flags >> 6) & 7, (flags >> 9) & 7]
    return {"flags": flags, "tc": tc, "lc": lc, "litc": litc, "dc": dc, "modes": modes, "fpos": fpos}

def byte_region(enc, blk):
    base = blk["pos"]
    return enc[base + 9: base + blk["bo"]]

def extract_substreams(enc, blk, foot):
    """Return dict with lit/tok/len/dsym bytes or None if HUFFMAN. Also raw slices info."""
    br = byte_region(enc, blk)
    modes = foot["modes"]
    tc, lc, litc, dc = foot["tc"], foot["lc"], foot["litc"], foot["dc"]
    # order 0 lit,1 tok,2 len,3 dist-sym
    counts = [litc, tc, lc, dc]
    cur = 0
    out = {}
    names = ["lit", "tok", "len", "dsym"]
    for i in range(4):
        m = modes[i]; c = counts[i]
        if m == 0:  # RAW
            if cur + c > len(br): return None
            out[names[i]] = bytes(br[cur:cur + c])
            cur += c
        elif m == 1:  # REPEAT
            if c == 0:
                out[names[i]] = b""
            else:
                if cur + 1 > len(br): return None
                out[names[i]] = bytes([br[cur]]) * c
                cur += 1
        elif m == 2:
            out[names[i]] = None  # HUFFMAN
        else:
            return None
    out["_br_len"] = len(br)
    out["_br_used"] = cur
    return out

def dist_from_sym(sym, suffix):
    sb = (sym >> 3) & 0x1F
    low3 = sym & 7
    return (8 << sb) + low3 + 8 * suffix - 7

def sym_info(sym):
    sb = (sym >> 3) & 0x1F
    return sb, sym & 7

def decode_len_seq(short, escape, lens, cursor):
    """Single decode_len step. Returns (value, new_cursor). Raises IndexError."""
    if short != escape:
        return short, cursor
    if cursor >= len(lens):
        raise IndexError("len cursor exhausted")
    extra = lens[cursor]; cursor += 1
    if extra == 255:
        if cursor + 4 > len(lens):
            raise IndexError("u32 escape exhausted")
        extra = u32(lens, cursor); cursor += 4
    return escape + extra, cursor

def replay_block(toks, lens, lits, dists, ds, out_global_start, recent_in):
    """Replay one compressed block. dists = list of int distances (solved).
    Returns (events, out_end, recent_out, lit_used, dist_used, len_cursor, ok).
    events: list of dicts per token with boundaries.
    Assumes lits/toks/lens bytes available (RAW/REPEAT). If lits None -> offsets only, no byte check.
    """
    recent = list(recent_in)
    out = out_global_start
    block_end = out_global_start + ds
    lit_idx = 0
    dist_idx = 0
    lcur = 0
    events = []
    # first-byte rule
    if out == 0:
        if lits is None:
            # need at least 1 lit count; assume ok, advance
            lit_idx = 1
            out += 1
        else:
            if len(lits) < 1:
                return events, out, recent, lit_idx, dist_idx, lcur, False
            lit_idx = 1
            out += 1
    for ti, tok in enumerate(toks):
        tok_start = out
        lit_short = (tok >> 6) & 3
        new_dist = (tok >> 5) & 1
        try:
            if new_dist == 0:
                rep_idx = (tok >> 3) & 3
                len_short = tok & 7
                len_limit = 7
            else:
                rep_idx = None
                len_short = tok & 0x1F
                len_limit = 31
            lit_run, lcur = decode_len_seq(lit_short, 3, lens if lens is not None else b"", lcur)
        except IndexError:
            return events, out, recent, lit_idx, dist_idx, lcur, False
        # lit advance
        lit_idx += lit_run
        out_after_lit = out + lit_run
        # match code
        try:
            match_code, lcur = decode_len_seq(len_short, len_limit, lens if lens is not None else b"", lcur)
        except IndexError:
            return events, out, recent, lit_idx, dist_idx, lcur, False
        match_len = match_code + 2
        # distance
        if new_dist:
            if dist_idx >= len(dists):
                return events, out, recent, lit_idx, dist_idx, lcur, False
            d = dists[dist_idx]; dist_idx += 1
            sel = 4
        else:
            d = recent[rep_idx]
            sel = rep_idx
        # C13 check (distance <= bytes written so far)
        # out_after_lit is bytes written before match
        if d == 0 or d > out_after_lit:
            # still record event but mark bad? For solving, treat as fail
            return events, out, recent, lit_idx, dist_idx, lcur, False
        # clamp to block end
        eff = match_len
        if out_after_lit + eff > block_end:
            eff = block_end - out_after_lit
            if eff < 0: eff = 0
        match_start = out_after_lit
        match_end = match_start + eff
        # update recent (move-to-front) even if eff==0? Spec says per token; assume yes
        s = sel if sel <= 3 else 4
        # for j=min(sel,3) down to 1: recent[j]=recent[j-1]; recent[0]=d
        m = s if s <= 3 else 3
        # careful: sel=4 shifts all four
        if s == 4:
            recent = [d, recent[0], recent[1], recent[2]]
        else:
            nr = list(recent)
            for j in range(m, 0, -1):
                nr[j] = nr[j - 1]
            nr[0] = d
            recent = nr
        out = match_end
        events.append({
            "ti": ti, "tok": tok, "lit_run": lit_run, "match_len": match_len, "eff": eff,
            "d": d, "new": new_dist, "rep": rep_idx, "sel": sel,
            "tok_start": tok_start, "match_start": match_start, "match_end": match_end,
            "dist_idx": dist_idx - 1 if new_dist else None,
        })
        if out >= block_end:
            # block filled; remaining tokens? C21: if tokens remain, reject — but for solving, break
            # record remaining count
            break
    return events, out, recent, lit_idx, dist_idx, lcur, True

def verify_bytes(inp, lits_bytes, events, out_start):
    """Check lit bytes + match bytes against input. inp = full input bytes."""
    if lits_bytes is None:
        # cannot verify lits; verify matches only
        for e in events:
            ms = e["match_start"]; me = e["match_end"]; d = e["d"]
            for k in range(ms, me):
                if inp[k] != inp[k - d]:
                    return False
        return True
    # lit mapping: need lit_idx tracking; reconstruct from events + first-byte
    lit_ptr = 1 if out_start == 0 else 0
    # first byte check
    if out_start == 0:
        if len(lits_bytes) < 1 or lits_bytes[0] != inp[out_start]:
            return False
    for e in events:
        ts = e["tok_start"]; ms = e["match_start"]; me = e["match_end"]; d = e["d"]
        lr = e["lit_run"]
        # lits [lit_ptr : lit_ptr+lr] vs inp[ts : ts+lr]
        if lit_ptr + lr > len(lits_bytes):
            return False
        for k in range(lr):
            if lits_bytes[lit_ptr + k] != inp[ts + k]:
                return False
        lit_ptr += lr
        for k in range(ms, me):
            if inp[k] != inp[k - d]:
                return False
    return True

def solve_distances(toks, lens, lits, dsyms, ds, out_start, recent_in, lits_bytes=None, inp=None):
    """Brute-force suffix combos. Returns (dists, events, ok). Cap 2^12."""
    import itertools
    if dsyms is None or toks is None or lens is None:
        return None, None, False
    n = len(dsyms)
    if n == 0:
        dists = []
        ev, out, rec, li, di, lc, ok = replay_block(toks, lens, lits_bytes, dists, ds, out_start, recent_in)
        if not ok:
            return None, None, False
        if inp is not None and not verify_bytes(inp, lits_bytes, ev, out_start):
            return None, None, False
        return dists, ev, ok
    sbs = [sym_info(s)[0] for s in dsyms]
    total_bits = sum(sbs)
    if total_bits > 12:
        return None, None, False
    # enumerate
    ranges = [range(1 << sb) if sb <= 12 else range(1) for sb in sbs]
    sols = []
    for combo in itertools.product(*ranges):
        dists = [dist_from_sym(dsyms[i], combo[i]) for i in range(n)]
        ev, out, rec, li, di, lc, ok = replay_block(toks, lens, lits_bytes, dists, ds, out_start, recent_in)
        if not ok:
            continue
        # check exact block fill? For solving, require out == out_start+ds and cursors consumed?
        # lit consumption: li should equal lit count? lits_bytes len = litc (if RAW). Check.
        # dist consumption: di == n. len cursor == len(lens).
        # Allow partial? For now require out==end and di==n and lc==len(lens)
        if out != out_start + ds:
            continue
        if di != n:
            continue
        if lits_bytes is not None and li != len(lits_bytes):
            continue
        if lc != len(lens):
            continue
        if inp is not None and not verify_bytes(inp, lits_bytes, ev, out_start):
            continue
        sols.append((dists, ev, combo))
        if len(sols) > 4:
            break
    if len(sols) == 0:
        return None, None, False
    # if multiple, pick first but mark ambiguous
    return sols[0][0], sols[0][1], True

def classify_position(P, blocks_info):
    """blocks_info: list of (block_events, block_start, block_end, is_raw).
    Returns verdict string."""
    for (evs, bs, be, is_raw, extra) in blocks_info:
        if P < bs or P >= be:
            continue
        if is_raw:
            return "INSIDE-RAW"
        # compressed: find token covering P
        for e in evs:
            ts = e["tok_start"]; ms = e["match_start"]; me = e["match_end"]
            if P < ts or P >= me:
                continue
            if P < ms:
                return f"LIT(t{e['ti']})"
            if P == ms:
                via = "new" if e["new"] else f"rep{e['rep']}"
                return f"S(d{e['d']},{via},0x{e['tok']:02x},L{e['match_len']},t{e['ti']})"
            else:
                via = "new" if e["new"] else f"rep{e['rep']}"
                return f"C@{ms}(L{e['match_len']},d{e['d']},{via},0x{e['tok']:02x})"
        return "GAP-OR-TERMINATOR"
    return "OUT-OF-RANGE"

if __name__ == "__main__":
    import sys
    enc = open(sys.argv[1], "rb").read()
    blocks, endpos, ok = walk(enc)
    print(f"walk ok={ok} endpos={endpos} n={len(enc)} nb={len(blocks)}")
    for b in blocks:
        print(b)
        if b["tag"] == 1:
            f = parse_footer(enc, b)
            print(" ", f)
            ss = extract_substreams(enc, b, f)
            if ss is None:
                print("  substream extract FAIL")
            else:
                print(f"  br_len={ss['_br_len']} used={ss['_br_used']} lit={None if ss['lit'] is None else len(ss['lit'])} tok={None if ss['tok'] is None else ss['tok'][:16].hex()} len={None if ss['len'] is None else ss['len'][:16].hex()} dsym={None if ss['dsym'] is None else ss['dsym'][:16].hex()}")
