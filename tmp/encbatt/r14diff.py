#!/usr/bin/env python3
"""R14 DIFF: failset diff R13 vs R14. Key=(input,selector).
FIXED=in R13 not R14; REGRESSED=in R14 not R13; same-key moves=key in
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

a = load('r13')
b = load('r14')
print(f'R13={len(a)} R14={len(b)}')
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
    print('  MOVE', k, 'R13', a[k]['p_len'], a[k]['p_sha'][:8],
          'R14', b[k]['p_len'], b[k]['p_sha'][:8],
          'o-stable' if (a[k]['o_len'], a[k]['o_sha']) ==
          (b[k]['o_len'], b[k]['o_sha']) else 'O-CHANGED')
from collections import Counter
print('R14 by selector:', dict(sorted(Counter(v['selector']
      for v in b.values()).items())))
print('R14 buckets:', dict(Counter(v['bucket'] for v in b.values())))
