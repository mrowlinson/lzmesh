#!/usr/bin/env python3
"""R8 offline residual analysis from qxcache+qxcache2 (no oracle contact).
Parses .json (oracle lens) + .qx (port per-(q,qm) probe) + .bin (input freq).
Classifies diff cells: data-tie vs cost-diff vs meta-only; gathers qm samples.
"""
import json, glob, os, re
from collections import Counter

def parse_qx(path):
    """returns dict[(q,qm)] -> {'S':{sym:len}, 'M':{v:len}, 'data':..,'meta':..,'ctot':..,'tot':..,'maxlen':..,'nd':..,'nz':..} ; plus fails set"""
    rows = {}
    cur = None
    for ln in open(path, errors='replace'):
        ln = ln.strip()
        m = re.match(r'L q=(\d+) qm=(\d+) S: (.*) M: (.*)$', ln)
        if m:
            q, qm = int(m.group(1)), int(m.group(2))
            S = dict((int(a), int(b)) for a, b in
                     (t.split(':') for t in m.group(3).split()))
            M = dict((int(a), int(b)) for a, b in
                     (t.split(':') for t in m.group(4).split()))
            cur = (q, qm)
            rows[cur] = {'S': S, 'M': M}
            continue
        m = re.match(r'Q q=(\d+) qm=(\d+) data=(\d+) meta=(\d+) ctot=(\d+) tot=(\d+) maxlen=(\d+) nd=(\d+) nz=(\d+)', ln)
        if m and cur == (int(m.group(1)), int(m.group(2))):
            rows[cur].update(data=int(m.group(3)), meta=int(m.group(4)),
                             ctot=int(m.group(5)), tot=int(m.group(6)),
                             maxlen=int(m.group(7)), nd=int(m.group(8)),
                             nz=int(m.group(9)))
    return rows

def freq_of(path):
    d = open(path, 'rb').read()
    f = Counter(d)
    return f, len(d)

def main():
    cells = []
    for cache in ['qxcache', 'qxcache2']:
        for jf in sorted(glob.glob(f'{cache}/*.json')):
            base = jf[:-5]
            r = json.load(open(jf))
            qx = base + '.qx'
            bn = base + '.bin'
            if not (os.path.exists(qx) and os.path.exists(bn)):
                continue
            rows = parse_qx(qx)
            f, n = freq_of(bn)
            cells.append({'tag': r['tag'], 'n': n, 'oblen': r['oblen'],
                          'pblen': r['pblen'], 'ident': r['ident'],
                          'olens': {int(k): v for k, v in r['olens'].items()},
                          'omlens': {int(k): v for k, v in r['omlens'].items()},
                          'freq': f, 'rows': rows, 'cache': cache})
    print(f'cells parsed: {len(cells)}')
    # oracle data cost + maxlen
    for c in cells:
        c['odata'] = sum(c['freq'][s] * c['olens'].get(s, 0) for s in c['freq'])
        c['omax'] = max(c['olens'].values())
    # classify diff cells
    cls = Counter()
    ties = []
    for c in cells:
        if c['ident']:
            cls['ident'] += 1
            continue
        # find port rows matching oracle data cost
        match = [k for k, v in c['rows'].items() if v.get('data') == c['odata']]
        if not match:
            # check: any row with same maxlen? cost differs -> rule miss
            cls['cost-diff'] += 1
            continue
        # same data cost: compare assignment at that (q,qm)
        exact = [k for k in match if c['rows'][k]['S'] == c['olens']]
        if exact:
            # symbol assignment identical -> diff is meta/packing only
            cls['sym-ident'] += 1
            c['tiekey'] = exact
        else:
            cls['data-tie'] += 1
            c['tiekey'] = match
            ties.append(c)
    print('class:', dict(cls))
    # tie detail: at matched (q,qm), port S vs oracle lens
    print(f'\n--- data-tie cells: {len(ties)} ---')
    for c in ties:
        for k in c['tiekey'][:2]:
            ps = c['rows'][k]['S']
            ol = c['olens']
            diffs = sorted(set(ps.items()) ^ set(ol.items()))
            # length-multiset compare
            from collections import Counter as C
            pm = C(ps.values()); om = C(ol.values())
            print(f"{c['cache']}/{c['tag']} n={c['n']} (q,qm)={k} oblen={c['oblen']} pblen={c['pblen']} "
                  f"ndiff={len(diffs)} multisame={pm==om} omax={c['omax']}")
    # cost-diff detail
    print('\n--- cost-diff cells ---')
    for c in cells:
        if c['ident'] or 'tiekey' in c:
            continue
        # best port data across rows
        ds = [(v.get('data', 9**9), k) for k, v in c['rows'].items() if 'data' in v]
        ds.sort()
        best = ds[0] if ds else ('?', '?')
        print(f"{c['cache']}/{c['tag']} n={c['n']} oblen={c['oblen']} pblen={c['pblen']} odata={c['odata']} bestport={best} omax={c['omax']}")
    json.dump([{'tag': c['tag'], 'cache': c['cache']} for c in ties],
              open('r8ties.json', 'w'))

if __name__ == '__main__':
    main()
