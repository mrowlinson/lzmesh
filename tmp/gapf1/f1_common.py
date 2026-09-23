#!/usr/bin/env python3
"""F1 common: construction helpers + brute-force verification. Own code."""
import sys

def ramp(n, seed=0):
    return bytearray(((i + seed) % 251) + 1 for i in range(n))

def plant(buf, p, d, L):
    assert p - d >= 0 and p + L <= len(buf), f"plant oob p={p} d={d} L={L} n={len(buf)}"
    for i in range(L):
        buf[p + i] = buf[p - d + i]

def force_neq(buf, i, j):
    if 0 <= i < len(buf) and 0 <= j < len(buf) and buf[i] == buf[j]:
        buf[i] = buf[j] ^ 0xFF
        if buf[i] == buf[j]:
            buf[i] = (buf[j] + 1) & 0xFF

def cap_after(buf, p, d, L):
    if p + L < len(buf) and p + L - d >= 0:
        force_neq(buf, p + L, p + L - d)

def cap_before(buf, p, d):
    if p - 1 >= 0 and p - d - 1 >= 0:
        force_neq(buf, p - 1, p - d - 1)

def longest_at(buf, p, min_len=2):
    """brute-force all matches at p. returns list (dist,len) len>=min_len, sorted len desc."""
    n = len(buf); res = []
    if p < 0 or p >= n: return res
    for d in range(1, p + 1):
        if buf[p] != buf[p - d]: continue
        L = 1
        while p + L < n and buf[p + L] == buf[p - d + L]: L += 1
        if L >= min_len: res.append((d, L))
    res.sort(key=lambda t: (-t[1], t[0]))
    return res

def best_excluding(buf, p, exclude_dists, min_len=2):
    for (d, L) in longest_at(buf, p, min_len):
        if d not in exclude_dists: return (d, L)
    return None

def best_including(buf, p, dists, min_len=2):
    for (d, L) in longest_at(buf, p, min_len):
        if d in dists: return (d, L)
    return None

def has_long(buf, p, thr=9, min_len=2):
    r = longest_at(buf, p, min_len)
    return r[0] if r and r[0][1] >= thr else None

def plant_challenger(buf, p, L0, q, L1, D1):
    """M0 at [p,p+L0) already planted. Plant challenger at q len L1 dist D1.
    Overlap bytes [q,p+L0): set SOURCE to match region (M0 tail).
    Tail [p+L0,q+L1): set REGION to match source. Requires D1 > overlap_len
    to avoid source-over-M0 corruption. Returns True ok / False infeasible."""
    n = len(buf)
    if q - D1 < 0 or q + L1 > n: return False
    ov_len = max(0, (p + L0) - q)
    if D1 <= ov_len: return False
    for i in range(q, q + L1):
        s = i - D1
        if i < p + L0:
            buf[s] = buf[i]
        else:
            buf[i] = buf[s]
    return True

def setup_match(buf, ps, Ds, Ls=11):
    """plant isolated setup match. caller caps/positions. returns ps."""
    plant(buf, ps, Ds, Ls)
    cap_after(buf, ps, Ds, Ls)
    cap_before(buf, ps, Ds)
    return ps

def plant_challenger_adapt(buf, p, L0, q, L1, D1):
    """Second challenger: region already owned (M0 tail or prior challenger tail).
    Set SOURCE = existing region bytes for the whole range; region untouched."""
    n = len(buf)
    if q - D1 < 0 or q + L1 > n: return False
    for i in range(q, q + L1):
        buf[i - D1] = buf[i]
    return True

class Void(Exception):
    pass
