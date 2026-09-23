# Q24 sweep: oracle encodes + footer census only. oq used black-box (no source read).
import sys, os, json, random, time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import oq

Q = os.path.dirname(os.path.abspath(__file__))
ALG = {0xE00: 'e00', 0xE01: 'e01', 0xE05: 'e05', 0xE09: 'e09'}

def uni(u, n, seed):
    r = random.Random(0xC10 + seed * 131 + u * 17 + n)
    return bytes(r.randrange(u) for _ in range(n))

def sk1(seed):
    # 7x200 heavy + 37x10 light, u=44, n=1770, shuffled
    r = random.Random(0x5EED + seed)
    syms = list(range(44)); r.shuffle(syms)
    data = []
    for s in syms[:7]: data += [s] * 200
    for s in syms[7:]: data += [s] * 10
    r.shuffle(data)
    return bytes(data)

def cell(name, data, alg):
    t0 = time.time()
    out = oq.encode(data, alg)
    dt = time.time() - t0
    if out is None:
        return {'name': name, 'alg': ALG[alg], 'n': len(data), 'enc': None}
    rec = {'name': name, 'alg': ALG[alg], 'n': len(data), 'm': len(out),
           'tag': out[0], 'dt': round(dt, 4)}
    if out[0] == 0x01:
        f = oq.parse_comp(out)
        rec['footer'] = f if isinstance(f, dict) else {'err': str(f)}
    elif out[0] == 0x00:
        rec['footer'] = {'raw': True}
    else:
        rec['footer'] = {'tag': out[0]}
    st, ret, dec = oq.verdict(out, alg, len(data))
    rec['rt'] = 'ok' if (st == 'ok' and dec == data) else 'FAIL:%s' % st
    return rec

def run_series(sname, specs):
    path = os.path.join(Q, 'sweep24-%s.json' % sname)
    done = []
    if os.path.exists(path):
        done = json.load(open(path))
    have = set(c['name'] for c in done)
    for (name, data, alg) in specs:
        if name in have:
            continue
        done.append(cell(name, data, alg))
        if len(done) % 25 == 0:
            json.dump(done, open(path, 'w'))
            print(sname, len(done), 'cells', flush=True)
    json.dump(done, open(path, 'w'))
    print(sname, 'DONE', len(done), 'cells', flush=True)
    return done

def census(cells):
    from collections import Counter
    c = Counter()
    for r in cells:
        f = r.get('footer', {})
        if 'enc' in r: c['encNone'] += 1
        elif r.get('tag') == 0: c['RAW'] += 1
        elif isinstance(f, dict) and 'dc' in f:
            key = 'dc%d_m%d_tc%d' % (f['dc'], r['m'], f['tc'])
            c[key] += 1
            if f['dc'] == 0 and f.get('m1') == 2:
                c['POOL_singleHUF_dc0'] += 1
        else: c['parseErr'] += 1
    return dict(c)

if __name__ == '__main__':
    which = sys.argv[1]
    if which == 'home':
        specs = [('U-u128n1770-f%d' % s, uni(128, 1770, s), 0xE01) for s in range(25)]
        cells = run_series('home', specs)
    elif which == 'away':
        specs = []
        for u in (96, 160, 192):
            for s in range(10):
                specs.append(('U-u%dn1770-f%d' % (u, s), uni(u, 1770, s), 0xE01))
        for s in range(25, 50):
            specs.append(('U-u128n1770-f%d' % s, uni(128, 1770, s), 0xE01))
        cells = run_series('away', specs)
    elif which == 'skA':
        specs = [('S-sk1f%d' % s, sk1(s), 0xE01) for s in range(500, 650)]
        cells = run_series('skA', specs)
    elif which == 'skB':
        specs = [('S-sk1f%d' % s, sk1(s), 0xE01) for s in range(650, 800)]
        cells = run_series('skB', specs)
    else:
        raise SystemExit('unknown series')
    print(json.dumps(census(cells), indent=1)[:2000])
    rt = sum(1 for r in cells if r.get('rt') == 'ok')
    print('rt-ok %d/%d' % (rt, len(cells)))
