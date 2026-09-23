#!/usr/bin/env python3
"""gaph34 forges. Writes .bin streams under tmp/gaph34/vec/. Terse stdout."""
import os, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
VEC = os.path.join(HERE, "vec")
os.makedirs(VEC, exist_ok=True)

def w(name, b):
    p = os.path.join(VEC, name + ".bin")
    open(p, "wb").write(bytes(b))
    print(f"forge {name} len={len(b)}")
    return p

def comp_block(ds, bo, fo, payload, flags, tc, lenc, litc, dc, end=True):
    b = bytearray()
    b += b"\x01"
    b += struct.pack("<I", ds & 0xFFFFFFFF)
    b += struct.pack("<H", bo & 0xFFFF)
    b += struct.pack("<H", fo & 0xFFFF)
    b += bytes(payload)
    assert len(payload) == bo - 9, f"payload {len(payload)} vs bo {bo}"
    # empty bitstream: bo == fo
    assert bo == fo, "only empty-bitstream forges here"
    b += struct.pack("<HHHHH", flags & 0xFFFF, tc & 0xFFFF, lenc & 0xFFFF,
                     litc & 0xFFFF, dc & 0xFFFF)
    if end:
        b += b"\xff"
    return b

def T(tc, ds=None):
    if ds is None: ds = 1 + 2 * tc
    return comp_block(ds, 11, 11, [0x41, 0x00], 0x0009, tc, 0, 1, 0)

def T_tok(tc, tok, ds=None):
    if ds is None: ds = 1 + 2 * tc
    return comp_block(ds, 11, 11, [0x41, tok], 0x0009, tc, 0, 1, 0)

def Ulit(tc):
    return comp_block(1 + 3 * tc, 11, 11, [0x41, 0x40], 0x0009, tc, 0, 1 + tc, 0)

def Lesc(tc):
    return comp_block(1 + 5 * tc, 12, 12, [0x41, 0xC0, 0x00], 0x0049, tc, tc, 1 + 3 * tc, 0)

def Dnew(tc, dsym=0x00):
    return comp_block(1 + 2 * tc, 12, 12, [0x41, 0x20, dsym], 0x0209, tc, 0, 1, tc)

CARRIER_A = bytes.fromhex("01 00 00 00 01 10 00 10 00 41 07 ff f6 ff ff 00 09 00 01 00 05 00 01 00 00 00 ff".replace(" ", ""))

def main():
    w("carrier_a", CARRIER_A)
    # CMP behavioral
    for tc in (10, 17, 18, 91, 183, 184, 1000):
        w(f"t_{tc}", T(tc))
    w("ulit_16", Ulit(16)); w("ulit_17", Ulit(17)); w("ulit_61", Ulit(61))
    w("lesc_17", Lesc(17)); w("lesc_18", Lesc(18))
    w("dnew_17", Dnew(17)); w("dnew_18", Dnew(18))
    # CMP-15 padded bo/fo
    for bo in (17, 18):
        pay = [0x41, 0x00] + [0x00] * (bo - 11)
        w(f"t10_pad{bo}", comp_block(21, bo, bo, pay, 0x0009, 10, 0, 1, 0))
    # PAL
    for tc in (62816, 62817, 65406, 65407):
        w(f"t_{tc}", T(tc))
    w("ulit_65406", Ulit(65406))
    # SGH
    for tc in (32768, 40000, 50000, 60000, 65535):
        w(f"t_{tc}", T(tc))
    b = bytearray(T(10)); struct.pack_into("<I", b, 1, 0x80000001); w("t10_ds80000001", b)
    # DR0
    w("t10_tok20", T_tok(10, 0x20))
    w("t10_tok08", T_tok(10, 0x08))
    w("t10_tok10", T_tok(10, 0x10))
    w("t10_tok18", T_tok(10, 0x18))
    w("t10_tok07", T_tok(10, 0x07))  # C16 (escape, lenc=0)
    # DR0-07: 1-tok escape, len RAW 1B 00, ds=10
    w("dr0_07", comp_block(10, 12, 12, [0x41, 0x07, 0x00], 0x0009, 1, 1, 1, 0))
    # DR0-08: FF-redundant len, lenc=5, ds=10
    w("dr0_08", comp_block(10, 16, 16, [0x41, 0x07, 0xFF, 0x00, 0x00, 0x00, 0x00], 0x0009, 1, 5, 1, 0))
    # RC
    w("trunc20", CARRIER_A[:20])
    w("badtag02", bytes([0x02]) + CARRIER_A[1:])
    w("c13_d8", Dnew(1, dsym=0x07))  # d=8 > written=1
    # C15: tok 0x40 wants 2nd lit, litc=1
    w("c15", comp_block(4, 11, 11, [0x41, 0x40], 0x0009, 1, 0, 1, 0))
    # C18: T(10) litc=2
    w("c18", comp_block(21, 11, 11, [0x41, 0x00], 0x0009, 10, 0, 2, 0))
    # C19: T(10) + dc=1 REPEAT
    w("c19", comp_block(21, 12, 12, [0x41, 0x00, 0x00], 0x0209, 10, 0, 1, 1))
    w("t_100", T(100))
    # F1 ceiling bisection (0->0 model predicts 62912 A / 62913 R)
    for tc in (62912, 62913, 62944, 64000, 65000):
        w(f"t_{tc}", T(tc))
    # F3 DR0 C6-fixed: extra=3 -> len12 ds=13; FF+7 -> len16 ds=17
    w("dr0_07b", comp_block(13, 12, 12, [0x41, 0x07, 0x03], 0x0009, 1, 1, 1, 0))
    w("dr0_08b", comp_block(17, 16, 16, [0x41, 0x07, 0xFF, 0x07, 0x00, 0x00, 0x00], 0x0009, 1, 5, 1, 0))
    # text input for HUFF-C (generated here, deterministic)
    words = ("the quick brown fox jumps over the lazy dog. " * 64 + "\n").encode()
    para = words * 24  # ~108KB
    # add variation: numbered lines
    lines = "".join(f"line {i:06d}: pack my box with five dozen liquor jugs!\n" for i in range(1500))
    txt = (para + lines.encode())[:131072]
    open(os.path.join(VEC, "huff_text.txt"), "wb").write(txt)
    print(f"text len={len(txt)}")

if __name__ == "__main__":
    main()
