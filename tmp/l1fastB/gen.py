#!/usr/bin/env python3
# l1fastB gen: deterministic cells for (4,28) miss forensics. Black-box inputs only.
import random, sys, os

D = os.path.dirname(os.path.abspath(__file__))

def rand_pre(rng, n):
    return bytearray(rng.randrange(256) for _ in range(n))

def build_cell(name, seed, P, L, d, tail_len=1000, tail_byte=0x00, decoys=()):
    # decoys: tuple of extra distances di; each pre[P-di:P-di+L] forced == test pattern V
    rng = random.Random(seed)
    pre = rand_pre(rng, P)
    V = bytes(pre[P-d:P-d+L])  # source content defines test pattern
    # guards: cap match length at L on both sides of source copy
    # byte after source != tail_byte (byte after test); byte before source != byte before test
    if pre[P-d+L] == tail_byte:
        pre[P-d+L] ^= 0xFF
        if pre[P-d+L] == tail_byte:
            pre[P-d+L] = (tail_byte + 1) & 0xFF
    if pre[P-d-1] == pre[P-1]:
        pre[P-d-1] ^= 0x80
    for di in decoys:
        pre[P-di:P-di+L] = V
        if pre[P-di+L] == tail_byte:
            pre[P-di+L] = (tail_byte + 1) & 0xFF
            if pre[P-di+L] == V[0] and L > 0:
                pre[P-di+L] ^= 0x40
    test = bytearray(V)
    tail = bytearray([tail_byte]) * tail_len
    buf = bytes(pre) + bytes(test) + bytes(tail)
    # verify occurrence counts of V in pre+test region
    region = bytes(pre) + bytes(test)
    occ = [i for i in range(len(region)-L+1) if region[i:i+L] == V]
    expect = sorted([P-d] + [P-di for di in decoys] + [P])
    assert occ == expect, f"{name}: occ {occ} != expect {expect}"
    # verify capped length: byte after each occurrence (except test, followed by tail) differs from follower
    # test follower = tail_byte; source/decoy followers forced != tail_byte above
    p = os.path.join(D, name + ".bin")
    with open(p, "wb") as f:
        f.write(buf)
    print(f"{name}: seed={seed} P={P} L={L} d={d} decoys={list(decoys)} src={src_len(buf)} V={V.hex()} occ={occ}")
    return p

def src_len(b):
    return len(b)

CELLS = []
# (a) d-neighborhood L4 x d in 20,24,26,28,30,32,36 (P=500, seed 61xx)
for i, d in enumerate([20,24,26,28,30,32,36]):
    CELLS.append((f"a_L4_d{d}", 6100+d, 500, 4, d, ()))
# (b) L-neighborhood L in 3,5,6 x d28
for L in [3,5,6]:
    CELLS.append((f"b_L{L}_d28", 6200+L, 500, L, 28, ()))
# (c) position: P early/mid/late (64/500/1000), tail 500 for P1000 keep single-block-ish
CELLS.append(("c_P64", 6301, 64, 4, 28, ()))
CELLS.append(("c_P500", 6302, 500, 4, 28, ()))
CELLS.append(("c_P1000", 6303, 1000, 4, 28, ()))
# (d) crowding: (4,28)+N decoys N=1..8, P=600, decoy d in 64..512 step 64
DD = [64,128,192,256,320,384,448,512]
for N in range(1, 9):
    CELLS.append((f"d_N{N}", 6400+N, 600, 4, 28, tuple(DD[:N])))

if __name__ == "__main__":
    only = sys.argv[1:] or None
    for (name, seed, P, L, d, dec) in CELLS:
        if only and name not in only:
            continue
        build_cell(name, seed, P, L, d, decoys=dec)
