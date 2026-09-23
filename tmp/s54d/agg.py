#!/usr/bin/env python3
"""agg.py — aggregate sweep BLOCK lines. Own analysis script."""
import re, glob, collections, os
base = os.path.dirname(os.path.abspath(__file__))
blocks = []  # (sum,sum16,scratch,tok,len,lit,dist,fn,i,ds)
for fn in sorted(glob.glob(os.path.join(base, 'sweep', '*.txt'))):
    short = os.path.basename(fn)
    for line in open(fn):
        if 'BLOCK' not in line or 'COMP' not in line:
            continue
        m = re.search(r'BLOCK i=(\d+).*?ds=(\d+).*?tok=(\d+) len=(\d+) lit=(\d+) dist=(\d+) sum=(\d+) sum16=(\d+).*?scratch=(\d+)', line)
        if m:
            i, ds, t, l, li, d, s, s16, sc = map(int, m.groups())
            blocks.append((s, s16, sc, t, l, li, d, short, i, ds))
print('total comp blocks:', len(blocks))
h = collections.Counter(b[0] // 100 for b in blocks)
print('== sum histogram (top 15 buckets) ==')
for k in sorted(h)[-15:]:
    print('  %d-%d: %d' % (k * 100, k * 100 + 99, h[k]))
print('== exact sums >= 62400 ==')
tops = sorted([b for b in blocks if b[0] >= 62400], key=lambda b: -b[0])
for b in tops[:60]:
    print('  sum=%d sum16=%d sc=%d t=%d l=%d li=%d d=%d %s i=%d ds=%d' % (b[0], b[1], b[2], b[3], b[4], b[5], b[6], b[7], b[8], b[9]))
print('count sum>=62400:', len(tops))
print('count sum16==3903:', sum(1 for b in blocks if b[1] == 3903))
print('count sum16>=3904:', sum(1 for b in blocks if b[1] >= 3904))
print('count sum>62464:', sum(1 for b in blocks if b[0] > 62464))
print('count sum>=62465:', sum(1 for b in blocks if b[0] >= 62465))
print('count sum>=62480:', sum(1 for b in blocks if b[0] >= 62480))
print('count sum in [62455,62479]:', sum(1 for b in blocks if 62455 <= b[0] <= 62479))
print('== sum16 histogram top ==')
h16 = collections.Counter(b[1] for b in blocks)
for k in sorted(h16)[-12:]:
    print('  sum16=%d: %d' % (k, h16[k]))
print('== scratch top 12 ==')
for b in sorted(blocks, key=lambda b: -b[2])[:12]:
    print('  sc=%d margin=%d t=%d l=%d li=%d d=%d %s i=%d' % (b[2], 65536 - b[2], b[3], b[4], b[5], b[6], b[7], b[8]))
print('== per-count maxima ==')
for idx, name in [(3, 'tok'), (4, 'len'), (5, 'lit'), (6, 'dist')]:
    m = max(b[idx] for b in blocks)
    holders = [b for b in blocks if b[idx] == m][:3]
    print('  max %s=%d e.g. %s i=%d (t=%d l=%d li=%d d=%d sum=%d)' % (name, m, holders[0][7], holders[0][8], holders[0][3], holders[0][4], holders[0][5], holders[0][6], holders[0][0]))
print('== tok distribution top ==')
ht = collections.Counter(b[3] // 1000 for b in blocks)
for k in sorted(ht)[-8:]:
    print('  tok %dK-%dK: %d' % (k, k + 1, ht[k]))
print('tok==16384 count:', sum(1 for b in blocks if b[3] == 16384))
print('len>=15000 count:', sum(1 for b in blocks if b[4] >= 15000))
print('== len top 10 ==')
for b in sorted(blocks, key=lambda b: -b[4])[:10]:
    print('  len=%d t=%d li=%d d=%d sum=%d %s i=%d' % (b[4], b[3], b[5], b[6], b[0], b[7], b[8]))
