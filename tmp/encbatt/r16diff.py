#!/usr/bin/env python3
"""R16 DIFF: failset diff R15 vs R16. Key=(input,selector).
FIXED=in R15 not R16; REGRESSED=in R16 not R15; same-key moves=key in
both, p_len/p_sha differ (o_len/o_sha stability noted)."""
import json, glob

PR = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/results/'

def load(tag):
    d = {}
    for f in glob.glob(PR + f'encbatt-{tag}/shard*/findings.jsonl'):
        for line in open(f):
            r = json.loads(line)
            d[(r['input'], r['selector'])] = r
    return d

a = load('r15')
b = load('r16')
print(f'R15={len(a)} R16={len(b)}')
fixed = sorted(set(a) - set(b))
regr = sorted(set(b) - set(a))
print(f'FIXED={len(fixed)} REGRESSED={len(regr)}')
for k in fixed[:20]:
    print('  FIXED', k, a[k]['o_len'], a[k]['p_len'])
for k in regr[:20]:
    print('  REGR', k, b[k]['o_len'], b[k]['p_len'])
moves = [k for k in set(a) & set(b)
         if (a[k]['p_len'], a[k]['p_sha']) != (b[k]['p_len'], b[k]['p_sha'])]
print(f'SAMEKEY-DIFFBYTES={len(moves)}')
for k in moves[:20]:
    print('  MOVE', k, 'R15', a[k]['p_len'], a[k]['p_sha'][:8],
          'R16', b[k]['p_len'], b[k]['p_sha'][:8],
          'o-stable' if (a[k]['o_len'], a[k]['o_sha']) ==
          (b[k]['o_len'], b[k]['o_sha']) else 'O-CHANGED')
from collections import Counter
print('R16 by selector:', dict(sorted(Counter(v['selector']
      for v in b.values()).items())))
print('R16 buckets:', dict(Counter(v['bucket'] for v in b.values())))
cells = sum(json.load(open(f))['cells']
            for f in glob.glob(PR + 'encbatt-r16/shard*/summary.json'))
print('R16 cells:', cells)
