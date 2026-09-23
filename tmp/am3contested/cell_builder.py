#!/usr/bin/env python3
"""cell_builder.py — contest + helpers-after-P inputs with span checks.
Contest span: [P-dmax, P+L+1]. Helpers placed after contest end. All spans disjoint.
Incidental scan classifies structural (Q in contest span) vs accidental.
"""
import sys
sys.path.insert(0, '.')
from gen_contested import lcg_fill
import random

def plant_equalities(buf, groups, pat_seed):
    """groups: list of lists of positions that must be equal. Assign pattern bytes."""
    N = len(buf)
    parent = list(range(N))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb: parent[rb] = ra
    for g in groups:
        for x in g[1:]:
            union(g[0], x)
    rnd = random.Random(pat_seed)
    # order classes by first appearance in groups order
    root_byte = {}
    order = []
    for g in groups:
        for x in g:
            r = find(x)
            if r not in root_byte:
                root_byte[r] = rnd.randrange(1, 256)
                order.append(r)
    span = set(x for g in groups for x in g)
    for idx in span:
        buf[idx] = root_byte[find(idx)]
    return span

def build_cell(N, P, dlist, L, seed=0x1234, helpers=((8, 16), (8, 16))):
    """Returns (buf, meta). Helpers auto-placed after contest end."""
    assert P - max(dlist) >= 1 and P + L + 1 < N
    buf = lcg_fill(N, seed)
    # contest groups
    groups = [[P + k] + [P - d + k for d in dlist] for k in range(L)]
    cspan = plant_equalities(buf, groups, 0xA0 + (seed & 0xFF))
    cspan_full = set(range(P - max(dlist) - 1, P + L + 2))  # incl guards
    # right cap: s[P+L] free? P+L may be in cspan if overlap (d small, L large)? P+L > P+L-1 (current end) so outside current;
    # sources end at P-d+L-1 < P+L. Always outside. Safe.
    src_next = {buf[P - d + L] for d in dlist}
    if buf[P + L] in src_next:
        for cand in range(1, 256):
            v = (buf[P + L] + cand * 53) & 0xFF
            if v not in src_next:
                buf[P + L] = v
                break
    # left guards: P-d-1 outside cspan only
    used = {buf[P - 1]}
    for d in dlist:
        lp = P - d - 1
        if lp >= 0 and lp not in cspan and buf[lp] in used:
            for cand in range(1, 256):
                v = (buf[lp] + cand * 37) & 0xFF
                if v not in used:
                    buf[lp] = v
                    break
        used.add(buf[lp])
    # helpers after contest
    hend = P + L + 1
    hspans = []
    hps = []
    Hp = None
    for hi, (dh, Lh) in enumerate(helpers):
        Hp = (hend + dh + 4) if hi == 0 else (Hp + Lh_prev + 12)
        Hp_needed = Hp
        assert Hp_needed - dh - 1 > hend, f"helper {hi} source overlaps contest"
        assert Hp_needed + Lh + 1 < N, f"helper {hi} exceeds N"
        hg = [[Hp_needed + k, Hp_needed - dh + k] for k in range(Lh)]
        hspan = plant_equalities(buf, hg, 0xC0 + hi * 17 + (seed & 0xFF))
        # caps: right s[Hp+Lh] vs s[Hp-dh+Lh]; change current side (always free? Hp+Lh outside all? yes, beyond)
        if buf[Hp_needed + Lh] == buf[Hp_needed - dh + Lh]:
            buf[Hp_needed + Lh] ^= 0x5A
            if buf[Hp_needed + Lh] == buf[Hp_needed - dh + Lh]:
                buf[Hp_needed + Lh] ^= 0x01
        # left: Hp-dh-1 if outside all spans
        lp = Hp_needed - dh - 1
        if lp not in cspan and all(lp not in s for s in hspans):
            if buf[lp] == buf[Hp_needed - 1]:
                buf[lp] ^= 0xA5
        hspans.append(set(range(Hp_needed - dh - 1, Hp_needed + Lh + 2)))
        hps.append((Hp_needed, dh, Lh))
        Lh_prev = Lh
    meta = {"contest_span": sorted(cspan_full), "helpers": hps, "N": N, "P": P,
            "dlist": dlist, "L": L, "seed": seed}
    return buf, meta

def mlen(buf, P, d):
    N = len(buf); k = 0
    while P + k < N and P - d + k >= 0 and buf[P + k] == buf[P - d + k]:
        k += 1
    return k

def scan_incidentals(buf, P, dlist, L, meta, minlen=9, dmax=64, back=80):
    """Positions Q in [P-back, P) with a match len>=minlen covering P (Q+len>P).
    Classify structural (Q in contest span) vs accidental."""
    N = len(buf)
    cset = set(meta["contest_span"])
    hset = set()
    for (Hp, dh, Lh) in meta["helpers"]:
        hset.update(range(Hp - dh - 1, Hp + Lh + 2))
    out = []
    for Q in range(max(1, P - back), P):
        best = 0; bestd = 0
        for d in range(1, min(Q + 1, dmax + 1)):
            m = mlen(buf, Q, d)
            if m > best:
                best = m; bestd = d
        if best >= minlen and Q + best > P:
            cls = "structural" if Q in cset else ("helper" if Q in hset else "accidental")
            out.append({"Q": Q, "d": bestd, "len": best, "class": cls})
    return out

def ties_at(buf, P, L, dmax=None):
    N = len(buf)
    if dmax is None: dmax = P
    ties = []
    for d in range(1, min(P + 1, dmax + 1)):
        if mlen(buf, P, d) >= L:
            ties.append(d)
    return ties

def earliest_tie(buf, P, dlist, L, minlen=9):
    """Earliest Q in contest span with >=2 distances (len>=minlen)."""
    qs = []
    for Q in range(max(1, P - max(dlist) - 1), P + 1):
        ds = [d for d in range(1, min(Q + 1, 129)) if mlen(buf, Q, d) >= minlen]
        if len(ds) >= 2:
            qs.append((Q, ds[:8], len(ds)))
    return qs[:6]

if __name__ == "__main__":
    for (d1, d2) in [(1, 9), (2, 10), (4, 20), (8, 40)]:
        for L in [9, 16, 32]:
            b, m = build_cell(300, 200, [d1, d2], L)
            got = {d: mlen(b, 200, d) for d in [d1, d2]}
            ties = ties_at(b, 200, L)
            inc = scan_incidentals(b, 200, [d1, d2], L, m)
            et = earliest_tie(b, 200, [d1, d2], L)
            print(f"d=({d1},{d2}) L={L} got={got} ties={ties} ninc={len(inc)} "
                  f"inc_classes={[i['class'] for i in inc][:6]} earliest={et[:2]}")
    print("--- aux clean ---")
    for (d1, d2) in [(9, 40), (12, 40), (16, 48)]:
        for L in [9, 12, 16]:
            if L > 20: continue
            b, m = build_cell(300, 200, [d1, d2], L)
            got = {d: mlen(b, 200, d) for d in [d1, d2]}
            ties = ties_at(b, 200, L)
            inc = scan_incidentals(b, 200, [d1, d2], L, m)
            print(f"d=({d1},{d2}) L={L} got={got} ties={ties} ninc={len(inc)}")
