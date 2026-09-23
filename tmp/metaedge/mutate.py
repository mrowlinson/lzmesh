#!/usr/bin/env python3
"""Forge mutated streams, decode with Apple oracle via enc_probe. Own mutations."""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from parse import parse_stream, parse_comp

BASE = os.path.dirname(os.path.abspath(__file__))
MUT = os.path.join(BASE, "mut")
os.makedirs(MUT, exist_ok=True)

def dec(enc_path, cap):
    p = subprocess.run([os.path.join(BASE, "enc_probe"), "dec", enc_path, str(cap)],
                       capture_output=True, text=True)
    # output: enc=.. cap=.. dec=..
    for tok in p.stdout.split():
        if tok.startswith("dec="):
            return int(tok.split("=")[1])
    raise RuntimeError(p.stdout + p.stderr)

def first_huffman_lane0_info(enc_path):
    """Locate first COMP block with HUFFMAN; return (block, comp, region_start)."""
    ps = parse_stream(enc_path); b = ps["bytes"]
    for bl in ps["blocks"]:
        if bl["type"] != "COMP": continue
        c = parse_comp(bl, b)
        if c["lanes"] is None: continue
        if any(c[k] == 2 for k in ("mode_lit","mode_tok","mode_len","mode_dis")):
            return bl, c, bl["off"] + c["bitoff"], bytes(b)
    return None

def mutate_lane0_bit(enc_bytes, region_start, bit, value=None):
    """Set/flip bit `bit` of lane0 (lane0 starts at region_start). value 0/1 or None=flip."""
    m = bytearray(enc_bytes)
    pos = region_start + bit // 8
    mask = 1 << (bit % 8)
    if value is None:
        m[pos] ^= mask
    elif value:
        m[pos] |= mask
    else:
        m[pos] &= ~mask & 0xFF
    return bytes(m)

def run_case(tag, enc_name, mut_fn, expect):
    enc_path = os.path.join(BASE, "enc", enc_name)
    in_len = len(open(os.path.join(BASE, "inputs", enc_name.replace(".lzmesh", ".bin")), "rb").read())
    raw = open(enc_path, "rb").read()
    if mut_fn is None:
        mutated = raw
    else:
        mutated = mut_fn(raw)
    mp = os.path.join(MUT, f"{tag}.lzmesh")
    open(mp, "wb").write(mutated)
    got = dec(mp, in_len)
    verdict = "MATCH" if ((expect == "nonzero" and got == in_len) or (expect == 0 and got == 0)) else "NOTE"
    print(f"{tag:28s} cap={in_len:6d} dec={got:6d} expect={expect} {verdict}")

def main():
    # controls
    run_case("M0-unmut-rand16", "rand16_50000.lzmesh", None, "nonzero")
    run_case("M0-unmut-rand2", "rand2_50000.lzmesh", None, "nonzero")
    run_case("M0-unmut-skew90", "skew90_50000.lzmesh", None, "nonzero")
    run_case("M1-trunc50-rand16", "rand16_50000.lzmesh", lambda b: b[:len(b)//2], 0)
    # bitmap zero: bits 33..64 of lane0 = 0 (first HUFFMAN header starts at lane0 bit 0)
    for name in ["rand16_50000.lzmesh", "rand2_50000.lzmesh", "skew90_50000.lzmesh"]:
        info = first_huffman_lane0_info(os.path.join(BASE, "enc", name))
        bl, c, rs, raw = info
        assert c["lanes"] is not None and len(c["lanes"][0]) >= 9, name
        tag = "M2-gbzero-" + name.split("_")[0]
        run_case(tag, name, lambda b, rs=rs: bytes(
            bytearray(b)[:0] or mutate_lane0_bits(b, rs, list(range(33, 65)), 0)), 0)
    # bitmap bit set (add group 31) / clear (drop group 0)
    for name in ["rand16_50000.lzmesh", "rand2_50000.lzmesh"]:
        info = first_huffman_lane0_info(os.path.join(BASE, "enc", name))
        bl, c, rs, raw = info
        tag = "M3-gbset31-" + name.split("_")[0]
        run_case(tag, name, lambda b, rs=rs: mutate_lane0_bit(b, rs, 33+31, 1), 0)
        tag = "M4-gbclear0-" + name.split("_")[0]
        run_case(tag, name, lambda b, rs=rs: mutate_lane0_bit(b, rs, 33+0, 0), 0)
    # meta bit flip (bit 0 of lane0: meta_length[0] LSB)
    for name in ["rand16_50000.lzmesh", "rand2_50000.lzmesh"]:
        info = first_huffman_lane0_info(os.path.join(BASE, "enc", name))
        bl, c, rs, raw = info
        tag = "M5-metaflip0-" + name.split("_")[0]
        run_case(tag, name, lambda b, rs=rs: mutate_lane0_bit(b, rs, 0, None), 0)
    # sensitivity control: flip payload byte in single-RAW stream (rand256) -> expect nonzero (silent corrupt)
    run_case("M6-rawflip-rand256", "rand256_50000.lzmesh",
             lambda b: b[:10] + bytes([b[10] ^ 1]) + b[11:], "nonzero")
    # lane payload bit flip (not header): flip last payload byte bit of lane0 in rand16 blk0
    info = first_huffman_lane0_info(os.path.join(BASE, "enc", "rand16_50000.lzmesh"))
    bl, c, rs, raw = info
    l0len = len(c["lanes"][0])
    flipbit = l0len * 8 - 1
    run_case("M7-lanetail-rand16", "rand16_50000.lzmesh",
             lambda b, rs=rs, fb=flipbit: mutate_lane0_bit(b, rs, fb, None), 0)

def mutate_lane0_bits(enc_bytes, region_start, bits, value):
    m = bytearray(enc_bytes)
    for bit in bits:
        pos = region_start + bit // 8
        mask = 1 << (bit % 8)
        if value: m[pos] |= mask
        else: m[pos] &= ~mask & 0xFF
    return bytes(m)

if __name__ == "__main__":
    main()
