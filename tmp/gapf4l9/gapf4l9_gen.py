#!/usr/bin/env python3
"""gapf4l9_gen.py — own short-trap builder, zeros-sea single-block.
Usage: gen.py <cell> <Lnext> <far_d> <near_d> <out.bin>
Builder (own, from GAPF4.md allowed desc): zeros sea, far Q0..6 @0, Q@p=far_d,
near Q1..L @p+1-near_d, p-1 0x59 (may be overwritten by near plant), tail 0x58+4z.
Q distinct non-zero, not 0x58/0x59.
"""
import sys

Q = [0x11,0x22,0x33,0x44,0x55,0x66,0x77,0x88,0x99,0xAA]

def build(Lnext, far_d, near_d):
    assert 1 <= Lnext <= 8, Lnext
    assert far_d > 1024
    assert near_d in (5, 6, 7, 8, 10), near_d
    assert Lnext < near_d, f"overlap: plant would overwrite Q@p (L={Lnext} d={near_d})"
    p = far_d
    n = p + 32
    b = bytearray(n)  # zeros sea
    # far source Q0..6 @0
    for i in range(7):
        b[i] = Q[i]
    # p-1 break (may be overwritten by near plant for d5)
    b[p-1] = 0x59
    # Q @p (8 bytes Q0..7)
    for i in range(8):
        b[p+i] = Q[i]
    # near source Q1..L @p+1-near_d
    s = p + 1 - near_d
    assert s > 8, (s, far_d, near_d)
    for i in range(Lnext):
        b[s+i] = Q[1+i]
    # tail 0x58+4z @p+8 (breaks far longer, <7 no match)
    b[p+8] = 0x58
    for i in range(9, 13):
        b[p+i] = 0x00
    return bytes(b)

def build_single(Lnext, d):
    # B30-style: pattern @0 and @d, zeros sea, tail. No far trap.
    assert 1 <= Lnext <= 8 and d > Lnext
    n = d + Lnext + 32
    b = bytearray(n)
    for i in range(Lnext):
        b[i] = Q[i]
        b[d+i] = Q[i]
    b[d+Lnext] = 0x58
    return bytes(b)

if __name__ == "__main__":
    if sys.argv[1] == "single":
        cell, Lnext, d, out = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        blob = build_single(Lnext, d)
        open(out, "wb").write(blob)
        print(f"{cell} single L={Lnext} d={d} n={len(blob)}")
    else:
        cell, Lnext, far_d, near_d, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        blob = build(Lnext, far_d, near_d)
        open(out, "wb").write(blob)
        print(f"{cell} L={Lnext} far={far_d} near={near_d} n={len(blob)} p={far_d}")
