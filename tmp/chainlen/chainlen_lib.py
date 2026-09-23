#!/usr/bin/env python3
"""chainlen_lib.py — craft + naive decode for chainlen probe.
Derived from allowed spec windows (02 L1-1001) + KICKOFF + 03.
No port sources. No disasm. Black-box craft only. Terse.
"""
import struct

MAX_SIZE = 0x7fffffff

def u16le(n): return struct.pack('<H', n & 0xFFFF)
def u32le(n): return struct.pack('<I', n & 0xFFFFFFFF)
def rd_u16(b, o): return struct.unpack_from('<H', b, o)[0]
def rd_u32(b, o): return struct.unpack_from('<I', b, o)[0]

def encode_len_value(total, escape):
    """return (short, pay_bytes). total>=0."""
    if total < escape:
        return (total, b'')
    extra = total - escape
    if extra < 255:
        return (escape, bytes([extra]))
    else:
        return (escape, b'\xFF' + u32le(extra))

def build_compressed_block(decoded_size, literals, tokens, length_bytes, dist_syms,
                           modes=(0,0,0,0), bitstream=b''):
    """modes RAW=0 always for our tests. counts derived from inputs.
    literals/tokens/length_bytes/dist_syms are bytes."""
    ml, mt, mn, md = modes
    # counts
    if ml == 1:  # REPEAT
        lit_count = None  # caller must pass count? simplify: not used; use RAW
        raise ValueError("REPEAT not used in chainlen craft; use RAW")
    else:
        lit_count = len(literals) if ml == 0 else None
    tok_count = len(tokens) if mt == 0 else None
    len_count = len(length_bytes) if mn == 0 else None
    dist_count = len(dist_syms) if md == 0 else None
    # for RAW with count 0, payload empty — ok
    # byte_region in substream order 0,1,2,3
    byte_region = b''
    if ml == 0: byte_region += literals
    elif ml == 1 and lit_count and lit_count > 0: byte_region += literals[:1]
    if mt == 0: byte_region += tokens
    if mn == 0: byte_region += length_bytes
    if md == 0: byte_region += dist_syms
    bitstream_offset = 9 + len(byte_region)
    footer_offset = bitstream_offset + len(bitstream)
    if not (0 < decoded_size <= MAX_SIZE):
        pass  # allow invalid for negative tests; caller decides
    hdr = b'\x01' + u32le(decoded_size) + u16le(bitstream_offset) + u16le(footer_offset)
    flags = (ml & 7) | ((mt & 7) << 3) | ((mn & 7) << 6) | ((md & 7) << 9)
    footer = u16le(flags) + u16le(tok_count) + u16le(len_count) + u16le(lit_count) + u16le(dist_count)
    blk = hdr + byte_region + bitstream + footer
    assert len(blk) == footer_offset + 10, f"blk len {len(blk)} vs fo+10 {footer_offset+10}"
    return blk

def build_raw_block(data: bytes):
    return b'\x00' + u32le(len(data)) + data

def dist_symbol_for_d_small(d):
    """d in 1..8 -> symbol byte with suffix_bits=0. Else None."""
    if 1 <= d <= 8:
        return bytes([(d - 1) & 0xFF])
    return None

def distance_from_symbol(sym, suffix=0):
    sb = (sym >> 3) & 0x1F
    low3 = sym & 7
    return (8 << sb) + low3 + 8 * suffix - 7

# ---------------- naive decoder (RAW/REPEAT + rep + sb0-new only) ----------------
class NaiveResult:
    def __init__(self, ok, out=b'', reason='', consumed=0):
        self.ok = ok
        self.out = bytes(out)
        self.reason = reason
        self.consumed = consumed  # src pos after END (index of FF+1) or fail pos

def naive_decode(src: bytes, cap: int):
    """Naive replay per spec S2-S4. cap = dst capacity (clamp).
    Returns NaiveResult. ok True => ACCEPT (ret=len(out) clamped), else REJECT.
    Reasons: C1..C21, TRUNC, BADTAG, HUFFMAN-UNSUPPORTED, SB-NONZERO-NEED-BITSTREAM, etc.
    """
    n = len(src)
    out = bytearray()
    recent = [1, 1, 1, 1]
    pos = 0
    block_idx = 0
    while True:
        if pos >= n:
            return NaiveResult(False, b'', 'TRUNC-no-END', pos)
        if len(out) >= cap:
            # decode loop runs while written<cap and pos<size (S4.8.a)
            # if filled cap, return written (cap) even without END? S4.8: returns written only if written==cap else 0 on src exhaust.
            # For naive with exact cap, we return ACCEPT with cap bytes (truncated prefix ok).
            # But for our exact-cap tests cap==total decoded, we should have consumed END. If cap filled before END, treat as ACCEPT-truncated.
            return NaiveResult(True, bytes(out[:cap]), 'TRUNC-cap-filled', pos)
        tag = src[pos]
        if tag == 0xFF:
            # END. Trailing ignored per sibling TRAIL findings; accept.
            return NaiveResult(True, bytes(out), 'END', pos + 1)
        elif tag == 0x00:
            # raw
            if pos + 5 > n:
                return NaiveResult(False, b'', 'C1-raw-hdr', pos)
            ds = rd_u32(src, pos + 1)
            if ds == 0:
                return NaiveResult(False, b'', 'C2-raw-zero', pos)
            if ds > MAX_SIZE:
                return NaiveResult(False, b'', 'C3-raw-max', pos)
            if pos + 5 + ds > n:
                return NaiveResult(False, b'', 'TRUNC-raw-payload', pos)
            # clamp to cap
            room = cap - len(out)
            take = ds if ds <= room else room
            out += src[pos + 5: pos + 5 + take]
            # if truncated (take<ds), per S4.5 return cap with prefix (ACCEPT-truncated). But need to check: raw block truncated by cap => return cap, no error.
            if take < ds:
                return NaiveResult(True, bytes(out), 'RAW-trunc-cap', pos)
            pos += 5 + ds
            block_idx += 1
            continue
        elif tag == 0x01:
            remaining = n - pos
            if remaining < 9:
                return NaiveResult(False, b'', 'C1', pos)
            ds = rd_u32(src, pos + 1)
            bo = rd_u16(src, pos + 5)
            fo = rd_u16(src, pos + 7)
            if ds == 0:
                return NaiveResult(False, b'', 'C2', pos)
            if ds > MAX_SIZE:
                return NaiveResult(False, b'', 'C3', pos)
            if bo < 9:
                return NaiveResult(False, b'', 'C4', pos)
            if bo > fo:
                return NaiveResult(False, b'', 'C5', pos)
            if not (fo < ds):
                return NaiveResult(False, b'', 'C6', pos)
            if not (fo + 10 < remaining):
                # C7 strict <. Note: for last block + FF, remaining = blklen+1, fo+10 = blklen, so blklen < blklen+1 true.
                return NaiveResult(False, b'', 'C7', pos)
            if pos + fo + 10 > n:
                return NaiveResult(False, b'', 'TRUNC-footer', pos)
            flags = rd_u16(src, pos + fo)
            tok_c = rd_u16(src, pos + fo + 2)
            len_c = rd_u16(src, pos + fo + 4)
            lit_c = rd_u16(src, pos + fo + 6)
            dist_c = rd_u16(src, pos + fo + 8)
            ml = flags & 7; mt = (flags >> 3) & 7; mn = (flags >> 6) & 7; md = (flags >> 9) & 7
            # reserved mode values 3..7 reject (S2.5.b)
            if ml > 2 or mt > 2 or mn > 2 or md > 2:
                return NaiveResult(False, b'', 'MODE-RESERVED', pos)
            # hi bits 12..15 ignored (per sibling RESBITS 80/80) — do not reject
            if tok_c == 0:
                return NaiveResult(False, b'', 'C8', pos)
            if tok_c > ds:
                return NaiveResult(False, b'', 'C9', pos)
            if len_c > ds:
                return NaiveResult(False, b'', 'C10', pos)
            if lit_c > ds:
                return NaiveResult(False, b'', 'C11', pos)
            if dist_c > tok_c:
                return NaiveResult(False, b'', 'C12', pos)
            # scratch constraint S4.2.e (approx): order dist-u32, dist-sym, len, lit, tok, each roundup32 +2576 <=65536
            def r32(x): return ((x + 31) // 32) * 32
            scratch_need = r32(4 * dist_c) + r32(dist_c) + r32(len_c) + r32(lit_c) + r32(tok_c) + 2576
            if scratch_need > 65536:
                return NaiveResult(False, b'', 'SCRATCH-OF10', pos)
            # byte_region cursor
            br_start = pos + 9
            br_end = pos + bo
            bs_start = pos + bo
            bs_end = pos + fo
            region_size = fo - bo
            # HUFFMAN requires non-empty bitstream (S3.2.c)
            if region_size == 0 and (ml == 2 or mt == 2 or mn == 2 or md == 2):
                return NaiveResult(False, b'', 'HUFFMAN-empty', pos)
            # substream payloads
            cur = br_start
            lits = b''; toks = b''; lens = b''; dsyms = b''
            # literals
            if ml == 0:
                if cur + lit_c > br_end:
                    return NaiveResult(False, b'', 'BR-overrun-lit', pos)
                lits = src[cur:cur + lit_c]; cur += lit_c
            elif ml == 1:
                if lit_c > 0:
                    if cur + 1 > br_end:
                        return NaiveResult(False, b'', 'BR-overrun-lit-rep', pos)
                    lits = bytes([src[cur]]) * lit_c; cur += 1
                else:
                    lits = b''
            else:
                return NaiveResult(False, b'', 'HUFFMAN-UNSUPPORTED-lit', pos)
            # tokens
            if mt == 0:
                if cur + tok_c > br_end:
                    return NaiveResult(False, b'', 'BR-overrun-tok', pos)
                toks = src[cur:cur + tok_c]; cur += tok_c
            elif mt == 1:
                if tok_c > 0:
                    if cur + 1 > br_end:
                        return NaiveResult(False, b'', 'BR-overrun-tok-rep', pos)
                    toks = bytes([src[cur]]) * tok_c; cur += 1
                else:
                    toks = b''
            else:
                return NaiveResult(False, b'', 'HUFFMAN-UNSUPPORTED-tok', pos)
            # lengths
            if mn == 0:
                if cur + len_c > br_end:
                    return NaiveResult(False, b'', 'BR-overrun-len', pos)
                lens = src[cur:cur + len_c]; cur += len_c
            elif mn == 1:
                if len_c > 0:
                    if cur + 1 > br_end:
                        return NaiveResult(False, b'', 'BR-overrun-len-rep', pos)
                    lens = bytes([src[cur]]) * len_c; cur += 1
                else:
                    lens = b''
            else:
                return NaiveResult(False, b'', 'HUFFMAN-UNSUPPORTED-len', pos)
            # distances symbols
            if md == 0:
                if cur + dist_c > br_end:
                    return NaiveResult(False, b'', 'BR-overrun-dist', pos)
                dsyms = src[cur:cur + dist_c]; cur += dist_c
            elif md == 1:
                if dist_c > 0:
                    if cur + 1 > br_end:
                        return NaiveResult(False, b'', 'BR-overrun-dist-rep', pos)
                    dsyms = bytes([src[cur]]) * dist_c; cur += 1
                else:
                    dsyms = b''
            else:
                return NaiveResult(False, b'', 'HUFFMAN-UNSUPPORTED-dist', pos)
            if cur > br_end:
                return NaiveResult(False, b'', 'BR-cursor-pass', pos)
            # distance suffix bits: if any dsym has sb>0, need bitstream. We do not implement lane reader; reject as need-bitstream.
            # For sb==0 only, no suffix needed, empty bitstream ok.
            for sb_i in dsyms:
                sb = (sb_i >> 3) & 0x1F
                if sb != 0:
                    return NaiveResult(False, b'', 'SB-NONZERO-NEED-BITSTREAM', pos)
            # replay
            block_start = len(out)
            lit_off = 0
            len_cur = 0
            dist_off = 0
            # first-byte rule
            if block_start == 0:
                if lit_c == 0:
                    return NaiveResult(False, b'', 'S4.1.b-lit0', pos)
                # emit lits[0]
                if len(out) >= cap:
                    return NaiveResult(True, bytes(out[:cap]), 'cap-fill-firstbyte', pos)
                out.append(lits[0]); lit_off = 1
                # if decoded_size==1 and tok? Actually after first byte, if block filled and tokens remain => C21? Handle in loop.
            # helper decode_len
            def decode_len(short, escape):
                nonlocal len_cur
                if short != escape:
                    return (short, True)
                if len_cur >= len(lens):
                    return (None, False)  # C16
                e = lens[len_cur]; len_cur += 1
                if e == 255:
                    if len_cur + 4 > len(lens):
                        return (None, False)  # S3.10.a 4-byte avail
                    e = struct.unpack_from('<I', lens, len_cur)[0]
                    len_cur += 4
                return (escape + e, True)
            truncated = False  # clamped by cap?
            for ti in range(tok_c):
                # C21 pre-check: if block filled exactly and tokens remain (at loop top after previous token filled), reject.
                # Actually check after each token; here at top: if len(out)==block_start+ds and ti<tok_c => previous token filled exactly but more tokens => reject.
                # But first iteration with block_start==0 first-byte already emitted: if ds==1 and tok_c>=1, then filled before any token => C21? Per spec C21: If block filled exactly and tokens remain, reject. First-byte filling ds==1 with tokens remaining should reject. Implement.
                if len(out) == block_start + ds:
                    return NaiveResult(False, b'', 'C21-filled-remain', pos)
                if len(out) > block_start + ds:
                    return NaiveResult(False, b'', 'C17-overshoot', pos)
                tok = toks[ti]
                lit_short = (tok >> 6) & 3
                new_dist = (tok >> 5) & 1
                if new_dist == 0:
                    rep_idx = (tok >> 3) & 3
                    len_short = tok & 7
                    len_lim = 7
                else:
                    rep_idx = None
                    len_short = tok & 0x1F
                    len_lim = 31
                lr, ok1 = decode_len(lit_short, 3)
                if not ok1:
                    return NaiveResult(False, b'', 'C16-lit-escape', pos)
                mc, ok2 = decode_len(len_short, len_lim)
                if not ok2:
                    return NaiveResult(False, b'', 'C16-len-escape', pos)
                # Apple 32-bit length cap: match_len/literal_run >=2^32 REJECT (E-wrap: 0xFFFFFFFF ACCEPT, 0x100000000 REJECT)
                if lr >= 0x100000000:
                    return NaiveResult(False, b'', 'LEN32-lit', pos)
                match_len = mc + 2
                if match_len >= 0x100000000:
                    return NaiveResult(False, b'', 'LEN32-match', pos)
                # literal copy (C15)
                if lit_off + lr > lit_c:
                    return NaiveResult(False, b'', 'C15', pos)
                # clamp literal copy to cap and to block end? Per S4.4.b clamp to cap. Per C17, overshoot block => reject (not clamp to block?). S4.8.b + REPLAY refined clamp-down? Sibling REPLAY says C17 REFUTED equality REFINED clamp-down/reject-under.
                # For naive ground truth (exact cap, no trunc), we enforce strict: literal+match must not exceed block_start+ds.
                # If cap smaller than ds, clamp (truncated prefix ACCEPT).
                for k in range(lr):
                    if len(out) >= cap:
                        truncated = True
                        break
                    # if would exceed block decoded size, overshoot => reject (unless truncated? For exact cap, reject.)
                    if len(out) >= block_start + ds:
                        return NaiveResult(False, b'', 'C17-lit-overshoot', pos)
                    out.append(lits[lit_off]); lit_off += 1
                if truncated:
                    # consume remaining? For truncated, C18-C20 skipped (S4.3 when NOT truncated). Return ACCEPT-truncated.
                    return NaiveResult(True, bytes(out[:cap]), 'trunc-cap-lit', pos)
                # distance
                if new_dist == 1:
                    if dist_off >= dist_c:
                        return NaiveResult(False, b'', 'C14', pos)
                    sym = dsyms[dist_off]; dist_off += 1
                    # sb==0 only (checked above)
                    d = distance_from_symbol(sym, 0)
                    sel = 4
                else:
                    d = recent[rep_idx]
                    sel = rep_idx
                # C13 after literals (per sibling): d==0 or d>total_written
                if d == 0 or d > len(out):
                    return NaiveResult(False, b'', 'C13', pos)
                # recent update MTF
                for j in range(min(sel, 3), 0, -1):
                    recent[j] = recent[j - 1]
                recent[0] = d
                # match copy overlapping forward, clamped to cap + block end (Apple clamp-down per C-overshoot ACCEPT)
                clamped = False
                for k in range(match_len):
                    if len(out) >= cap:
                        truncated = True
                        break
                    if len(out) >= block_start + ds:
                        # Apple clamps terminator match to block end (C-overshoot ACCEPT). Mark clamped, stop this match.
                        clamped = True
                        break
                    # source index len(out)-d (d<=len(out) at start, and len(out) grows, so always valid)
                    out.append(out[len(out) - d])
                if truncated:
                    return NaiveResult(True, bytes(out[:cap]), 'trunc-cap-match', pos)
                if clamped:
                    # block filled exactly by clamp; if tokens remain => C21, else break to after-loop checks
                    if ti + 1 < tok_c:
                        return NaiveResult(False, b'', 'C21-filled-remain-clamp', pos)
                    break
                # end token loop; C21 checked at top of next iter / after loop
            # after last token, when NOT truncated, check C17-C20
            if not truncated:
                if len(out) != block_start + ds:
                    # distinguish under vs over? C17 equality. Sibling says clamp-down/reject-under refinement, but for our exact tests equality should hold.
                    if len(out) < block_start + ds:
                        return NaiveResult(False, b'', 'C17-under', pos)
                    else:
                        return NaiveResult(False, b'', 'C17-over', pos)
                if lit_off != lit_c:
                    return NaiveResult(False, b'', 'C18', pos)
                if dist_off != dist_c:
                    return NaiveResult(False, b'', 'C19', pos)
                if len_cur != len(lens):
                    return NaiveResult(False, b'', 'C20', pos)
            pos += fo + 10
            block_idx += 1
            continue
        else:
            return NaiveResult(False, b'', 'BADTAG', pos)

def fnv1a_hex(b: bytes):
    h = 14695981039346656037
    for x in b:
        h ^= x
        h = (h * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return f"{h:016x}"
