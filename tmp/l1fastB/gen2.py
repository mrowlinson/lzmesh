#!/usr/bin/env python3
# l1fastB gen2: edge/disambiguation cells. Import builder from gen.py.
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import build_cell

D = os.path.dirname(os.path.abspath(__file__))

# X1: P1000 seed sweep (is c_P1000 L5-skip seed-specific?)
build_cell("x1_P1000_s4", 6304, 1000, 4, 28)
build_cell("x1_P1000_s5", 6305, 1000, 4, 28)
build_cell("x1_P1000_s6", 6306, 1000, 4, 28)
# X3: L7 x d28 (L1 threshold edge: L6 miss / L8 hit)
build_cell("x3_L7_d28", 6207, 500, 7, 28)
# X4: d edges for L4 (L5-take range bounds; A has d1 partial, d1024 skip)
for dd, sd in [(8, 6508), (12, 6512), (16, 6516), (64, 6564), (256, 6656)]:
    P = 500 if dd < 500 else 600
    build_cell(f"x4_L4_d{dd}", sd, P, 4, dd)

# X2: fixed-V + fixed local context, P varies -> isolate position vs content
V = bytes.fromhex("b48edb19")  # c_P64 V, known L5-TAKE at P64
CTX_PRE = bytes.fromhex("0011223344556677")
CTX_POST = bytes.fromhex("8899aabbccddeeff")  # [0]=0x88 != tail 0x00
assert V not in (CTX_PRE + CTX_POST)
for P, tag in [(64, "P64"), (500, "P500"), (1000, "P1000")]:
    rng = random.Random(6700 + P)
    pre = bytearray(rng.randrange(256) for _ in range(P))
    d, L, tail_byte = 28, 4, 0x00
    pre[P-d-8:P-d] = CTX_PRE
    pre[P-d:P-d+L] = V
    pre[P-d+L:P-d+12] = CTX_POST
    if pre[P-d-1] == pre[P-1]:
        pre[P-1] ^= 0x80
    test = bytearray(V)
    tail = bytearray([tail_byte]) * 1000
    buf = bytes(pre) + bytes(test) + bytes(tail)
    region = bytes(pre) + bytes(test)
    occ = [i for i in range(len(region)-L+1) if region[i:i+L] == V]
    assert occ == [P-d, P], f"x2_{tag}: occ {occ}"
    assert pre[P-d+L] != tail_byte
    p = os.path.join(D, f"x2_{tag}.bin")
    open(p, "wb").write(buf)
    print(f"x2_{tag}: P={P} V={V.hex()} occ={occ} src={len(buf)}")
