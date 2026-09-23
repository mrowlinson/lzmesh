#!/usr/bin/env python3
"""Forge: flip disputed bit@sum (1->0) in pure lanes, test decode."""
import os, subprocess, glob
from parse import walk, parse_comp, lane_bits_le

def forge_flip(enc_path, lane_idx, bit_pos, out_path):
    """Flip bit at bit_pos (LSB-first across lane payload) in lane_idx, same lens."""
    src = bytearray(open(enc_path, "rb").read())
    blocks, epos, ok, reason = walk(bytes(src))
    assert ok and len(blocks) == 1 and blocks[0]["tag"] == 1, f"walk fail {enc_path} {reason}"
    b = blocks[0]
    c = parse_comp(bytes(src), b)
    lps = c["lane_payloads"]; ll = c["lane_lens"]
    assert lps is not None
    ln = ll[lane_idx]
    assert ln > 0 and bit_pos < ln * 8, f"oob lane{lane_idx} len{ln} bit{bit_pos}"
    # lane start within bs
    start = sum(ll[:lane_idx])
    bso = c["bso"]; pos = c["pos"]
    # byte offset within lane
    byte_off = bit_pos // 8; bit_off = bit_pos % 8
    abs_off = pos + bso + start + byte_off
    old = src[abs_off]
    src[abs_off] = old ^ (1 << bit_off)
    open(out_path, "wb").write(src)
    return old, src[abs_off]

def decode_check(enc_path, cap, ref_path):
    """Decode via probe, return (ret, match)."""
    out = enc_path + ".dec"
    r = subprocess.run(["./mesh_probe", "dec", enc_path, out, str(cap)],
                       capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__)))
    # parse dec= from stdout
    ret = None
    for line in r.stdout.splitlines():
        if line.startswith("enc="):
            # enc=.. cap=.. dec=..
            for part in line.split():
                if part.startswith("dec="):
                    ret = int(part.split("=")[1])
    if ret is None:
        return None, False, r.stdout + r.stderr
    ref = open(ref_path, "rb").read() if os.path.exists(ref_path) else None
    if ret == 0:
        return 0, False, r.stdout
    dec = open(out, "rb").read() if os.path.exists(out) else b""
    match = (ref is not None and dec == ref[:ret])
    # also check full match if ret==len(ref)
    full = (ref is not None and ret == len(ref) and dec == ref)
    return ret, full, r.stdout

# pure singles + multis to forge (lane0 bit@sum, plus one multi lane)
cases = [
    # (enc, ref_in, lane, bit, desc)
    ("enc_single_D9.bin", "in_single_D9.bin", 0, 1, "D9 sb1 bit1"),
    ("enc_single_D16.bin", "in_single_D16.bin", 0, 1, "D16 sb1 bit1"),
    ("enc_single_D25.bin", "in_single_D25.bin", 0, 2, "D25 sb2 bit2"),
    ("enc_single_D57.bin", "in_single_D57.bin", 0, 3, "D57 sb3 bit3"),
    ("enc_single_D100.bin", "in_single_D100.bin", 0, 3, "D100 sb3 bit3"),
    ("enc_single_D200.bin", "in_single_D200.bin", 0, 4, "D200 sb4 bit4"),
    ("enc_single_D600.bin", "in_single_D600.bin", 0, 6, "D600 sb6 bit6"),
    ("enc_single_D1000.bin", "in_single_D1000.bin", 0, 6, "D1000 sb6 bit6"),
    ("enc_single_D2000.bin", "in_single_D2000.bin", 0, 7, "D2000 sb7 bit7"),
    ("enc_single_D5000.bin", "in_single_D5000.bin", 0, 9, "D5000 sb9 bit9"),
    ("enc_single_D9000.bin", "in_single_D9000.bin", 0, 10, "D9000 sb10 bit10"),
    ("enc_multi_A_8xSb3.bin", "in_multi_A_8xSb3.bin", 0, 3, "A lane0 sb3 bit3"),
    ("enc_multi_A_8xSb3.bin", "in_multi_A_8xSb3.bin", 5, 3, "A lane5 sb3 bit3"),
    ("enc_multi_B_12xSb3.bin", "in_multi_B_12xSb3.bin", 0, 6, "B lane0 sum6 bit6"),
    ("enc_multi_B_12xSb3.bin", "in_multi_B_12xSb3.bin", 4, 3, "B lane4 sum3 bit3"),
    ("enc_multi_H_8xSb4.bin", "in_multi_H_8xSb4.bin", 2, 4, "H lane2 sb4 bit4"),
]
for enc, ref, lane, bit, desc in cases:
    encp = os.path.join(os.path.dirname(os.path.abspath(__file__)), enc)
    refp = os.path.join(os.path.dirname(os.path.abspath(__file__)), ref)
    # baseline decode (unforged) to get cap (use ref len)
    reflen = len(open(refp, "rb").read())
    base_ret, base_full, _ = decode_check(encp, reflen, refp)
    # forge
    forged = encp + f".forge_l{lane}b{bit}.bin"
    old, new = forge_flip(encp, lane, bit, forged)
    fret, ffull, fout = decode_check(forged, reflen, refp)
    print(f"{desc}: {enc} lane{lane} bit{bit} {old:#04x}->{new:#04x} base_ret={base_ret} base_full={base_full} forge_ret={fret} forge_full={ffull} {'ACCEPT-SAME' if ffull else ('REJECT' if fret==0 else 'MISDECODE')}")
