#!/usr/bin/env python3
"""divanalyze.py — clusters + mok + first-diff + parses from runs.log + enc files."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lvldiv')
from divparse import walk, parse_cmp, decode_tok, first_diff, hexctx, expand_rep

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lvldiv'
rows = {}
for line in open(ROOT + '/runs.log'):
    p = line.split()
    if len(p) != 11 or p[1] not in ('0E00', '0E01', '0E05', '0E09'):
        continue
    cell, lv = p[0], p[1]
    rows.setdefault(cell, {})[lv] = dict(inf=int(p[2]), enc=int(p[3]), dec=int(p[4]),
                                            mok=int(p[5]), fi=p[6], fe=p[7], fd=p[8], ess=p[9], dss=p[10])

LV = ['0E00', '0E01', '0E05', '0E09']
print(f'cells={len(rows)} mok_fails=', end='')
fails = [(c, l) for c in rows for l in rows[c] if rows[c][l]['mok'] != 1]
print(fails if fails else 'NONE')
print('non658? rows=%d expect=%d' % (sum(len(v) for v in rows.values()), len(rows) * 4))
print()
print('cell in | E00len/fnv8 | E01len/fnv8 | E05len/fnv8 | E09len/fnv8 | cluster')
for c in sorted(rows):
    r = rows[c]
    f = {l: r[l]['fe'][:8] for l in LV}
    # cluster by enc fnv
    labs = {}
    for l in LV:
        key = (r[l]['enc'], f[l])
        labs.setdefault(key, []).append(l)
    cl = ' '.join('{' + ','.join(v) + '}' for v in labs.values())
    inl = r['0E00']['inf']
    print(f"{c} {inl} | {r['0E00']['enc']}/{f['0E00']} | {r['0E01']['enc']}/{f['0E01']} | {r['0E05']['enc']}/{f['0E05']} | {r['0E09']['enc']}/{f['0E09']} | {cl}")
