#!/usr/bin/env python3
"""y4: bytes-div attribution — divruns base/o + tc2n/o, prefix plen curve."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
ob, bb, nb = enc(OP, d), enc(PB, d), enc(TC2, d)

def divruns(a, b):
    runs = []
    i = 0
    L = max(len(a), len(b))
    while i < L:
        x = a[i] if i < len(a) else None
        y = b[i] if i < len(b) else None
        if x != y:
            j = i
            while j < L and ((a[j] if j < len(a) else None) != (b[j] if j < len(b) else None)):
                j += 1
            runs.append((i, j - 1, j - i))
            i = j
        else:
            i += 1
    return runs

print(f"lens o/b/n: {len(ob)}/{len(bb)}/{len(nb)}")
print("base-vs-o divruns:", divruns(ob, bb))
print("tc2n-vs-o divruns:", divruns(ob, nb))
print("tc2n-vs-base divruns:", divruns(bb, nb))

print("prefix plen curve d(n)=len_n-narrow minus base, takes-ndiv:")
for n in (350, 360, 400, 500, 700, 800, 1000, 1263, 1300, 1500, 2000, 3000, 4095):
    dd = d[:n]
    oo, pp, nn = enc(OP, dd), enc(PB, dd), enc(TC2, dd)
    ott, _ = mb_takes(oo); btt, _ = mb_takes(pp); ntt, _ = mb_takes(nn)
    print(f"  n={n}: o={len(oo)} b={len(pp)} n={len(nn)} d(n-b)={len(nn)-len(pp)} "
          f"bd={ndivs(ott,btt)} nd={ndivs(ott,ntt)} bfd={firstdivs(ott,btt,3)} nfd={firstdivs(ott,ntt,3)}")
