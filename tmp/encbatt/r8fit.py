#!/usr/bin/env python3
"""R8: tie-break key variant search.
Accept: variant reproduces ALL .qx rows on non-tie cells (sym+meta) AND
produces oracle lens at tie-q on all 6 tie cells.
Reports passing variants (minimal flips from V0 preferred) + near-misses.
"""
import glob, itertools, json, os, re, sys, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r8pm import pm_solve, V0

def parse_qx(path):
    rows = {}
    for ln in open(path, errors='replace'):
        ln = ln.strip()
        m = re.match(r'L q=(\d+) qm=(\d+) S: (.*) M: (.*)$', ln)
        if m:
            q, qm = int(m.group(1)), int(m.group(2))
            S = dict((int(a), int(b)) for a, b in
                     (t.split(':') for t in m.group(3).split()))
            M = dict((int(a), int(b)) for a, b in
                     (t.split(':') for t in m.group(4).split()))
            rows[(q, qm)] = {'S': S, 'M': M}
    return rows

def mfreq_of(lens):
    bm = 0
    for g in range(32):
        for j in range(8):
            if lens[g * 8 + j]:
                bm |= (1 << g)
                break
    mf = [0] * 11
    for g in range(32):
        if bm & (1 << g):
            for j in range(8):
                mf[lens[g * 8 + j]] += 1
    return mf

def load():
    cells = []
    for cache in ['qxcache', 'qxcache2']:
        for bn in sorted(glob.glob(f'{cache}/*.bin')):
            if bn.endswith('_in.bin'):
                continue
            base = bn[:-4]
            if not os.path.exists(base + '.qx'):
                continue
            d = open(bn, 'rb').read()
            f = Counter(d)
            cells.append({'base': base,
                          'freq': [f.get(i, 0) for i in range(256)],
                          'rows': parse_qx(base + '.qx'),
                          'json': json.load(open(base + '.json'))})
    return cells

# tie cells: (base, tie_q, olens) filled by main from r8anal logic
def find_ties(cells):
    ties = []
    for c in cells:
        r = c['json']
        if r['ident']:
            continue
        ol = {int(k): v for k, v in r['olens'].items()}
        odata = sum(c['freq'][s] * ol.get(s, 0) for s in range(256) if c['freq'][s])
        for (q, qm), row in c['rows'].items():
            S = row['S']
            data = sum(c['freq'][s] * S.get(s, 0) for s in range(256) if c['freq'][s])
            if data == odata and S != ol:
                ties.append((c['base'], q, ol))
                break
    return ties

def main():
    t0 = time.time()
    cells = load()
    bybase = {c['base']: c for c in cells}
    ties = find_ties(cells)
    print(f'cells={len(cells)} tiecells={len(ties)}')
    for b, q, ol in ties:
        print(f'  tie {b} q={q} olenn={len(ol)}')
    tiebases = {b for b, _, _ in ties}
    # precompute per-cell q set
    for c in cells:
        c['qs'] = sorted({q for (q, qm) in c['rows']})
    params = ['lexdir', 'prefix', 'expand', 'child', 'base', 'listorder', 'pairing']
    vals = {'lexdir': [1, -1], 'prefix': ['short', 'long'], 'expand': ['left', 'right'],
            'child': ['minleft', 'maxleft'], 'base': ['asc', 'desc'],
            'listorder': ['pkgfirst', 'leaffirst'], 'pairing': ['droplast', 'dropfirst']}
    combos = list(itertools.product(*[vals[p] for p in params]))
    print(f'variants={len(combos)}')
    passed = []
    near = []  # (n_tie_fixed, n_rows_broken, key)
    for ci, combo in enumerate(combos):
        K = dict(zip(params, combo))
        flips = sum(1 for p in params if K[p] != V0[p])
        # tie check first (cheap exit)
        tie_fixed = 0
        for b, q, ol in ties:
            c = bybase[b]
            got = pm_solve(c['freq'], 256, q, K)
            if got is not None and {i: got[i] for i in range(256) if got[i]} == ol:
                tie_fixed += 1
        if tie_fixed == 0:
            continue
        # preservation check on non-tie cells
        broken = 0
        for c in cells:
            if c['base'] in tiebases:
                continue
            for q in c['qs']:
                got = pm_solve(c['freq'], 256, q, K)
                # compare vs row S (take any qm row's S)
                S = next(r['S'] for (qq, _), r in c['rows'].items() if qq == q)
                if got is None or {i: got[i] for i in range(256) if got[i]} != S:
                    broken += 1
                    break
                # meta rows
                mf = mfreq_of(got)
                for (qq, qm), r in c['rows'].items():
                    if qq != q:
                        continue
                    m = pm_solve(mf, 11, qm, K)
                    if m is None or {i: m[i] for i in range(11) if m[i]} != r['M']:
                        broken += 1
                        break
                else:
                    continue
                break
            if broken > 0:
                break
        # tie-cell meta bonus: K-meta at tie rows vs omlens
        if tie_fixed == len(ties) and broken == 0:
            passed.append((flips, K))
            print(f'PASS flips={flips} {K}', flush=True)
        elif tie_fixed >= len(ties) - 1:
            near.append((tie_fixed, broken, flips, K))
    print(f'done {time.time()-t0:.1f}s passed={len(passed)}')
    for flips, K in sorted(passed):
        print(f'PASS flips={flips} {K}')
    print('near-misses (tie_fixed>=5):')
    for tf, br, fl, K in sorted(near, key=lambda x: (-x[0], x[1], x[2]))[:15]:
        print(f'  ties={tf} broken={br} flips={fl} {K}')

if __name__ == '__main__':
    main()
