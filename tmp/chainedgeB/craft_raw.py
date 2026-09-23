#!/usr/bin/env python3
"""chainedgeB crafter — RAW/REPEAT compressed blocks, empty bitstream, dist 1..8 only.
Derived solely from LZMESH docs/02 Part A S1-S5 (lines 1-1001).
No Huffman here; HUFFMAN cells use huff_craft.py separately.
"""
import struct

def encode_extra(value_minus_escape):
    """extra bytes for decode_len escape. value_minus_escape = value-escape."""
    e = value_minus_escape
    if e < 0:
        raise ValueError("negative extra")
    if e < 255:
        return bytes([e])
    else:
        return bytes([0xFF]) + struct.pack('<I', e)

def make_token(lit_run, match_len, new_dist, rep_index=0):
    """Return (token_byte, length_extra_bytes).
    lit_run>=0, match_len>=2, new_dist bool, rep_index 0..3 if not new_dist.
    """
    if match_len < 2:
        raise ValueError("match_len<2")
    match_code = match_len - 2
    len_limit = 31 if new_dist else 7
    lit_short = lit_run if lit_run < 3 else 3
    if match_code < len_limit:
        len_short = match_code
    else:
        len_short = len_limit
    tok = (lit_short << 6) | ((1 if new_dist else 0) << 5)
    if new_dist:
        tok |= (len_short & 0x1F)
    else:
        tok |= ((rep_index & 3) << 3) | (len_short & 7)
    extras = b''
    if lit_short == 3:
        extras += encode_extra(lit_run - 3)
    if len_short == len_limit:
        extras += encode_extra(match_code - len_limit)
    return tok, extras

def dist_symbol(d):
    """distance 1..8 -> symbol byte, suffix_bits=0. No suffix bits."""
    if not (1 <= d <= 8):
        raise ValueError("only dist 1..8 supported in RAW crafter")
    return bytes([d - 1])

def build_block(lit_count, lit_mode, lit_payload,
                tokens,  # list of (token_byte,)
                len_bytes,
                dist_symbols,  # bytes of symbols
                decoded_size,
                tok_mode=0, len_mode=0, dist_mode=0):
    """Assemble one compressed block with empty bitstream.
    tokens: list of ints (token bytes) if tok_mode RAW, or single int if REPEAT? Pass list + mode.
    For REPEAT modes, payload is 1 byte but count is full.
    """
    if tok_mode == 1:
        # REPEAT: all tokens same; tokens list must be uniform
        assert len(set(tokens)) == 1
        tok_payload = bytes([tokens[0]])
        tok_count = len(tokens)
    elif tok_mode == 0:
        tok_payload = bytes(tokens)
        tok_count = len(tokens)
    else:
        raise ValueError("HUFFMAN not in this crafter")
    if lit_mode == 1:
        assert len(lit_payload) == 1
    elif lit_mode == 0:
        assert len(lit_payload) == lit_count
    else:
        raise ValueError("bad lit mode")
    if len_mode == 0:
        assert len(len_bytes) == len(len_bytes)  # trivial
        len_count = len(len_bytes)
        len_payload = len_bytes
    elif len_mode == 1:
        # REPEAT lengths: 1 byte payload, count = len_count param? Not used; keep RAW.
        raise ValueError("REPEAT lengths unsupported")
    else:
        raise ValueError("bad len mode")
    if dist_mode == 0:
        dist_payload = dist_symbols
        dist_count = len(dist_symbols)
    elif dist_mode == 1:
        assert len(dist_symbols) == 1
        # dist_count must be passed? For now, REPEAT dist not used.
        raise ValueError("REPEAT dist needs count param")
    else:
        raise ValueError("bad dist mode")
    byte_region = lit_payload + tok_payload + len_payload + dist_payload
    bitstream_offset = 9 + len(byte_region)
    footer_offset = bitstream_offset  # empty bitstream
    if footer_offset >= 65536:
        raise ValueError("footer_offset overflow u16")
    flags = (lit_mode & 7) | ((tok_mode & 7) << 3) | ((len_mode & 7) << 6) | ((dist_mode & 7) << 9)
    hdr = struct.pack('<B', 0x01) + struct.pack('<I', decoded_size) + struct.pack('<H', bitstream_offset) + struct.pack('<H', footer_offset)
    ftr = struct.pack('<H', flags) + struct.pack('<H', tok_count) + struct.pack('<H', len_count) + struct.pack('<H', lit_count) + struct.pack('<H', dist_count)
    # Validity pre-checks C2-C6,C8-C12 (subset)
    assert decoded_size != 0, "C2"
    assert decoded_size <= 0x7fffffff, "C3"
    assert bitstream_offset >= 9, "C4"
    assert bitstream_offset <= footer_offset, "C5"
    assert footer_offset < decoded_size, f"C6: footer {footer_offset} < decoded {decoded_size}"
    assert tok_count != 0, "C8"
    assert tok_count <= decoded_size, "C9"
    assert len_count <= decoded_size, "C10"
    assert lit_count <= decoded_size, "C11"
    assert dist_count <= tok_count, "C12"
    return hdr + byte_region + ftr, {
        'flags': flags, 'tok_count': tok_count, 'len_count': len_count,
        'lit_count': lit_count, 'dist_count': dist_count,
        'bitstream_offset': bitstream_offset, 'footer_offset': footer_offset,
        'byte_region_len': len(byte_region)
    }

def naive_replay(blocks_spec, start_recent=(1,1,1,1)):
    """Replay list of block specs to compute expected output.
    Each spec: dict with lit_list (full decoded literals list), tokens (list of dicts),
      len_bytes (bytes), dist_list (list of distances 1..8), decoded_size.
    Token dict: {lit_run, match_len, new_dist, rep_index}
    Returns (output_bytes, log) or raises on C13/C14/etc.
    C13 check AFTER emitting current token literals (hypothesis H-after).
    """
    out = bytearray()
    recent = list(start_recent)
    lit_global = None  # per-block literals
    for bi, spec in enumerate(blocks_spec):
        lit_list = spec['lit_list']
        tokens = spec['tokens']
        len_bytes = spec['len_bytes']
        dist_list = spec['dist_list']
        len_cur = 0
        dist_cur = 0
        lit_cur = 0
        # first-byte rule
        if len(out) == 0:
            if len(lit_list) == 0:
                raise ValueError("S4.1.b: first block lit 0")
            out.append(lit_list[0])
            lit_cur = 1
        block_start = len(out) - (1 if bi == 0 and len(out) > 0 else 0)
        # Actually block_start for C17: output len at block entry (before first-byte? first-byte counts in block?)
        # Simplify: track block_entry = len(out) before this block's contributions (including first-byte if this is first block? first-byte is part of first block).
        # For C17, bytes_written == block_start + decoded_size at block end. We'll check at end.
        # To avoid confusion, record entry = len(out) at block start (before first-byte for block0, else current).
        # For block0, entry=0, after replay len should be decoded_size.
        # For block>0, entry=len(out) at entry, after replay len should be entry+decoded_size.
        # We already emitted first-byte for block0, so entry handling:
        # Let's recompute: entry0 = 0 for block0, else entry saved before block.
        # We'll just check at end: len(out) == sum(decoded_sizes).
        for ti, t in enumerate(tokens):
            lit_run = t['lit_run']
            match_len = t['match_len']
            new_dist = t['new_dist']
            rep_index = t.get('rep_index', 0)
            # consume literals
            if lit_cur + lit_run > len(lit_list):
                raise ValueError(f"C15 block{bi} tok{ti}")
            for k in range(lit_run):
                out.append(lit_list[lit_cur])
                lit_cur += 1
            # resolve distance
            if new_dist:
                if dist_cur >= len(dist_list):
                    raise ValueError(f"C14 block{bi} tok{ti}")
                d = dist_list[dist_cur]
                dist_cur += 1
                sel = 4
            else:
                d = recent[rep_index]
                sel = rep_index
            # C13 after literals
            if d == 0 or d > len(out):
                raise ValueError(f"C13 block{bi} tok{ti} d={d} written={len(out)}")
            # match copy byte-by-byte
            for k in range(match_len):
                out.append(out[len(out) - d])
            # recent update
            for j in range(min(sel, 3), 0, -1):
                recent[j] = recent[j-1]
            recent[0] = d
            # length cursor advance: count extras that would have been consumed
            # lit escape?
            if lit_run >= 3:
                e = lit_run - 3
                if e < 255:
                    len_cur += 1
                else:
                    len_cur += 5
            mc = match_len - 2
            lim = 31 if new_dist else 7
            if mc >= lim:
                e2 = mc - lim
                if e2 < 255:
                    len_cur += 1
                else:
                    len_cur += 5
        # end-of-block checks (partial): literals/dist/len consumed?
        if lit_cur != len(lit_list):
            raise ValueError(f"C18 block{bi} lit_cur {lit_cur} != {len(lit_list)}")
        if dist_cur != len(dist_list):
            raise ValueError(f"C19 block{bi} dist_cur {dist_cur} != {len(dist_list)}")
        if len_cur != len(len_bytes):
            raise ValueError(f"C20 block{bi} len_cur {len_cur} != {len(len_bytes)}")
    # C17 check per block: need per-block decoded sizes
    total_expected = sum(s['decoded_size'] for s in blocks_spec)
    if len(out) != total_expected:
        raise ValueError(f"C17 total {len(out)} != {total_expected}")
    return bytes(out), {'recent_end': tuple(recent)}
