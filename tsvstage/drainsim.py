#!/usr/bin/env python3
# T2 drain-pattern sim: byte hist -> Huffman lens -> put_l0 drain-pattern
# regularity (mixed-128k vs text-256k). Tests the drain-BP hypothesis for the
# mixed-only warmed gap WITHOUT code builds (pure corpus stats).
import heapq
from collections import Counter

def huff_lens(freq):
    # canonical Huffman lengths via heap; returns {sym: len}
    heap = [[f, [s]] for s, f in freq.items() if f]
    heapq.heapify(heap)
    depth = {s: 0 for s in freq if freq[s]}
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        for s in a[1]:
            depth[s] += 1
        for s in b[1]:
            depth[s] += 1
        heapq.heappush(heap, [a[0] + b[0], a[1] + b[1]])
    return depth

def sim(path, block=16384):
    data = open(path, 'rb').read()
    tot_puts = 0
    drains = 0
    gaps = []  # puts between drains
    for off in range(0, len(data), block):
        blk = data[off:off + block]
        lens = huff_lens(Counter(blk))
        # 8 lanes: simulate one lane (bytes round-robin i&7); pattern same class
        nbits = 0
        since = 0
        for i, b in enumerate(blk):
            if i & 7:
                continue
            n = lens[b]
            if nbits >= 32:
                drains += 1
                gaps.append(since)
                since = 0
                nbits -= 32
            nbits += n
            since += 1
            tot_puts += 1
    import statistics as st
    gaps = [g for g in gaps if g > 0]
    return {'puts': tot_puts, 'drains': drains,
            'mean_gap': st.mean(gaps), 'stdev_gap': st.stdev(gaps),
            'min': min(gaps), 'max': max(gaps)}

for name in ('mixed-128k.bin', 'text-256k.bin'):
    r = sim('port/bench/corpus/' + name)
    print('%s puts=%d drains=%d mean_gap=%.2f stdev=%.2f min=%d max=%d' % (
        name, r['puts'], r['drains'], r['mean_gap'], r['stdev_gap'],
        r['min'], r['max']))
