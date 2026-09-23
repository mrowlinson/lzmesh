#!/usr/bin/env python3
"""R11 failset diff vs R10: FIXED / REGRESSED / same-key moves, exact counts."""
import json, glob
from collections import Counter

R10 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/results/encbatt-r10/'
R11 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/results/encbatt-r11/'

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

c10, t10 = load(R10)
c11, t11 = load(R11)
print(f'R10 cells={t10} fails={len(c10)} | R11 cells={t11} fails={len(c11)}')
fixed = sorted(set(c10) - set(c11))
reg = sorted(set(c11) - set(c10))
print(f'FIXED={len(fixed)} REGRESSED={len(reg)}')
for k in fixed:
    d = c10[k]
    print(f'  FIX {k[0]} {k[1]} o={d["o_len"]} p={d["p_len"]}')
for k in reg:
    d = c11[k]
    print(f'  REG {k[0]} {k[1]} o={d["o_len"]} p={d["p_len"]}')
moves = []
for k in sorted(set(c10) & set(c11)):
    a, b = c10[k], c11[k]
    if a['p_sha'] != b['p_sha'] or a['o_sha'] != b['o_sha']:
        moves.append((k, a, b))
print(f'SAMEKEY-DIFFBYTES={len(moves)}')
mc = Counter()
for (inp, sel), a, b in moves:
    mc[sel] += 1
    print(f'  MOV {inp} {sel} o:{a["o_len"]}/{a["o_sha"][:8]}->{b["o_len"]}/{b["o_sha"][:8]} p:{a["p_len"]}/{a["p_sha"][:8]}->{b["p_len"]}/{b["p_sha"][:8]}')
print(' moves by selector:', dict(mc))
sel11 = Counter(d['selector'] for d in c11.values())
print(' R11 by selector:', dict(sel11))
sel10 = Counter(d['selector'] for d in c10.values())
print(' R10 by selector:', dict(sel10))
b11 = Counter(d['bucket'] for d in c11.values())
print(' R11 buckets:', dict(b11))
