#!/usr/bin/env python3
"""lzmesh_parse.py — minimal LZMESH parser for am3contested probe.
Covers ONLY clauses from allowed spec Part A lines 1-1001:
 S2 container/block walk/footer, S3.1-3.2 modes, S3.9 tokens, S3.10 lengths,
 S3.11 distances, S3.12 recent, S4.1 first-byte rule.
Handles RAW/REPEAT tokens/lengths/distances fully. HUFFMAN substreams flagged
as UNPARSED (caller must keep counts<=10 to stay RAW).
No other sources consulted.
"""
import struct
import sys

def u16(b, o): return b[o] | (b[o+1] << 8)
def u32(b, o): return b[o] | (b[o+1] << 8) | (b[o+2] << 16) | (b[o+3] << 24)

def block_walk(enc):
    """S2.8 walk. Returns list of blocks + terminator pos. Raises on invalid."""
    pos = 0
    blocks = []
    n = len(enc)
    while True:
        if pos >= n:
            raise ValueError(f"walk ran off end at {pos}")
        tag = enc[pos]
        if tag == 0xFF:
            return blocks, pos
        elif tag == 0x00:
            if pos + 5 > n: raise ValueError("trunc raw header")
            ds = u32(enc, pos+1)
            blocks.append({"type": "raw", "pos": pos, "decoded_size": ds,
                           "total": 5+ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: raise ValueError("trunc comp header")
            ds = u32(enc, pos+1)
            bo = u16(enc, pos+5)
            fo = u16(enc, pos+7)
            blocks.append({"type": "comp", "pos": pos, "decoded_size": ds,
                           "bitstream_offset": bo, "footer_offset": fo,
                           "total": fo+10})
            pos += fo + 10
        else:
            raise ValueError(f"bad tag 0x{tag:02x} at {pos}")

def parse_comp_block(enc, blk):
    """Parse header/footer/modes/byte_region RAW payloads. Returns dict."""
    p = blk["pos"]
    ds = blk["decoded_size"]; bo = blk["bitstream_offset"]; fo = blk["footer_offset"]
    fpos = p + fo
    flags = u16(enc, fpos+0)
    tok_c = u16(enc, fpos+2)
    len_c = u16(enc, fpos+4)
    lit_c = u16(enc, fpos+6)
    dis_c = u16(enc, fpos+8)
    modes = [(flags >> (3*i)) & 7 for i in range(4)]
    out = dict(blk)
    out.update({"flags": flags, "token_count": tok_c, "length_count": len_c,
                "literal_count": lit_c, "distance_count": dis_c, "modes": modes,
                "mode_names": [["RAW","REPEAT","HUFFMAN"][m] if m <= 2 else f"RSV{m}" for m in modes]})
    # byte region cursor S3.2.a in substream order 0..3
    bstart = p + 9
    bend = p + bo
    cur = bstart
    counts = [lit_c, tok_c, len_c, dis_c]
    payloads = {}
    for si in range(4):
        m = modes[si]; c = counts[si]
        name = ["literals","tokens","lengths","distances"][si]
        if m == 0:  # RAW
            payloads[name] = bytes(enc[cur:cur+c])
            cur += c
        elif m == 1:  # REPEAT
            if c == 0:
                payloads[name] = b""
            else:
                if cur >= bend and c > 0:
                    # still record what we can
                    payloads[name] = b""
                else:
                    v = enc[cur:cur+1]
                    payloads[name] = bytes(v) * 0 + bytes(v)  # single stored byte
                    payloads[name+"_expanded"] = bytes(v) * c
                    cur += 1
        elif m == 2:  # HUFFMAN
            payloads[name] = None  # in lanes, not parsed here
        else:
            payloads[name] = None
    out["byte_region_consumed"] = cur - bstart
    out["byte_region_size"] = bend - bstart
    out["payloads"] = payloads
    out["bitstream_size"] = (p+fo) - (p+bo)
    return out

def dist_from_symbol(sym, suffix):
    """S3.11 reconstruction. sym byte -> (suffix_bits, low3)."""
    sb = (sym >> 3) & 0x1F
    low3 = sym & 7
    d = (8 << sb) + low3 + 8 * suffix - 7
    return d, sb, low3

def dist_to_symbol(d):
    """S3.11.a inverse. Returns (sym_byte, suffix_bits, suffix_value)."""
    v = d + 7
    import math
    sb = v.bit_length() - 1 - 3  # floor(log2(v)) - 3
    if sb < 0: sb = 0
    low3 = v & 7
    suffix = (v >> 3) & ((1 << sb) - 1) if sb > 0 else 0
    sym = ((sb & 0x1F) << 3) | (low3 & 7)
    return sym, sb, suffix

def replay_tokens(tok_bytes, len_bytes, dist_syms, dist_suffixes=None, recent_init=(1,1,1,1)):
    """Replay token grammar S3.9/S3.10/S3.12. Returns list of token dicts.
    dist_suffixes: list parallel to dist_syms (default zeros; caller supplies real
    suffix values when distances are RAW with suffix_bits==0, else must decode lanes).
    """
    if dist_suffixes is None:
        dist_suffixes = [0]*len(dist_syms)
    recent = list(recent_init)
    lcur = 0
    dcur = 0
    toks = []
    for ti, tb in enumerate(tok_bytes):
        lit_short = (tb >> 6) & 3
        new_dist = (tb >> 5) & 1
        if new_dist == 0:
            rep_index = (tb >> 3) & 3
            len_short = tb & 7
            len_limit = 7
        else:
            rep_index = None
            len_short = tb & 0x1F
            len_limit = 31
        # decode_len S3.10
        def dec_len(short, esc):
            nonlocal lcur
            if short != esc:
                return short, []
            if lcur >= len(len_bytes):
                raise ValueError("length cursor exhausted")
            extra = len_bytes[lcur]; lcur += 1
            used = [extra]
            if extra == 255:
                if lcur + 4 > len(len_bytes):
                    raise ValueError("u32 escape truncated")
                extra = struct.unpack_from('<I', len_bytes, lcur)[0]
                used.append(("u32", extra))
                lcur += 4
            return esc + extra, used
        lit_run, lit_used = dec_len(lit_short, 3)
        mcode, len_used = dec_len(len_short, len_limit)
        mlen = mcode + 2
        if new_dist:
            if dcur >= len(dist_syms):
                raise ValueError("distance substream exhausted")
            sym = dist_syms[dcur]
            suf = dist_suffixes[dcur] if dcur < len(dist_suffixes) else 0
            d, sb, low3 = dist_from_symbol(sym, suf)
            dcur += 1
            sel = 4
        else:
            d = recent[rep_index]
            sym = None; suf = None; sb = None; low3 = None
            sel = rep_index
        # MTF update S3.12.a
        for j in range(min(sel,3), 0, -1):
            recent[j] = recent[j-1]
        recent[0] = d
        toks.append({"i": ti, "byte": tb, "lit_short": lit_short, "new_dist": new_dist,
                     "rep_index": rep_index, "len_short": len_short, "len_limit": len_limit,
                     "lit_run": lit_run, "match_code": mcode, "match_len": mlen,
                     "distance": d, "dist_sym": sym, "dist_suffix": suf,
                     "suffix_bits": sb, "low3": low3,
                     "lit_escape_used": lit_used, "len_escape_used": len_used,
                     "recent_after": tuple(recent)})
    return toks, {"length_used": lcur, "length_total": len(len_bytes),
                  "dist_used": dcur, "dist_total": len(dist_syms)}

def fmt_token(t):
    if t["new_dist"]:
        return (f"tok{i_}:byte=0x{t['byte']:02x} lit={t['lit_run']} newDist d={t['distance']} "
                f"(sym=0x{t['dist_sym']:02x} sb={t['suffix_bits']} suf={t['dist_suffix']}) mlen={t['match_len']}").replace("toki_", f"tok{t['i']}")
    else:
        return (f"tok{t['i']}:byte=0x{t['byte']:02x} lit={t['lit_run']} rep{t['rep_index']} d={t['distance']} mlen={t['match_len']}")

if __name__ == "__main__":
    # quick CLI: parse file, dump walk + footer + tokens if RAW
    path = sys.argv[1]
    enc = open(path,'rb').read()
    print(f"file={path} bytes={len(enc)}")
    try:
        blocks, term = block_walk(enc)
    except ValueError as e:
        print(f"WALK-FAIL: {e}")
        sys.exit(1)
    print(f"blocks={len(blocks)} term_at={term} trailing={len(enc)-term-1}")
    out_off = 0
    recent = (1,1,1,1)
    for bi, b in enumerate(blocks):
        if b["type"] == "raw":
            print(f" b{bi}: RAW pos={b['pos']} decoded={b['decoded_size']}")
            out_off += b["decoded_size"]
        else:
            pb = parse_comp_block(enc, b)
            print(f" b{bi}: COMP pos={b['pos']} decoded={pb['decoded_size']} bo={pb['bitstream_offset']} fo={pb['footer_offset']} bitstream={pb['bitstream_size']}B")
            print(f"      flags=0x{pb['flags']:04x} modes={pb['mode_names']} tok={pb['token_count']} len={pb['length_count']} lit={pb['literal_count']} dis={pb['distance_count']}")
            print(f"      byte_region size={pb['byte_region_size']} consumed={pb['byte_region_consumed']}")
            pl = pb["payloads"]
            for k in ["literals","tokens","lengths","distances"]:
                v = pl.get(k)
                if v is None:
                    print(f"      {k}: HUFFMAN/RSV (lanes, unparsed)")
                elif k in ("literals",) and len(v) > 64:
                    print(f"      {k}: {len(v)}B head={v[:32].hex(' ')} ...")
                else:
                    print(f"      {k}: {v.hex(' ') if v else '(empty)'}")
                    if k+"_expanded" in pl:
                        print(f"      {k}_expanded_len={len(pl[k+'_expanded'])}")
            # attempt token replay if tokens+lengths+distances are RAW/REPEAT with sb==0 distances
            try:
                toks_raw = pl.get("tokens")
                if toks_raw is not None and "expanded" in str(pl.keys()) and pb["modes"][1]==1:
                    toks_raw = pl["tokens_expanded"]
                lens_raw = pl.get("lengths")
                if lens_raw is not None and pb["modes"][2]==1 and "lengths_expanded" in pl:
                    lens_raw = pl["lengths_expanded"]
                diss_raw = pl.get("distances")
                # distances REPEAT with suffix bits? need suffix values from lanes — only valid if sb==0
                if toks_raw is not None and lens_raw is not None and diss_raw is not None:
                    if pb["modes"][3]==1 and "distances_expanded" in pl:
                        diss_raw = pl["distances_expanded"]
                    # check all dist syms have sb==0 (else suffix unknown)
                    ok = True
                    for s in diss_raw:
                        if ((s>>3)&0x1F) != 0:
                            ok = False
                    if ok:
                        toks, st = replay_tokens(bytes(toks_raw), bytes(lens_raw), bytes(diss_raw), [0]*len(diss_raw), recent)
                        for t in toks:
                            print(f"      {fmt_token(t)}")
                        print(f"      replay: len_used={st['length_used']}/{st['length_total']} dis_used={st['dist_used']}/{st['dist_total']}")
                        if toks:
                            recent = toks[-1]["recent_after"]
                    else:
                        print("      replay: SKIP (dist suffix_bits!=0 needs lane suffix pass)")
                else:
                    print("      replay: SKIP (HUFFMAN substream present)")
            except Exception as e:
                print(f"      replay-FAIL: {e}")
            out_off += pb["decoded_size"]
    print(f"total_decoded={out_off}")
