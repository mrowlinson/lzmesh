#!/usr/bin/env python3
"""R8: score all 128 key variants on 6 definite ties + preservation."""
import itertools, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r8pm import pm_solve, V0
from r8fit import load, mfreq_of

DEFINITE = {'qxcache/b-s00-n4096-alphabet': [9, 10],
            'qxcache/b-s01-n4095-alphabet': [9, 10],
            'qxcache/b-s02-n1025-alphabet': [9],
            'qxcache/b-s07-n129-textlike': [6, 7, 8, 9, 10],
            'qxcache/b-s08-n128-textlike': [6],
            'qxcache/c-t19': [5]}

def main():
    t0 = time.time()
    cells = load()
    bybase = {c['base']: c for c in cells}
    for c in cells:
        c['qs'] = sorted({q for (q, qm) in c['rows']})
        c['ol'] = {int(k): v for k, v in c['json']['olens'].items()}
    params = ['lexdir', 'prefix', 'expand', 'child', 'base', 'listorder', 'pairing']
    vals = {'lexdir': [1, -1], 'prefix': ['short', 'long'], 'expand': ['left', 'right'],
            'child': ['minleft', 'maxleft'], 'base': ['asc', 'desc'],
            'listorder': ['pkgfirst', 'leaffirst'], 'pairing': ['droplast', 'dropfirst']}
    combos = list(itertools.product(*[vals[p] for p in params]))
    res = []
    for combo in combos:
        K = dict(zip(params, combo))
        flips = sum(1 for p in params if K[p] != V0[p])
        tf = 0
        for b, qs in DEFINITE.items():
            c = bybase[b]
            for q in qs:
                got = pm_solve(c['freq'], 256, q, K)
                if got is not None and {i: got[i] for i in range(256) if got[i]} == c['ol']:
                    tf += 1
                    break
        # preservation: count broken (cell,q) sym rows on non-tie cells + meta rows
        broken = 0
        for c in cells:
            if c['base'] in DEFINITE:
                continue
            for q in c['qs']:
                got = pm_solve(c['freq'], 256, q, K)
                S = next(r['S'] for (qq, _), r in c['rows'].items() if qq == q)
                if got is None or {i: got[i] for i in range(256) if got[i]} != S:
                    broken += 1
                    continue
                mf = mfreq_of(got)
                for (qq, qm), r in c['rows'].items():
                    if qq != q:
                        continue
                    m = pm_solve(mf, 11, qm, K)
                    if m is None or {i: m[i] for i in range(11) if m[i]} != r['M']:
                        broken += 1
        res.append((tf, broken, flips, K))
    res.sort(key=lambda x: (-x[0], x[1], x[2]))
    print(f'{time.time()-t0:.1f}s')
    print('top 20 by (ties_fixed, broken, flips):')
    for tf, br, fl, K in res[:20]:
        chg = {p: K[p] for p in params if K[p] != V0[p]}
        print(f'  ties={tf}/6 broken={br} flips={fl} {chg}')
    # single-flip details
    print('single flips:')
    for tf, br, fl, K in res:
        if fl == 1:
            chg = {p: K[p] for p in params if K[p] != V0[p]}
            print(f'  ties={tf}/6 broken={br} {chg}')

if __name__ == '__main__':
    main()
