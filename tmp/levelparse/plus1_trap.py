#!/usr/bin/env python3
"""Plus1 trap: p 9@far-expensive vs q 5@near-cheap. L9 defers (full finds 5), L5 takes p (single misses 5)?"""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/levelparse")
from trap_gen import compare
import random

def plus1_trap(seed=9000, p_len=9, q_len=5, far_dist=2000, near_dist=30):
    random.seed(seed)
    anchor=(b"PLUS1TRAP12345"*25)[:300]
    # Need: at p, p_len bytes match far_dist back; at p+1, q_len bytes match near_dist back.
    # Layout: anchor + prefix + F (p_len) + ... + N (q_len) + ... + p (p_len) + suffix, where:
    # p at Pp, F at Pp-far_dist, N at (Pp+1)-near_dist.
    # So Fpos = Pp - far_dist, Npos = Pp+1 - near_dist.
    # Choose Pp = len(anchor)+len(prefix)+... Let's build sequentially:
    # anchor300 + prefix100 + F(p_len) + gapA + N(q_len) + gapB + p(p_len) + suffix
    # Pp = 300+100+p_len+len(gapA)+q_len+len(gapB)
    # Fpos=400, Npos=400+p_len+len(gapA)
    # far_dist = Pp - Fpos = p_len+len(gapA)+q_len+len(gapB) ??? Wait Pp-Fpos = (400+p_len+gapA+q_len+gapB) - 400 = p_len+gapA+q_len+gapB = far_dist -> gapA+gapB = far_dist - p_len - q_len.
    # near_dist = (Pp+1) - Npos = (400+p_len+gapA+q_len+gapB+1) - (400+p_len+gapA) = q_len+gapB+1 = near_dist -> gapB = near_dist - q_len -1.
    # Then gapA = far_dist - p_len - q_len - gapB.
    gapB=near_dist - q_len - 1
    gapA=far_dist - p_len - q_len - gapB
    if gapB<5 or gapA<5:
        print(f"seed={seed} gaps negative gapA={gapA} gapB={gapB}, skip")
        return None
    prefix=bytes(random.randrange(256) for _ in range(100))
    # Patterns: P (p_len) random, Q (q_len) = P[1:1+q_len]? Since q at p+1 shares bytes with p (overlap): p = X + ..., q = p[1:1+q_len].
    # p = X (1 byte) + Q (q_len) + rest (p_len-1-q_len)? For p_len=9, q_len=5: p = X + Q(5) + R(3). q = Q(5).
    # F must equal p (p_len): F = X+Q+R.
    # N must equal q (q_len): N = Q.
    # So choose X random, Q random (q_len), R random (p_len-1-q_len).
    X=bytes([random.randrange(256)])
    Q=bytes(random.randrange(256) for _ in range(q_len))
    Rlen=p_len-1-q_len
    if Rlen<0:
        print(f"p_len {p_len} < 1+q_len {q_len}, need p longer than q+1 for overlap shape, trying non-overlap")
        # Non-overlap: p and q distinct (p+1's match doesn't overlap p's? Actually q at p+1 always overlaps p's bytes (p[1:]).
        # If q_len > p_len-1, q extends beyond p. That's okay (q longer than p remainder).
        # For q shorter than p, q is prefix of p[1:]. So Q must equal p[1:1+q_len]. So p = X+Q+... (if p longer) or p = X+Q[:p_len-1] (if p shorter than 1+q).
        # For p_len=9, q_len=5: p = X+Q+R(3). Good (Rlen=3).
        return None
    R=bytes(random.randrange(256) for _ in range(Rlen)) if Rlen>0 else b""
    P=X+Q+R  # p_len bytes
    assert len(P)==p_len
    F=P
    N=Q
    gapA_b=bytes(random.randrange(256) for _ in range(gapA))
    gapB_b=bytes(random.randrange(256) for _ in range(gapB))
    # Ensure no accidental extension:
    # p's match limited to p_len: byte after F (gapA[0]) != byte after p (suffix[0] or p's next? p followed by suffix. Actually p (P) at Pp, followed by suffix. F at Fpos, followed by gapA. After p_len, compare suffix[0] vs gapA[0]. Ensure differ.
    suffix=bytes(random.randrange(256) for _ in range(60))
    while gapA_b[0]==suffix[0]:
        gapA_b=bytes([random.randrange(256)])+gapA_b[1:]
    # q's match limited to q_len: q at Pp+1 (Q), followed by R + suffix. N at Npos (Q), followed by gapB. After q_len, compare R[0] (if Rlen>0 else suffix[0]) vs gapB[0]. Ensure differ.
    q_next=R[0] if Rlen>0 else suffix[0]
    while gapB_b[0]==q_next:
        gapB_b=bytes([random.randrange(256)])+gapB_b[1:]
    # Also ensure p's first 8 hash doesn't accidentally match N (causing alternative match at p)? p's first 8 = X+Q[:7] (if p_len>=8). N=Q (5 bytes). First 8 of p vs N+gapB? Unlikely (random). Ignore.
    data=anchor+prefix+F+gapA_b+N+gapB_b+P+suffix
    Pp=len(anchor+prefix+F+gapA_b+N+gapB_b)
    Fpos=len(anchor+prefix)
    Npos=len(anchor+prefix+F+gapA_b)
    assert Pp-Fpos==far_dist, f"{Pp-Fpos}!={far_dist}"
    assert (Pp+1)-Npos==near_dist, f"{(Pp+1)-Npos}!={near_dist}"
    print(f"seed={seed} p {p_len}@{far_dist} q {q_len}@{near_dist} Pp={Pp} gapA={gapA} gapB={gapB}")
    print(f"  P={P.hex()} Q={Q.hex()} X={X.hex()}")
    r=compare(data,f"plus1-s{seed}-p{p_len}@{far_dist}-q{q_len}@{near_dist}")
    return r

if __name__=="__main__":
    for s in [9000,9001,9002]:
        plus1_trap(s, p_len=9, q_len=5, far_dist=2000, near_dist=30)
        print()
    plus1_trap(9010, p_len=9, q_len=4, far_dist=2000, near_dist=30)
    print()
    plus1_trap(9011, p_len=8, q_len=5, far_dist=1000, near_dist=20)
