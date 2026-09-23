#!/usr/bin/env python3
"""R10 failset diff vs R9: FIXED / REGRESSED / same-key moves, exact counts."""
import json, glob
from collections import Counter

R9 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/results/encbatt-r9/'
R10 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/results/encbatt-r10/'

def load(pref):
    cells = {}
    tot = 0
    for f in glob.glob(pref + 'shard*/findings.jsonl'):
        for line in open(f):
            d = json.loads(line)
            k = (d['input'], d['selector'])
            cells[k] = d
    for s in glob.glob(pref + 'shard*/summary.json'):
        tot += json.load(open(s))['cells']
    return cells, tot

c9, t9 = load(R9)
c10, t10 = load(R10)
print(f'R9 cells={t9} fails={len(c9)} | R10 cells={t10} fails={len(c10)}')
fixed = sorted(set(c9) - set(c10))
reg = sorted(set(c10) - set(c9))
print(f'FIXED={len(fixed)} REGRESSED={len(reg)}')
for k in fixed:
    d = c9[k]
    print(f'  FIX {k[0]} {k[1]} o={d["o_len"]} p={d["p_len"]}')
for k in reg:
    d = c10[k]
    print(f'  REG {k[0]} {k[1]} o={d["o_len"]} p={d["p_len"]}')
moves = []
for k in sorted(set(c9) & set(c10)):
    a, b = c9[k], c10[k]
    if a['p_sha'] != b['p_sha'] or a['o_sha'] != b['o_sha']:
        moves.append((k, a, b))
print(f'SAMEKEY-DIFFBYTES={len(moves)}')
mc = Counter()
for (inp, sel), a, b in moves:
    mc[sel] += 1
    print(f'  MOV {inp} {sel} o:{a["o_len"]}/{a["o_sha"][:8]}->{b["o_len"]}/{b["o_sha"][:8]} p:{a["p_len"]}/{a["p_sha"][:8]}->{b["p_len"]}/{b["p_sha"][:8]}')
print(' moves by selector:', dict(mc))
# e00 residual classes
sel10 = Counter(d['selector'] for d in c10.values())
print(' R10 by selector:', dict(sel10))
sel9 = Counter(d['selector'] for d in c9.values())
print(' R9 by selector:', dict(sel9))
# other buckets?
b10 = Counter(d['bucket'] for d in c10.values())
print(' R10 buckets:', dict(b10))
