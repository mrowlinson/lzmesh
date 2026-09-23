#!/usr/bin/env python3
"""build.py — contest cell builder (own design, no sibling reads).
Random filler + planted equalities + guards + post-P helpers.
"""
import random, os

def gen_filler(N, seed):
    r = random.Random(seed)
    return bytearray(r.randbytes(N))

def pick_island(L, seed):
    r = random.Random(seed ^ 0x9E3779B9)
    return bytes(r.randbytes(L))

def plant_contest(buf, P, dists, L, island=None, seed=0):
    """Plant identical L bytes at P and each Q=P-d. Returns island used."""
    N = len(buf)
    if island is None:
        island = pick_island(L, seed)
    assert len(island) == L
    for d in dists + [0]:
        Q = P - d if d != 0 else P
        assert 0 <= Q and Q + L <= N, f"plant OOB Q={Q} L={L} N={N}"
        buf[Q:Q+L] = island
    return island

def guard_contest(buf, P, dists, L):
    """Break backward/forward extension for each candidate. Best-effort."""
    N = len(buf)
    def tweak(pos, forbid_vals):
        if not (0 <= pos < N): return
        # choose value not in forbid and != current? ensure mismatch
        cur = buf[pos]
        for cand in range(256):
            v = (cur + 1 + cand) % 256
            if v not in forbid_vals:
                buf[pos] = v
                return
    for d in dists:
        Q = P - d
        # backward: buf[Q-1] != buf[P-1]
        if Q - 1 >= 0 and P - 1 >= 0:
            if buf[Q-1] == buf[P-1]:
                tweak(Q-1, {buf[P-1]})
        # forward: buf[Q+L] != buf[P+L]
        if Q + L < N and P + L < N:
            # careful when Q+L == P (L==d): then Q+L is island start, don't tweak island; tweak P+L instead
            if Q + L == P:
                if buf[P] == buf[P+L]:
                    tweak(P+L, {buf[P]})
            else:
                if buf[Q+L] == buf[P+L]:
                    tweak(Q+L, {buf[P+L]})
    # also ensure P-1 vs ...? already covered; ensure island edges distinct from filler beyond?
    # ensure P+L != island[0] when touching? handled above
    # ensure Q-1 distinct for each Q vs P-1 (done)

def plant_helpers(buf, P, L, gap=64):
    """2x d8L16 periodic helpers after P+L, span-disjoint. Returns [(H1,d,L),(H2,d,L)] or []."""
    N = len(buf)
    out = []
    H = P + L + gap
    for k in range(2):
        if H + 16 > N or H - 8 < 0:
            break
        # periodic: H[i]=H-8[i] for i in 0..15
        for i in range(16):
            buf[H+i] = buf[H-8+i]
        # guards: break before and after (best effort)
        if H-8-1 >= 0 and buf[H-8-1] == buf[H-1]:
            buf[H-8-1] = (buf[H-1] + 1) % 256
        if H+16 < N and buf[H+16] == buf[H+8]:
            # H+8 is inside run (since period 8, H+8 == H); break
            buf[H+16] = (buf[H+8] + 1) % 256
        out.append((H, 8, 16))
        H += 64
    return out

def build_contest(N, P, d1, d2, L, seed, helpers=True, island=None):
    buf = gen_filler(N, seed)
    island = plant_contest(buf, P, [d1, d2], L, island=island, seed=seed)
    guard_contest(buf, P, [d1, d2], L)
    helps = []
    if helpers:
        helps = plant_helpers(buf, P, L)
    return buf, island, helps

def lmax_at(buf, P, d):
    """Max forward match length between buf[P:] and buf[P-d:]."""
    N = len(buf)
    Q = P - d
    if Q < 0 or P >= N: return 0
    L = 0
    while P+L < N and Q+L < N and buf[P+L] == buf[Q+L]:
        L += 1
    return L

def ties9_at(buf, P, dmin=1, dmax=None):
    if dmax is None: dmax = P
    ties = []
    for d in range(dmin, min(dmax, P)+1):
        if lmax_at(buf, P, d) >= 9:
            ties.append((d, lmax_at(buf, P, d)))
    return ties

def freshness(buf, P):
    """Check no 9+ match in [P-80,P) covers P. Returns (fresh_bool, coverer_or_None)."""
    N = len(buf)
    for Q in range(max(0, P-80), P):
        # max match starting at Q? need to see if any match at Q extends over P with L>=9
        # brute: for each d<=Q, compute lmax at Q; if Q+lmax > P and lmax>=9 -> covers
        # expensive but N small; optimize: only check d where first 9 bytes match?
        # simple brute for small windows
        for d in range(1, Q+1):
            # quick first-byte filter
            if buf[Q] != buf[Q-d]:
                continue
            # compute lmax at Q,d
            L = 0
            while Q+L < N and Q-d+L < N and buf[Q+L] == buf[Q-d+L]:
                L += 1
                if Q+L > P and L >= 9:
                    return False, (Q, d, L)
                if L > 200: break
    return True, None

if __name__ == "__main__":
    import sys
    # smoke: N300 P200 d12/40 L12 seed1
    buf, isl, h = build_contest(300, 200, 12, 40, 12, seed=1)
    print("helpers", h)
    print("lmax d12", lmax_at(buf, 200, 12), "d40", lmax_at(buf, 200, 40))
    print("ties9", ties9_at(buf, 200)[:10])
    print("fresh", freshness(buf, 200))
    open(sys.argv[1] if len(sys.argv)>1 else "/tmp/x.bin","wb").write(buf)
