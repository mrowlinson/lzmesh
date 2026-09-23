#!/usr/bin/env python3
"""gen_contested.py — build contested-match inputs for am3contested probe.
Construction uses union-find over byte positions to enforce exact equalities.
Filler = deterministic LCG, guards forced distinct. All local, no wall crossing.
"""
import os, random, struct

OUT = os.path.dirname(os.path.abspath(__file__))

def lcg_fill(n, seed=0x1234):
    a, c, m = 1103515245, 12345, 1 << 31
    x = seed
    b = bytearray(n)
    for i in range(n):
        x = (a * x + c) % m
        b[i] = (x >> 16) & 0xFF
    # avoid long runs / accidental 9-matches: break any 4-in-a-row
    for i in range(3, n):
        if b[i] == b[i-1] == b[i-2] == b[i-3]:
            b[i] ^= 0x5A
    return b

def build_equal_contest(N, P, dlist, L, seed=0x1234, guard_seed=0):
    """Equal-length contest: s[P:P+L]==s[P-d:P-d+L] for all d in dlist.
    Returns bytearray. Guards: left (P-1 vs sources-1 all distinct),
    right (P+L vs sources+L distinct from match continuation)."""
    assert P - max(dlist) >= 1, "need room for farthest source + left guard"
    assert P + L < N, "need room for right guard"
    buf = lcg_fill(N, seed)
    # union-find
    parent = list(range(N))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb: parent[rb] = ra
    for d in dlist:
        for k in range(L):
            union(P + k, P - d + k)
    # assign pattern bytes per class in order of appearance at C (P..P+L-1)
    rnd = random.Random(0xA0 + guard_seed)
    pat = bytes(rnd.randrange(1, 256) for _ in range(L))
    # map root -> byte; walk C positions in order, but overlapping classes share
    root_byte = {}
    for k in range(L):
        r = find(P + k)
        if r not in root_byte:
            # pick next pattern byte that doesn't accidentally equal filler guards?
            # just use pat[k]
            root_byte[r] = pat[k]
    # apply to all members of contested span
    span = set()
    for d in dlist:
        for k in range(L):
            span.add(P - d + k)
    for k in range(L):
        span.add(P + k)
    for idx in span:
        buf[idx] = root_byte[find(idx)]
    # left guards: ONLY at positions outside contested span (else breaks equalities).
    # s[P-1] is often inside a small-d source copy -> leave constrained, force the
    # source-side guards (P-d-1) distinct from it instead.
    span_guards = set(span)
    left_positions = [P - d - 1 for d in dlist]  # P-1 itself stays constrained
    used = {buf[P - 1]}  # source guards must differ from constrained s[P-1]
    for lp in left_positions:
        if lp < 0 or lp in span_guards:
            continue
        for cand in range(256):
            v = (buf[lp] + cand * 37 + 11) & 0xFF
            if v not in used:
                buf[lp] = v; used.add(v); break
    # right cap: s[P+L] must differ from every s[P-d+L]. P+L is always outside
    # all spans (current ends at P+L-1, sources end earlier) -> always free.
    # Change the CURRENT side, never the source side (source may overlap current).
    src_next = {buf[P - d + L] for d in dlist if 0 <= P - d + L < N}
    if buf[P + L] in src_next:
        for cand in range(1, 256):
            v = (buf[P + L] + cand * 53) & 0xFF
            if v not in src_next:
                buf[P + L] = v
                break
    return buf

def build_tradeoff(N, P, d_near, L_near, d_far, L_far, seed=0x1234):
    """Longer-near vs shorter-far (or vice versa). Shared prefix min(L), extra only longer."""
    assert P - max(d_near, d_far) >= 1 and P + max(L_near, L_far) < N
    buf = lcg_fill(N, seed)
    parent = list(range(N))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb: parent[rb] = ra
    Lo = min(L_near, L_far)
    for k in range(Lo):
        union(P + k, P - d_near + k)
        union(P + k, P - d_far + k)
    if L_near > L_far:
        for k in range(L_far, L_near):
            union(P + k, P - d_near + k)
    elif L_far > L_near:
        for k in range(L_near, L_far):
            union(P + k, P - d_far + k)
    rnd = random.Random(0xB0)
    Lmax = max(L_near, L_far)
    pat = bytes(rnd.randrange(1, 256) for _ in range(Lmax))
    root_byte = {}
    for k in range(Lmax):
        r = find(P + k)
        if r not in root_byte:
            root_byte[r] = pat[k]
    span = set(P + k for k in range(Lmax))
    for k in range(L_near): span.add(P - d_near + k)
    for k in range(L_far): span.add(P - d_far + k)
    for idx in span:
        buf[idx] = root_byte[find(idx)]
    # left guards: only outside span; P-1 stays constrained
    used = {buf[P - 1]}
    for lp in (P - d_near - 1, P - d_far - 1):
        if 0 <= lp < N and lp not in span and buf[lp] in used:
            for cand in range(1, 256):
                v = (buf[lp] + cand * 61) & 0xFF
                if v not in used:
                    buf[lp] = v
                    break
        used.add(buf[lp] if 0 <= lp < N else -1)
    # right caps
    if L_near != L_far:
        if L_near < L_far:
            d_short, L_short = d_near, L_near
            d_long, L_long = d_far, L_far
        else:
            d_short, L_short = d_far, L_far
            d_long, L_long = d_near, L_near
        # break short: need s[P-d_short+L_short] != s[P+L_short].
        # s[P+L_short] constrained (inside longer). Change source side iff free.
        sp = P - d_short + L_short
        if buf[sp] == buf[P + L_short] and sp not in span:
            buf[sp] ^= 0xFF
            if buf[sp] == buf[P + L_short]:
                buf[sp] ^= 0x01
        # cap long: s[P+L_long] always free -> change current side
        if buf[P + L_long] == buf[P - d_long + L_long]:
            for cand in range(1, 256):
                v = (buf[P + L_long] + cand * 53) & 0xFF
                if v != buf[P - d_long + L_long]:
                    buf[P + L_long] = v
                    break
    else:
        src_next = {buf[P - d + L_near] for d in (d_near, d_far)}
        if buf[P + L_near] in src_next:
            for cand in range(1, 256):
                v = (buf[P + L_near] + cand * 53) & 0xFF
                if v not in src_next:
                    buf[P + L_near] = v
                    break
    return buf

def verify(buf, P, dlist, L):
    """Return actual match lengths at P for each d + full tie list (d 1..P)."""
    N = len(buf)
    def mlen(d):
        k = 0
        while P + k < N and P - d + k >= 0 and buf[P+k] == buf[P-d+k]:
            k += 1
        return k
    got = {d: mlen(d) for d in dlist}
    # full tie scan for equal-L claims
    ties = [d for d in range(1, min(P+1, 129)) if mlen(d) >= L]
    return got, ties

if __name__ == "__main__":
    # self-test: build one of each, verify
    for (d1, d2) in [(1,9),(2,10),(4,20),(8,40)]:
        for L in [9, 16, 32]:
            b = build_equal_contest(300, 200, [d1, d2], L)
            got, ties = verify(b, 200, [d1, d2], L)
            print(f"eq d=({d1},{d2}) L={L} got={got} ties1..128={ties[:12]}{'...' if len(ties)>12 else ''} nties={len(ties)}")
    print("--- tradeoff ---")
    b = build_tradeoff(300, 200, 4, 20, 40, 12)
    got, _ = verify(b, 200, [4, 40], 1)
    print(f"trade near4x20 far40x12 got={got}")
    b = build_tradeoff(300, 200, 4, 12, 40, 20)
    got, _ = verify(b, 200, [4, 40], 1)
    print(f"trade near4x12 far40x20 got={got}")
    print("--- triple ---")
    b = build_equal_contest(300, 200, [4, 20, 40], 16)
    got, ties = verify(b, 200, [4, 20, 40], 16)
    print(f"triple got={got} ties={ties[:12]} nties={len(ties)}")
