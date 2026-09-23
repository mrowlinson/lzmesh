#!/usr/bin/env python3
"""suffixlane2B (a)+(b) crafter. terse."""
import struct, hashlib, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
H = os.path.join(D, "dec_harness")
def dist_sym(d):
    v = d + 7
    import math
    sb = v.bit_length() - 1 - 3
    low3 = v & 7
    sym = (sb << 3) | low3
    suf = (v >> 3) & ((1 << sb) - 1) if sb > 0 else 0
    return sym, sb, low3, suf
def bitstream_suffix_lane0(suffix, sbits):
    # lane0 bytes covering sbits (zeros or suffix bits LSB-first), others 0
    # payload lane0 = ceil(sbits/8) bytes (min 1 if sbits>0 else 0?) need bytes for suffix
    # suffix bits LSB-first into lane0 bytes
    if sbits == 0:
        return b""  # empty bitstream
    nbytes = (sbits + 7) // 8
    if nbytes < 1: nbytes = 1
    lane0 = bytearray(nbytes)
    for i in range(sbits):
        if (suffix >> i) & 1:
            lane0[i // 8] |= (1 << (i % 8))
    # index_bits: min bits to represent max lane len
    mx = nbytes
    ib = mx.bit_length()  # floor(log2)+1 ; for mx=1 ->1, 2->2, 3->2, 4->3
    if ib < 1: ib = 1
    # ensure fields fit: need ib bits to represent nbytes (0..2^ib-1)
    while nbytes >= (1 << ib):
        ib += 1
    idx_size = max(4, (7 * ib + 12) // 8)
    payload = bytes(lane0)  # lanes1-7 empty
    # index: 7 fields ib bits each, f0=nbytes rest 0, LSB-first
    total_bits = idx_size * 8
    acc = 0
    acc |= (nbytes & ((1 << ib) - 1)) << (0 * ib)
    # rest 0
    idx = bytearray(idx_size)
    for i in range(idx_size):
        idx[i] = (acc >> (i * 8)) & 0xFF
    idx[-1] |= (ib << 3) & 0xFF
    # top5 check
    assert (idx[-1] >> 3) == ib, (idx, ib)
    return payload + bytes(idx)
def comp_block(decoded_size, tok_bytes, lit_bytes, len_bytes, dist_sym_bytes, bitstream):
    # modes all RAW (0)
    flags = 0
    tc, lc, lic, dc = len(tok_bytes), len(len_bytes), len(lit_bytes), len(dist_sym_bytes)
    byte_region = lit_bytes + tok_bytes + len_bytes + dist_sym_bytes
    boff = 9 + len(byte_region)
    foff = boff + len(bitstream)
    hdr = struct.pack("<BIHH", 0x01, decoded_size, boff, foff)
    # note: tag 1B + u32 + u16 + u16 = 9
    footer = struct.pack("<HHHHH", flags, tc, lc, lic, dc)
    return hdr + byte_region + bitstream + footer
def raw_block(data: bytes):
    return struct.pack("<BI", 0x00, len(data)) + data
def run_cell(name, stream: bytes, expected: bytes):
    sp = os.path.join(D, name + ".lz")
    ep = os.path.join(D, name + ".expected")
    op = os.path.join(D, name + ".out")
    open(sp, "wb").write(stream)
    open(ep, "wb").write(expected)
    cap = len(expected)
    r = subprocess.run([H, sp, str(cap), op], capture_output=True, text=True)
    out = (r.stdout or "") + (r.stderr or "")
    ret = None
    for tok in out.split():
        if tok.startswith("ret="):
            ret = int(tok[4:])
    got = open(op, "rb").read() if os.path.exists(op) else b""
    sha_got = hashlib.sha256(got).hexdigest()
    sha_exp = hashlib.sha256(expected).hexdigest()
    accept = (ret != 0) or (len(expected) == 0 and ret == 0)
    # for nonempty, accept iff ret == len(expected) and bytes match? report separately
    exact = (got == expected) and (ret == len(expected))
    verdict = "ACCEPT-EXACT" if exact else ("ACCEPT-OTHER" if ret not in (0, None) else "REJECT")
    line = f"{name}: verdict={verdict} ret={ret} cap={cap} srclen={len(stream)} gotlen={len(got)} explen={len(expected)} sha_got={sha_got[:16]} sha_exp={sha_exp[:16]}"
    print(line, flush=True)
    return line, verdict, ret, got, expected
def prefix_pattern(n):
    # first 32 bytes 0x00..0x1F, rest 0x41
    b = bytearray(n)
    for i in range(min(n, 32)):
        b[i] = i
    for i in range(32, n):
        b[i] = 0x41
    return bytes(b)
if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "a"
    log = []
    if which in ("a", "all"):
        for d in (8192, 65536, 1048576):
            pre = prefix_pattern(d)
            sym, sb, low3, suf = dist_sym(d)
            # token: lit0 new1 len32 -> mc30 -> 0x3E
            tok = bytes([0x3E])
            bs = bitstream_suffix_lane0(suf, sb)
            blk = comp_block(32, tok, b"", b"", bytes([sym]), bs)
            stream = raw_block(pre) + blk + bytes([0xFF])
            exp = pre + pre[0:32]
            ln, _, _, _, _ = run_cell(f"a_d{d}", stream, exp)
            log.append(ln + f" sym=0x{sym:02x} sb={sb} suf={suf}")
    if which in ("b", "all"):
        # rep slots 1,2,3 with setup block
        for slot, ndist in ((1, 2), (2, 3), (3, 4)):
            pre = prefix_pattern(8192)
            # setup: tokens all 0x3E, dists [8192,2,3,4...]
            dlist = [8192] + [2, 3, 4][:ndist - 1]
            syms = []
            maxsb = 0
            maxsuf = 0
            # suffix pass: distance0 needs 10b, rest 0b. lane0 covers max of lane0-assigned? distances assigned i%8.
            # distance0->lane0 (10b), d1->lane1 (0b), etc. so lane0=10b only. use D1 suffix.
            s0, sb0, _, suf0 = dist_sym(8192)
            for dd in dlist:
                s, _, _, _ = dist_sym(dd)
                syms.append(s)
            toks = bytes([0x3E] * ndist)
            bs_setup = bitstream_suffix_lane0(suf0, sb0)
            dec_setup = 32 * ndist
            blk_setup = comp_block(dec_setup, toks, b"", b"", bytes(syms), bs_setup)
            # compute setup output to get expected + verify source
            # simulate setup output
            out = bytearray(pre)
            # token1: d8192 len32 from 0
            # token2..: d=2/3/4 len32 overlapping
            for dd in dlist:
                src_off = len(out) - dd
                for i in range(32):
                    out.append(out[src_off + i])
            setup_out = bytes(out[len(pre):])
            assert len(setup_out) == dec_setup
            # probe: rep slot, len32 -> escape: len_short 7, extra 23
            tok_byte = (0 << 6) | (0 << 5) | (slot << 3) | 7
            probe_tok = bytes([tok_byte])
            probe_len = bytes([23])
            probe_blk = comp_block(32, probe_tok, b"", probe_len, b"", b"")
            stream = raw_block(pre) + blk_setup + probe_blk + bytes([0xFF])
            # probe source
            before_probe = len(pre) + dec_setup
            # recent[slot] should be 8192
            src = before_probe - 8192
            probe_exp = bytes(out[src:src + 32])
            exp = bytes(out) + probe_exp
            ln, _, _, _, _ = run_cell(f"b_rep{slot}", stream, exp)
            log.append(ln + f" slot={slot} ndist={ndist} src={src} probe_exp_sha={hashlib.sha256(probe_exp).hexdigest()[:16]}")
    open(os.path.join(D, f"raw_{which}.log"), "a").write("\n".join(log) + "\n")
