#!/usr/bin/env python3
"""litrun2B forge+run — CHNEL U3/U4 + LEN32 + C13-after-literals.
Black-box Apple decoder only via ./harness (dlopen TARGET_DYLIB).
Writes only under this dir. Terse logs. Checkpoint every 4 cells.
Spec basis: 02 Part A S2/S3/S4 (allow-list windows). No other inputs.
Assumptions (documented in LITRUN2_B.md):
- U3: rep0 d1 L16 new_dist0, lit_run 0/1/2/5/40.
- U4: new_dist L32 (C6-safe; task silent on L), d 9/17/33/65/100, lit 0/2/40.
- LEN32: new_dist d1(sb0) L32, lit 0/2/32.
- C13: new_dist d20(sb1) L32 (C6-safe), lit 10/40. d20 straddles bw11/bw41.
"""
import os, subprocess, struct, sys, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
HARNESS = os.path.join(HERE, "harness")
RAWLOG = os.path.join(HERE, "LITRUN2_B_raw.log")

def encode_dist(d):
    v = d + 7
    sb = v.bit_length() - 1 - 3
    assert sb >= 0, d
    low3 = v & 7
    sym = (sb << 3) | low3
    suffix = ((v >> 3) & ((1 << sb) - 1)) if sb > 0 else 0
    # verify formula
    assert (8 << sb) + low3 + 8 * suffix - 7 == d, (d, sb, low3, suffix)
    return sym, sb, suffix

def build_bitstream(suffixes):
    """suffixes: list of (sb,suffix) in distance order. Returns bytes b'' if empty/all-sb0."""
    if not suffixes or all(sb == 0 for sb, _ in suffixes):
        return b""
    # lanes: assign suffix i -> lane i%8; per-lane bits = concat suffix bits + single leading 1
    lanes = [[] for _ in range(8)]
    for i, (sb, suf) in enumerate(suffixes):
        lanes[i % 8].append((sb, suf))
    lane_bits = []  # (nbits, value) per lane
    lane_lens = []
    for lane in lanes:
        if not lane:
            lane_bits.append((0, 0)); lane_lens.append(0); continue
        tot_sb = sum(sb for sb, _ in lane)
        if tot_sb == 0:
            # lane holds only sb0 suffixes: contributes 0 bits, len 0 (no leading-1)
            lane_bits.append((0, 0)); lane_lens.append(0); continue
        val = 0; pos = 0
        for sb, suf in lane:
            val |= (suf & ((1 << sb) - 1) if sb else 0) << pos
            pos += sb
        val |= 1 << pos  # single leading 1
        pos += 1
        nbytes = (pos + 7) // 8
        lane_bits.append((pos, val)); lane_lens.append(nbytes)
    maxlane = max(lane_lens[:7] + [sum(lane_lens) - sum(lane_lens[:7])])
    # lane7 implicit = payload - sum(lane0..6)
    payload_len = sum(lane_lens)
    lane7_len = payload_len - sum(lane_lens[:7])
    assert lane7_len >= 0
    maxlane = max(max(lane_lens[:7]), lane7_len)
    assert maxlane > 0
    import math
    ib = maxlane.bit_length()  # floor(log2(max))+1
    assert 1 <= ib <= 23, ib
    index_size = max(4, (7 * ib + 12) // 8)
    # payload bytes lane0..7
    payload = bytearray()
    for li in range(8):
        if li < 7:
            nbits, val = lane_bits[li]
            nb = lane_lens[li]
        else:
            # lane7: same construction (lanes[7] already); recompute from lanes[7]
            lane = lanes[7]
            tot_sb = sum(sb for sb, _ in lane)
            if not lane or tot_sb == 0:
                nb = 0; val = 0
            else:
                val = 0; pos = 0
                for sb, suf in lane:
                    val |= (suf & ((1 << sb) - 1) if sb else 0) << pos
                    pos += sb
                val |= 1 << pos; pos += 1
                nb = (pos + 7) // 8
        for b in range(nb):
            payload.append((val >> (8 * b)) & 0xFF)
    assert len(payload) == payload_len
    # index: 7 fields ib bits LSB-first
    idx = bytearray(index_size)
    bitpos = 0
    lens7 = lane_lens[:7]
    for i, L in enumerate(lens7):
        assert L < (1 << ib), (L, ib)
        byte_i = bitpos // 8; shift = bitpos % 8
        # write ib bits of L at bitpos (may span bytes; ib<=23 so <=3 bytes + margin; index_size>=4 ok)
        cur = int.from_bytes(idx, "little")
        cur |= (L & ((1 << ib) - 1)) << bitpos
        idx = bytearray(cur.to_bytes(index_size, "little"))
        bitpos += ib
    idx[-1] |= (ib << 3) & 0xFF
    return bytes(payload) + bytes(idx)

def build_stream(literals, token_bytes, len_bytes, dist_syms, suffixes, decoded_size, modes=(0,0,0,0)):
    lit_c = len(literals); tok_c = len(token_bytes); len_c = len(len_bytes); dist_c = len(dist_syms)
    # RAW payloads = data; (only RAW used here)
    byte_region = bytes(literals) + bytes(token_bytes) + bytes(len_bytes) + bytes(dist_syms)
    bitstream = build_bitstream(suffixes)
    bo = 9 + len(byte_region)
    fo = bo + len(bitstream)
    assert bo <= 0xFFFF and fo <= 0xFFFF
    flags = (modes[0] | (modes[1] << 3) | (modes[2] << 6) | (modes[3] << 9)) & 0xFFFF
    footer = struct.pack("<HHHHH", flags, tok_c, len_c, lit_c, dist_c)
    blk = struct.pack("<B I H H", 0x01, decoded_size, bo, fo) + byte_region + bitstream + footer
    assert len(blk) == fo + 10
    return blk + b"\xff", bo, fo

def simulate(literals, tokens, dists):
    """tokens: list of (lit_run, new_dist, rep_or_None, match_len). dists: list of d for new_dist in order.
    Returns expected output bytes. Raises C13 if violated."""
    out = bytearray()
    out.append(literals[0])
    lit_cur = 1
    recent = [1, 1, 1, 1]
    di = 0
    for (lit_run, new_dist, rep_idx, match_len) in tokens:
        for _ in range(lit_run):
            out.append(literals[lit_cur]); lit_cur += 1
        if new_dist:
            d = dists[di]; di += 1; sel = 4
        else:
            d = recent[rep_idx]; sel = rep_idx
        if d == 0 or d > len(out):
            raise ValueError(f"C13 d={d} bw={len(out)}")
        for _ in range(match_len):
            out.append(out[len(out) - d])
        # MTF
        for j in range(min(sel, 3), 0, -1):
            recent[j] = recent[j - 1]
        recent[0] = d
    assert lit_cur == len(literals), (lit_cur, len(literals))
    assert di == len(dists)
    return bytes(out)

def lit_pattern(n):
    # n bytes: 0x41 then 0x42.. distinct
    return bytes([0x41] + [(0x42 + i) & 0xFF for i in range(n - 1)]) if n else b""

def tok_rep(lit_run, rep_idx, match_len):
    lit_short = lit_run if lit_run < 3 else 3
    mc = match_len - 2
    if mc < 7:
        len_short = mc; mextra = None
    else:
        len_short = 7; mextra = mc - 7
        assert mextra < 255
    l_extra = (lit_run - 3) if lit_run >= 3 else None
    assert l_extra is None or l_extra < 255
    tok = (lit_short << 6) | (rep_idx << 3) | len_short
    lb = []
    if l_extra is not None: lb.append(l_extra)
    if mextra is not None: lb.append(mextra)
    return tok, bytes(lb)

def tok_new(lit_run, match_len):
    lit_short = lit_run if lit_run < 3 else 3
    mc = match_len - 2
    if mc < 31:
        l5 = mc; mextra = None
    else:
        l5 = 31; mextra = mc - 31
        assert mextra is not None and mextra < 255
    l_extra = (lit_run - 3) if lit_run >= 3 else None
    tok = (lit_short << 6) | (1 << 5) | l5
    lb = []
    if l_extra is not None: lb.append(l_extra)
    if mextra is not None: lb.append(mextra)
    return tok, bytes(lb)

def run_cell(name, stream, expected, ds):
    fn = os.path.join(HERE, name + ".bin")
    efn = os.path.join(HERE, name + ".exp") if expected is not None else None
    with open(fn, "wb") as f: f.write(stream)
    if expected is not None:
        with open(efn, "wb") as f: f.write(expected)
    results = {}
    for captag, cap in (("exact", ds), ("big", max(ds + 1024, 65536))):
        outp = os.path.join(HERE, f"{name}.{captag}.out")
        p = subprocess.run([HARNESS, fn, str(cap), outp], capture_output=True, text=True)
        ret = int(p.stdout.strip().split()[0]) if p.stdout.strip() else -1
        got = b""
        if os.path.exists(outp):
            with open(outp, "rb") as f: got = f.read()
        match = (expected is not None and got == expected and ret == ds)
        results[captag] = (ret, len(got), hashlib.sha256(got).hexdigest()[:12] if got else "-", match,
                           p.stderr.strip().replace("\n", " | "))
    return fn, results

def log(s):
    with open(RAWLOG, "a") as f: f.write(s + "\n")
    print(s, flush=True)

def main():
    if os.path.exists(RAWLOG): os.remove(RAWLOG)
    cells = []  # (name, stream, expected, ds, meta)
    # U3 rep0 L16
    for lr in (0, 1, 2, 5, 40):
        L = 16
        lits = lit_pattern(1 + lr)
        tok, lb = tok_rep(lr, 0, L)
        ds = 1 + lr + L
        stream, bo, fo = build_stream(lits, [tok], lb, b"", [], ds)
        exp = simulate(lits, [(lr, False, 0, L)], [])
        assert len(exp) == ds
        cells.append((f"u3_lr{lr}", stream, exp, ds, f"U3 rep0 L{L} lit{lr} tok{tok:02x} bo{bo} fo{fo}"))
    # U4 new L32 sb>0
    for d in (9, 17, 33, 65, 100):
        sym, sb, suf = encode_dist(d)
        for lr in (0, 2, 40):
            L = 32
            lits = lit_pattern(1 + lr)
            tok, lb = tok_new(lr, L)
            ds = 1 + lr + L
            stream, bo, fo = build_stream(lits, [tok], lb, bytes([sym]), [(sb, suf)], ds)
            bw = 1 + lr
            exp = None if d > bw else simulate(lits, [(lr, True, None, L)], [d])
            if exp is not None: assert len(exp) == ds
            cells.append((f"u4_d{d}_lr{lr}", stream, exp, ds,
                          f"U4 d{d} sym{sym:02x} sb{sb} suf{suf} L{L} lit{lr} tok{tok:02x} bo{bo} fo{fo} bw{bw}"))
    # LEN32 new d1 L32
    for lr in (0, 2, 32):
        L = 32; d = 1
        sym, sb, suf = encode_dist(d)
        assert sb == 0
        lits = lit_pattern(1 + lr)
        tok, lb = tok_new(lr, L)
        ds = 1 + lr + L
        stream, bo, fo = build_stream(lits, [tok], lb, bytes([sym]), [], ds)
        exp = simulate(lits, [(lr, True, None, L)], [d])
        assert len(exp) == ds
        cells.append((f"len32_lr{lr}", stream, exp, ds, f"LEN32 d1 L{L} lit{lr} tok{tok:02x} bo{bo} fo{fo}"))
    # C13 d20 L32
    for lr in (10, 40):
        L = 32; d = 20
        sym, sb, suf = encode_dist(d)
        lits = lit_pattern(1 + lr)
        tok, lb = tok_new(lr, L)
        ds = 1 + lr + L
        stream, bo, fo = build_stream(lits, [tok], lb, bytes([sym]), [(sb, suf)], ds)
        bw = 1 + lr
        exp = None if d > bw else simulate(lits, [(lr, True, None, L)], [d])
        if exp is not None: assert len(exp) == ds
        cells.append((f"c13_lr{lr}", stream, exp, ds,
                      f"C13 d{d} sym{sym:02x} sb{sb} suf{suf} L{L} lit{lr} tok{tok:02x} bo{bo} fo{fo} bw{bw}"))
    log(f"# litrun2B {len(cells)} cells. harness={HARNESS}")
    for idx, (name, stream, exp, ds, meta) in enumerate(cells, 1):
        fn, res = run_cell(name, stream, exp, ds)
        (re_, le_, h_, m_, err_) = res["exact"]
        (rb_, lb_, hb_, mb_, _) = res["big"]
        if exp is None:
            verdict = "REJECT" if (re_ == 0 and rb_ == 0) else ("ACCEPT-UNEXPECTED" if re_ == ds else f"OTHER e{re_} b{rb_}")
        else:
            if re_ == ds and rb_ == ds and m_ and mb_:
                verdict = "ACCEPT-EXACT"
            elif re_ == 0 and rb_ == 0:
                verdict = "REJECT-UNEXPECTED"
            else:
                verdict = f"MISMATCH e{re_}/{le_}/{h_}/{'M' if m_ else 'x'} b{rb_}/{lb_}/{hb_}/{'M' if mb_ else 'x'}"
        expinfo = f"exp{len(exp)}:{hashlib.sha256(exp).hexdigest()[:12]}" if exp is not None else "expC13-REJECT"
        log(f"[{idx:02d}/{len(cells)}] {name} ds{ds} slen{len(stream)} {meta} {expinfo} | exact ret{re_} got{le_} {h_} {'MATCH' if m_ else ('-' if exp is None else 'DIFF')} | big ret{rb_} got{lb_} {hb_} {'MATCH' if mb_ else ('-' if exp is None else 'DIFF')} => {verdict} | {err_}")
        if idx % 4 == 0:
            log(f"--- checkpoint {idx}/{len(cells)} flushed ---")
    log("# done")

if __name__ == "__main__":
    sys.exit(main())
