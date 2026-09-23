#!/usr/bin/env python3
"""gen_crowd.py — own generators for hash-crowding tests. No repo contact.
Layouts put N same-hash candidates before a query matching exactly one long.
"""
import random
import sys
import os

def rand_bytes(rng, n):
    return bytes(rng.randrange(256) for _ in range(n))

def gen_single(N, target_idx, fill_len, total_pad, seed, prefix_len=8, match_len=41,
               gap_lo=32, gap_hi=128):
    """N candidates share prefix_len bytes; query matches target for match_len.
    Others match query for prefix_len only (8B unprofitable / 3B control).
    Returns (data, info dict with candidate offs, query off)."""
    rng = random.Random(seed)
    P = b'HASHME!!'[:prefix_len] if prefix_len <= 8 else (b'HASHME!!' + b'X'*(prefix_len-8))
    if prefix_len == 3:
        P = b'HSH'
    # distinct next-bytes: target gets 0xAA, others get distinct != 0xAA
    tbyte = 0xAA
    others = []
    v = 1
    for _ in range(N):
        while v == tbyte or v in others:
            v = (v + 1) % 256
            if v == 0: v = 1
        others.append(v)
        v = (v + 37) % 256
        if v == 0: v = 1
    # target R (match body after P+B): match_len - prefix_len - 1 bytes
    body_len = match_len - len(P) - 1
    assert body_len > 0
    tbody = rand_bytes(rng, body_len)
    # build
    data = bytearray()
    # leading pad (random, part of table pressure)
    data += rand_bytes(rng, total_pad)
    cands = []
    gaps = []
    for i in range(N):
        cands.append(len(data))
        data += P
        if i == target_idx:
            data += bytes([tbyte]) + tbody
        else:
            data += bytes([others[i]]) + rand_bytes(rng, body_len)
        # variable gap to break periodicity (rep-chain confound)
        g = gap_lo + rng.randrange(gap_hi - gap_lo + 1)
        gaps.append(g)
        data += rand_bytes(rng, g)
    qoff = len(data)
    data += P + bytes([tbyte]) + tbody
    # trailing pad small (avoid terminator confusion; keep query match interior, not at very end)
    data += rand_bytes(rng, 64)
    info = {'cands': cands, 'qoff': qoff, 'qlen': len(P)+1+body_len,
            'prefix': P.hex(), 'N': N, 'target': target_idx,
            'fill': fill_len, 'pad': total_pad}
    return bytes(data), info

def gen_nested(N, longest_first, fill_len, seed):
    """Nested prefixes: cand i matches query for 8+(i+1) bytes (i<N-1) or long (last).
    If longest_first, reverse candidate order. Returns (data, info)."""
    rng = random.Random(seed)
    P = b'NESTED!!'
    # chain bytes C0..C_{N-1} distinct, D_i distinct divergers
    chain = bytes(0x10 + i for i in range(N))
    tail = rand_bytes(rng, 32)
    # candidate i (by length rank): P + chain[:i+1] + D + pad to fixed len
    cands_by_rank = []
    for i in range(N):
        if i == N-1:
            cands_by_rank.append(P + chain + tail)  # longest
        else:
            d = bytes([0xF0 + i])
            # ensure d != chain[i+1]
            assert d[0] != chain[i+1]
            cands_by_rank.append(P + chain[:i+1] + d + rand_bytes(rng, 8))
    order = list(range(N))
    if longest_first:
        order = order[::-1]
    data = bytearray(rand_bytes(rng, 128))
    cands = []
    for rank in order:
        cands.append((len(data), rank))
        data += cands_by_rank[rank]
        data += rand_bytes(rng, fill_len)
    qoff = len(data)
    q = P + chain + tail
    data += q
    data += rand_bytes(rng, 64)
    # match lens: rank i -> 8+(i+1) for i<N-1, longest -> len(q)
    lens = {i: (8+(i+1) if i < N-1 else len(q)) for i in range(N)}
    return bytes(data), {'cands': cands, 'qoff': qoff, 'qlen': len(q), 'lens': lens,
                         'N': N, 'longest_first': longest_first}

if __name__ == '__main__':
    os.makedirs('crowd', exist_ok=True)
    # smoke: write a few
    d, i = gen_single(4, 0, 64, 128, 1)
    open('crowd/smoke_N4_t0.bin', 'wb').write(d)
    print(i)
    d, i = gen_single(4, 3, 64, 128, 1)
    open('crowd/smoke_N4_t3.bin', 'wb').write(d)
    print(i)
    d, i = gen_nested(4, False, 64, 1)
    open('crowd/nest4_last.bin', 'wb').write(d)
    print(i)
