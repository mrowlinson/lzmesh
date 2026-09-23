#!/usr/bin/env python3
# gen.py — l1fast-A miss grid inputs. Deterministic. Terse.
# Cells: L in {4,8,16} x d in {1,28,1024,65536} = 12 inputs WITH planted match.
# Layout: pre(P random) + test(L copy at distance d) + tail(compressible, forces comp block).
# Guards: no backward extension (pre[P-d-1] != pre[P-1]), no forward extension (pre[P-d+L] != tail[0]).
import random, os, sys
OUT = os.path.dirname(os.path.abspath(__file__))
LS = [4,8,16]
DS = [1,28,1024,65536]
DSEED = {1:1, 28:2, 1024:3, 65536:4}
def gen_one(L,d):
    seed = 5000 + L*10 + DSEED[d]
    r = random.Random(seed)
    if d == 1:
        P, Z = 500, 1000
        pre = bytearray(r.randrange(256) for _ in range(P))
        X = 0x5A
        pre[P-1] = X
        if pre[P-2] == X:
            pre[P-2] ^= 0xFF
            if pre[P-2] == X: pre[P-2] = (X+1)&0xFF
        test = bytes([X])*L
        tail = b'AB'*(Z//2)
        src_off = P-1
    elif d == 28:
        P, Z = 500, 1000
        pre = bytearray(r.randrange(256) for _ in range(P))
        s = P-d
        if pre[s-1] == pre[P-1]:
            pre[s-1] ^= 0x01
            if pre[s-1] == pre[P-1]: pre[s-1] ^= 0x02
        if pre[s+L] == 0x00:
            pre[s+L] = 0x01
        test = bytes(pre[s:s+L])
        tail = bytes(Z)
        src_off = s
    elif d == 1024:
        P, Z = 1500, 1000
        pre = bytearray(r.randrange(256) for _ in range(P))
        s = P-d
        if pre[s-1] == pre[P-1]:
            pre[s-1] ^= 0x01
            if pre[s-1] == pre[P-1]: pre[s-1] ^= 0x02
        if pre[s+L] == 0x00:
            pre[s+L] = 0x01
        test = bytes(pre[s:s+L])
        tail = bytes(Z)
        src_off = s
    elif d == 65536:
        P, Z = 65536, 10000
        pre = bytearray(r.randrange(256) for _ in range(P))
        s = 0
        if pre[L] == 0x00:
            pre[L] = 0x01
        test = bytes(pre[s:s+L])
        tail = bytes(Z)
        src_off = s
    else:
        raise ValueError(d)
    data = bytes(pre) + test + tail
    fn = f"cell_L{L}_d{d}.bin"
    with open(os.path.join(OUT, fn), "wb") as f:
        f.write(data)
    print(f"{fn} src={len(data)} P={P} L={L} d={d} src_off={src_off} test_off={P} test={test.hex()} tail0={tail[:4].hex()} seed={seed}")
    return fn
def main():
    for L in LS:
        for d in DS:
            gen_one(L,d)
if __name__ == "__main__":
    main()
