#!/usr/bin/env python3
"""gen4_plus1.py — +1 traps: P matches A (len 3), P+1 matches B (len L). Same dist class.
Sweep L in {3..24} to find visibility step (predict step at 8 if L5 +1 probe is 8-gram)."""
import os, random, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "corpus4"
os.makedirs(OUT, exist_ok=True)

def w(name, data: bytes):
    with open(os.path.join(OUT, name), "wb") as f:
        f.write(data)

LO = b"abcdefghijklmnopqrstuvwxyz0123456789"

def build(seed, L, dA=200, dB=150, pre=260):
    assert 3 <= L <= 40
    r = random.Random(seed)
    # srcB: L+1 uppercase bytes
    srcB = bytes(r.randrange(65, 91) for _ in range(L + 1))
    # srcA: 4+ bytes with srcA[1:3]==srcB[0:2], srcA[3]!=srcB[2]
    a0 = r.randrange(65, 91)
    a3 = r.randrange(65, 91)
    while a3 == srcB[2]:
        a3 = r.randrange(65, 91)
    srcA = bytes([a0]) + srcB[0:2] + bytes([a3]) + bytes(r.randrange(65, 91) for _ in range(6))
    # needle: [a0] + srcB[0:L] + cap(!=srcB[L])
    cap = r.randrange(65, 91)
    while cap == srcB[L]:
        cap = r.randrange(65, 91)
    needle = bytes([a0]) + srcB[:L] + bytes([cap])
    # layout: FA(pre) + srcA + FB + srcB + FC + needle + tail
    # P = position of needle start; want P-posA=dA, P-posB=dB
    posA = pre
    P = posA + dA
    posB = P - dB
    assert posB > posA + len(srcA) + 10, (posB, posA, len(srcA))
    fb_len = posB - (posA + len(srcA))
    fc_len = P - (posB + len(srcB))
    assert fc_len >= 10
    FA = bytes(r.choice(LO) for _ in range(pre))
    FB = bytes(r.choice(LO) for _ in range(fb_len))
    FC = bytes(r.choice(LO) for _ in range(fc_len))
    tail = bytes(needle) + bytes(r.choice(LO) for _ in range(60))
    data = FA + srcA + FB + srcB + FC + needle + tail
    # verify
    assert data[P:P+3] == srcA[:3]
    assert data[P+3] != srcA[3]
    assert data[P+1:P+1+L] == srcB[:L]
    assert data[P+1+L] != srcB[L]
    # verify uniqueness: no other len>=3 at P, no len>L... just check len>=3 sets
    def matches(PP, minl=3):
        out = []
        for q in range(max(0, PP-2000), PP):
            ln = 0
            while PP+ln < len(data) and data[PP+ln] == data[q+ln]:
                ln += 1
            if ln >= minl:
                out.append((PP-q, ln))
        return sorted(out, key=lambda x: -x[1])
    mP = matches(P)
    mP1 = matches(P+1)
    ok = (mP == [(dA, 3)] and mP1 == [(dB + 1, L)])
    return data, P, mP, mP1, ok

n_ok = 0
for L in (3, 4, 5, 6, 7, 8, 9, 12, 16, 24):
    for s in range(6):
        data, P, mP, mP1, ok = build(60000 + L * 100 + s, L)
        tag = "ok" if ok else "MULTI"
        if ok:
            n_ok += 1
        w(f"p1_L{L:02d}_s{s}_{tag}.bin", data)
        if not ok:
            print(f"L={L} s={s} P={P} mP={mP} mP1={mP1}")
print("OK-unique:", n_ok)
print("DONE")
