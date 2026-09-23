#!/usr/bin/env python3
"""R9-T1: tie census + Huffman(+deflate-clamp) hypothesis scoring vs r9ties.json."""
import json, sys, heapq
from collections import Counter

D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/results/encbatt-r8foren/r9ties.json"
ties = json.load(open(D))
print(f"blocks: {len(ties)}")

def huffman_lens(freq, tiebreak):
    """freq: list; tiebreak: 'pkgfirst'|'leaffirst'|'minsym'|'maxsym'.
    Returns lens list or None. Heap entries (w, tb, ctr, node)."""
    syms = [i for i, f in enumerate(freq) if f]
    if len(syms) < 2:
        return None
    ctr = 0
    H = []
    for s in syms:
        if tiebreak == 'pkgfirst':
            tb = 1
        elif tiebreak == 'leaffirst':
            tb = -1
        elif tiebreak == 'minsym':
            tb = s
        elif tiebreak == 'maxsym':
            tb = -s
        H.append((freq[s], tb, ctr, (s,)))
        ctr += 1
    heapq.heapify(H)
    depth = {s: 0 for s in syms}
    while len(H) > 1:
        w1, tb1, c1, n1 = heapq.heappop(H)
        w2, tb2, c2, n2 = heapq.heappop(H)
        for s in n1:
            depth[s] += 1
        for s in n2:
            depth[s] += 1
        nn = n1 + n2
        if tiebreak == 'pkgfirst':
            tb = 0
        elif tiebreak == 'leaffirst':
            tb = 2
        elif tiebreak == 'minsym':
            tb = min(n1[0] if isinstance(n1[0], int) else 999,
                     n2[0] if isinstance(n2[0], int) else 999)
            tb = min(min(n1), min(n2))
        elif tiebreak == 'maxsym':
            tb = -max(max(n1), max(n2))
        heapq.heappush(H, (w1 + w2, tb, ctr, nn))
        ctr += 1
    lens = [0] * len(freq)
    for s, d in depth.items():
        lens[s] = d
    return lens

def deflate_clamp(freq, lens, maxbits):
    """zlib overflow correction; returns new lens or None."""
    if max(lens) <= maxbits:
        return list(lens)
    syms = sorted([i for i, f in enumerate(freq) if f], key=lambda s: (-freq[s], s))
    bl = Counter(lens[s] for s in syms)
    overflow = sum(c for l, c in bl.items() if l > maxbits)
    # fold overflow into maxbits bucket accounting (zlib counts them at MAX)
    # zlib: bl_count[MAX_BITS] includes overflows; emulate loop:
    b = dict(bl)
    b[maxbits] = b.get(maxbits, 0) + overflow
    for l in [l for l in b if l > maxbits]:
        del b[l]
    ov = overflow
    while ov > 0:
        bits = maxbits - 1
        while b.get(bits, 0) == 0:
            bits -= 1
            if bits < 1:
                return None
        b[bits] -= 1
        b[bits + 1] = b.get(bits + 1, 0) + 2
        b[maxbits] -= 1
        ov -= 2
    # reassign: shortest lengths to highest freq
    out = [0] * len(freq)
    order = sorted(syms, key=lambda s: (-freq[s], s))
    # build sorted length list
    lens_sorted = []
    for l in range(1, maxbits + 1):
        lens_sorted += [l] * b.get(l, 0)
    if len(lens_sorted) != len(order):
        return None
    for s, l in zip(order, lens_sorted):
        out[s] = l
    return out

# --- census ---
print("\n=== census: olens vs plens diffs ===")
pat = Counter()
nondiff = 0
for t in ties:
    f, o, p = t["freq"], t["olens"], t["plens"]
    ds = [i for i in range(len(f)) if o[i] != p[i]]
    if not ds:
        nondiff += 1
        continue
    # check {L,L,L} vs {L-1,L+1,L+1} triple pattern
    do = sorted(o[i] for i in ds)
    dp = sorted(p[i] for i in ds)
    key = (tuple(do), tuple(dp), len(ds))
    pat[key] += 1
print(f"blocks with olens==plens: {nondiff}")
for k, c in pat.most_common(20):
    print(f"  n={c} ndsyms={k[2]} oracle={k[0]} port={k[1]}")

# freq-relation check on diff syms
print("\n=== freq relations on diff syms (first 10 blocks) ===")
for t in ties[:10]:
    f, o, p = t["freq"], t["olens"], t["plens"]
    ds = [i for i in range(len(f)) if o[i] != p[i]]
    rel = [(i, f[i], o[i], p[i]) for i in ds]
    print(f"  {t['tag']} blk{t['blk']}: {rel}")

# cost comparison
print("\n=== weighted-cost oracle vs port ===")
win = Counter()
for t in ties:
    f, o, p = t["freq"], t["olens"], t["plens"]
    co = sum(f[i] * o[i] for i in range(len(f)))
    cp = sum(f[i] * p[i] for i in range(len(f)))
    win["o< p" if co < cp else ("o==p" if co == cp else "o>p")] += 1
print(f"  {dict(win)}")

# --- hypothesis scoring ---
print("\n=== Huffman-variant exact-olens match ===")
for tb in ["pkgfirst", "leaffirst", "minsym", "maxsym"]:
    m = sum(1 for t in ties if huffman_lens(t["freq"], tb) == t["olens"])
    print(f"  {tb}: {m}/{len(ties)}")

print("\n=== Huffman max depth vs oracle max (overflow?) ===")
ov = 0
for t in ties:
    hl = huffman_lens(t["freq"], "pkgfirst")
    if max(hl) > max(t["olens"]):
        ov += 1
print(f"  blocks where plain-Huffman exceeds oracle maxlen: {ov}/{len(ties)}")

print("\n=== Huffman+clamp(q=pmax) exact match ===")
for tb in ["pkgfirst", "leaffirst", "minsym", "maxsym"]:
    m = 0
    for t in ties:
        hl = huffman_lens(t["freq"], tb)
        cl = deflate_clamp(t["freq"], hl, max(t["plens"]))
        if cl == t["olens"]:
            m += 1
    print(f"  {tb}: {m}/{len(ties)}")

print("\n=== Huffman+clamp(q=omax) exact match ===")
for tb in ["pkgfirst", "leaffirst", "minsym", "maxsym"]:
    m = 0
    for t in ties:
        hl = huffman_lens(t["freq"], tb)
        cl = deflate_clamp(t["freq"], hl, max(t["olens"]))
        if cl == t["olens"]:
            m += 1
    print(f"  {tb}: {m}/{len(ties)}")
