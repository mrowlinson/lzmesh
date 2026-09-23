#!/usr/bin/env python3
"""gen2b.py — build rep-minima inputs: base + filler news + setup 4x new + test + tail.
Writes <name>.bin + prints manifest line. Deterministic per (seed).
Usage: gen2b.py <name> <slot 0..3> <L> <nfiller> <seed>
slot->Dt: 0:32 1:28 2:24 3:20. setup order D20,D24,D28,D32 -> rb [32,28,24,20].
"""
import random
import sys

DT = [32, 28, 24, 20]

def longest_at(data, P, D, cap=64):
    n = len(data)
    L = 0
    while L < cap and P + L < n and data[P + L] == data[P - D + L]:
        L += 1
    return L

def max_competitor(data, P, D_own, L_own):
    """max match length at P over all D' != D_own (D' in 1..P). cap at L_own."""
    best = (0, 0)
    n = len(data)
    for D in range(1, P + 1):
        if D == D_own:
            continue
        L = 0
        while L < L_own and P + L < n and data[P + L] == data[P - D + L]:
            L += 1
        if L > best[0]:
            best = (L, D)
            if L >= L_own:
                break
    return best  # (len, dist); len>=L_own means not strictly longest

def place_match(data, rng, D, L, gap_lo=0, gap_hi=2, prev_fwd=None):
    """append gap+match. returns (P, gap). raises Retry on back-ext clash."""
    P_try = len(data)
    gap = rng.randint(gap_lo, gap_hi)
    for _ in range(4):
        P = P_try + gap
        src_prev = data[P - D - 1] if P - D - 1 >= 0 else None
        if gap == 0:
            if data[P - 1] == src_prev:
                gap = 1
                continue
            if prev_fwd is not None and data[P - D] == prev_fwd:
                gap = 1
                continue
            break
        else:
            break
    else:
        raise Retry("backext")
    P = P_try + gap
    gb = []
    for i in range(gap):
        v = rng.randrange(256)
        if i == 0 and prev_fwd is not None:
            while v == prev_fwd:
                v = rng.randrange(256)
        if i == gap - 1 and (P - D - 1) >= 0:
            while v == data[P - D - 1]:
                v = rng.randrange(256)
        gb.append(v)
    data.extend(gb)
    P = len(data)
    data.extend(data[P - D:P - D + L])
    # forward byte of THIS match (for next gap's first byte)
    fwd = data[P - D + L] if (P - D + L) < len(data) else None
    return P, gap, fwd

class Retry(Exception):
    pass

def build(slot, L, nfiller, seed):
    rng = random.Random(seed)
    Dt = DT[slot]
    data = bytearray(rng.randrange(256) for _ in range(600))
    # filler: disjoint base windows -> sources unique, competitors ~impossible
    Ds = set()
    fwd = None
    slot = 0
    for i in range(nfiller):
        Lf = rng.randint(10, 16)
        if slot + Lf > 600:
            raise Retry("filler-slots")
        gap = rng.randint(1, 2)  # >=1: D strictly increasing -> distinct
        P = len(data) + gap
        D = P - slot
        if D in Ds or D < 40:
            raise Retry("filler-D")
        Ds.add(D)
        P, g, fwd = place_match(data, rng, D, Lf, gap, gap, fwd)
        slot += Lf
        if longest_at(data, P, D, Lf + 1) != Lf:
            raise Retry(f"filler-longest {i}")
        cl, cd = max_competitor(data, P, D, Lf)
        if cl >= Lf:
            raise Retry(f"filler-comp {i} L{cl}@{cd}")
    # setup 4x new
    for D in (20, 24, 28, 32):
        P, g, fwd = place_match(data, rng, D, 16, 1, 2, fwd)
        if longest_at(data, P, D, 17) != 16:
            raise Retry(f"setup-longest D{D}")
        cl, cd = max_competitor(data, P, D, 16)
        if cl >= 16:
            raise Retry(f"setup-comp D{D} L{cl}@{cd}")
    # test: ties at LARGER D harmless (encoder picks Dt, verified 12 cells).
    # SMALLER-D competitors steal (MEASURED: L3@16 beat L4@20) -> veto any
    # L'>=2 at D'<Dt. Also veto strictly-longer anywhere.
    P_test = None
    for _ in range(12):
        P, g, fwd2 = place_match(data, rng, Dt, L, 0, 1, fwd)
        if longest_at(data, P, Dt, L + 1) != L:
            del data[P:]
            continue
        cl, cd = max_competitor(data, P, Dt, L + 1)
        if cl > L:
            del data[P:]
            continue
        small = 0
        nn = len(data)
        for Dd in range(1, Dt):
            q = 0
            while q < 3 and P + q < nn and data[P + q] == data[P - Dd + q]:
                q += 1
            if q > small:
                small = q
        if small >= 2:
            del data[P:]
            continue
        P_test = P
        fwd = fwd2
        break
    if P_test is None:
        raise Retry("test-place")
    maxcomp = max_competitor(data, P_test, Dt, L + 1)
    # tail 16B, first byte != forward-src (anti forward-extend of test)
    fwd_src = data[P_test - Dt + L]
    tail = []
    for i in range(16):
        v = rng.randrange(256)
        if i == 0:
            while v == fwd_src:
                v = rng.randrange(256)
        tail.append(v)
    data.extend(tail)
    # re-verify test longest now tail present (forward broken by tail[0])
    if longest_at(data, P_test, Dt, L + 1) != L:
        raise Retry("test-fwd")
    return bytes(data), {"P_test": P_test, "Dt": Dt, "L": L, "slot": slot,
                         "maxcomp": maxcomp, "in_len": len(data)}

def main():
    name, slot, L, nf, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    for attempt in range(30):
        try:
            blob, m = build(slot, L, nf, seed + attempt * 100003)
            open(name + ".bin", "wb").write(blob)
            print(f"GEN {name} seed={seed + attempt*100003} P_test={m['P_test']} Dt={m['Dt']} L={m['L']} in_len={m['in_len']} maxcomp=L{m['maxcomp'][0]}@D{m['maxcomp'][1]}")
            return 0
        except Retry as e:
            last = e
            continue
    print(f"GEN-FAIL {name}: {last}")
    return 1

if __name__ == "__main__":
    sys.exit(main())
