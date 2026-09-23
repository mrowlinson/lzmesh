#!/usr/bin/env python3
"""chainedge-A2: far cross-block, ONE match spanning boundary each. d in {16,64,256,1024,4096}."""
import os, struct, subprocess, sys, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
HARNESS = os.path.join(HERE, "harness")
LOG = os.path.join(HERE, "A2_raw.log")

def log(s):
    with open(LOG, "a") as f:
        f.write(s + "\n")
    print(s, flush=True)

def dist_encode(d):
    v = d + 7
    import math
    suffix_bits = v.bit_length() - 1 - 3
    low3 = v & 7
    suffix = (v >> 3) & ((1 << suffix_bits) - 1) if suffix_bits > 0 else 0
    sym = (suffix_bits << 3) | low3
    return sym, suffix_bits, suffix

def len_escape_extra(total, escape):
    # total = desired value, escape = short escape val; returns bytes for length substream
    assert total >= escape
    extra_needed = total - escape
    if extra_needed < 255:
        return bytes([extra_needed])
    return bytes([255]) + struct.pack("<I", extra_needed)

def build_bitstream_lane0_suffix(suffix_val, suffix_bits):
    """Minimal bitstream: lane payloads zero except lane0 holds suffix bits LSB-first.
    Returns region bytes. Empty suffix (0 bits) -> empty region."""
    if suffix_bits == 0:
        return b""
    import math
    lane0_len = (suffix_bits + 7) // 8
    # other lanes 1 byte each (minimal nonzero to keep index simple), except keep small
    lane_lens_0_6 = [lane0_len] + [1]*6  # lanes 0..6
    payload_len = sum(lane_lens_0_6) + 1  # lane7 = 1
    max_lane = max(lane_lens_0_6 + [1])
    index_bits = max_lane.bit_length()  # floor(log2(max))+1
    if index_bits < 1: index_bits = 1
    assert 1 <= index_bits <= 23
    index_size = max(4, (7 * index_bits + 12) // 8)
    # payload bytes: lane0 first lane0_len bytes = suffix LE, rest zero
    payload = bytearray(payload_len)
    for i in range(lane0_len):
        payload[i] = (suffix_val >> (8*i)) & 0xFF
    # pack 7 fields LSB-first
    total_bits = index_size * 8
    acc = 0
    for i, L in enumerate(lane_lens_0_6):
        acc |= (L & ((1 << index_bits) - 1)) << (i * index_bits)
    idx = bytearray(index_size)
    for i in range(index_size):
        idx[i] = (acc >> (8*i)) & 0xFF
    # OR index_bits into top5 of final byte; ensure low bits there were zero
    # spec: index_bits stored in top5 of final byte; requires 5 spare bits.
    # verify spare: bits used = 7*index_bits; spare in last byte region
    idx[-1] = (idx[-1] & 0x07) | ((index_bits & 0x1F) << 3)
    # sanity: low3 of last byte preserved, top5 = index_bits
    return bytes(payload) + bytes(idx)

def build_block(decoded_size, literals, token_bytes, length_bytes, dist_syms, bitstream):
    byte_region = bytes(literals) + bytes(token_bytes) + bytes(length_bytes) + bytes(dist_syms)
    bitstream_offset = 9 + len(byte_region)
    footer_offset = bitstream_offset + len(bitstream)
    assert footer_offset < decoded_size, f"C6 fail: footer {footer_offset} >= decoded {decoded_size}"
    assert footer_offset + 10 < 10**9  # C7 checked at stream level
    hdr = struct.pack("<B", 0x01) + struct.pack("<I", decoded_size) + struct.pack("<HH", bitstream_offset, footer_offset)
    flags = 0  # all RAW
    footer = struct.pack("<HHHHH", flags, len(token_bytes), len(length_bytes), len(literals), len(dist_syms))
    return hdr + byte_region + bytes(bitstream) + footer, {"bitstream_off": bitstream_offset, "footer_off": footer_offset}

def fwd_copy(out, dist, length):
    # byte-by-byte forward (naive memmove equivalent for this use)
    src = len(out) - dist
    assert src >= 0
    for i in range(length):
        out.append(out[src + i])

def build_cell(d):
    LM1 = 32
    K = 2
    L2 = d + 16
    # --- Block1 ---
    lit1 = bytes([i & 0xFF for i in range(d)])  # d bytes
    tok1 = bytes([0xFE])  # lit_short=3,new=1,len=30
    # lengths: lit_run = d-1, escape 3 -> extra d-4
    lb1 = len_escape_extra(d - 1, 3)
    sym, sbits, sval = dist_encode(d)
    bs1 = build_bitstream_lane0_suffix(sval, sbits)
    D1 = d + LM1
    blk1, info1 = build_block(D1, lit1, tok1, lb1, bytes([sym]), bs1)
    # --- Block2 ---
    lit2 = bytes([0xF0, 0xF1])
    tok2 = bytes([0x87])  # lit=2,new=0,rep0,len esc
    # match_code = L2-2, escape 7 -> total match_code, extra = match_code-7
    lb2 = len_escape_extra(L2 - 2, 7)
    D2 = K + L2
    blk2, info2 = build_block(D2, lit2, tok2, lb2, b"", b"")
    stream = blk1 + blk2 + b"\xff"
    # C7: footer+10 < remaining for each compressed block
    rem1 = len(stream) - 0
    assert info1["footer_off"] + 10 < rem1
    rem2 = len(stream) - len(blk1)
    assert info2["footer_off"] + 10 < rem2
    # --- expected output ---
    exp = bytearray()
    # block1: first-byte rule + token
    exp.append(lit1[0])
    # token1: lit_run d-1
    exp.extend(lit1[1:])
    assert len(exp) == d
    fwd_copy(exp, d, LM1)
    assert len(exp) == D1
    # block2: token: lit_run 2 then match L2 at d
    exp.extend(lit2)
    assert len(exp) == D1 + K
    fwd_copy(exp, d, L2)
    assert len(exp) == D1 + D2
    meta = {
        "d": d, "D1": D1, "D2": D2, "total": D1 + D2,
        "LM1": LM1, "K": K, "L2": L2,
        "sym": sym, "sbits": sbits, "sval": sval,
        "lb1": lb1.hex(), "lb2": lb2.hex(),
        "bs1_len": len(bs1), "bs1": bs1.hex(),
        "blk1_len": len(blk1), "blk2_len": len(blk2), "stream_len": len(stream),
        "info1": info1, "info2": info2,
    }
    return stream, bytes(exp), meta

def run_cell(d):
    stream, exp, meta = build_cell(d)
    sp = os.path.join(HERE, f"cell_d{d}.bin")
    ep = os.path.join(HERE, f"cell_d{d}.expected")
    op = os.path.join(HERE, f"cell_d{d}.out")
    with open(sp, "wb") as f: f.write(stream)
    with open(ep, "wb") as f: f.write(exp)
    # run harness
    cmd = [HARNESS, sp, str(len(exp)), op]
    dylib = os.environ.get("TARGET_DYLIB")
    if dylib:
        cmd.append(dylib)
    p = subprocess.run(cmd, capture_output=True, text=True)
    out = (p.stdout or "") + (p.stderr or "")
    ret = None
    for tok in (p.stdout or "").split():
        if tok == "RET":
            try:
                ret = int((p.stdout.split("RET")[1].split()[0]))
            except Exception:
                pass
    got = b""
    if os.path.exists(op):
        with open(op, "rb") as f: got = f.read()
    accept = (ret == len(exp))
    exact = (got == exp)
    # first mismatch
    mismatch = -1
    if not exact:
        n = min(len(got), len(exp))
        for i in range(n):
            if got[i] != exp[i]:
                mismatch = i
                break
        if mismatch == -1 and len(got) != len(exp):
            mismatch = n
    # checkpoint flush
    log(f"CELL d={d} RET={ret} EXPECT={len(exp)} ACCEPT={accept} EXACT={exact} "
        f"mismatch={mismatch} got_len={len(got)} stream={meta['stream_len']} "
        f"blk1={meta['blk1_len']} blk2={meta['blk2_len']} D1={meta['D1']} D2={meta['D2']} "
        f"L2={meta['L2']} sym=0x{meta['sym']:02x} sbits={meta['sbits']} sval={meta['sval']} "
        f"bs1_len={meta['bs1_len']} bs1={meta['bs1']} lb1={meta['lb1']} lb2={meta['lb2']} "
        f"sha_exp={hashlib.sha256(exp).hexdigest()[:16]} sha_got={hashlib.sha256(got).hexdigest()[:16]}")
    log(f"  harness: {' '.join(cmd)} -> {out.strip()}")
    return accept, exact, meta, ret, len(got), mismatch

def main():
    if os.path.exists(LOG):
        os.remove(LOG)
    log(f"CHAINEDGE-A2 start TARGET_DYLIB={os.environ.get('TARGET_DYLIB','(default)')} harness={HARNESS}")
    # self-check dist table
    for d in [16,64,256,1024,4096]:
        s,b,v = dist_encode(d)
        log(f"DIST d={d} v={d+7} sym=0x{s:02x} sbits={b} sval={v}")
    results = []
    for d in [16,64,256,1024,4096]:
        try:
            a,e,m,r,g,mm = run_cell(d)
            results.append((d,a,e,r))
        except Exception as ex:
            import traceback
            log(f"CELL d={d} EXCEPTION {ex}\n{traceback.format_exc()}")
            results.append((d,False,False,None))
    log("SUMMARY " + " ".join([f"d={d}:ACCEPT={a}:EXACT={e}:RET={r}" for d,a,e,r in results]))
    return 0

if __name__ == "__main__":
    sys.exit(main())
