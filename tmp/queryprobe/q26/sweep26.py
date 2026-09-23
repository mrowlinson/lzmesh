"""Q26 fresh verification sweeps. Own seeds: Random(100000+f). e01 only."""
import sys, json, random
sys.path.insert(0, '..')
sys.path.insert(0, '.')
import oq
from decode26 import trueparse

BTAB = {(7, 6): 32, (7, 7): 96, (9, 4): 8, (9, 5): 8, (9, 6): 8, (9, 7): 72}


def gen_uniform(u, n, f):
    r = random.Random(100000 + f)
    return bytes(r.randrange(u) for _ in range(n))


def gen_sk1(f):
    r = random.Random(200000 + f)
    pool = []
    for s in range(7):
        pool += [s] * 200
    for s in range(7, 44):
        pool += [s] * 10
    r.shuffle(pool)
    return bytes(pool)


def score(c):
    """-> (verdict, detail). clean: listed B-exact + unlisted zero."""
    bad = []
    for e in c['lanekeys']:
        key = (e['lastL'], e['k'])
        if key in BTAB:
            if e['P'] != BTAB[key]:
                bad.append(('listed-mismatch', e['lane'], key, e['P']))
        else:
            if e['P'] != 0:
                bad.append(('unlisted-nz', e['lane'], key, e['P']))
    return ('clean', None) if not bad else ('smear', bad)


def run_cell(d):
    b = oq.encode(d, 0xE01)
    rt, out = oq.decode(b, 0xE01, len(d) + 1024)
    rtok = (out == d)
    c = trueparse(b)
    if 'err' in c:
        return {'rtok': rtok, 'err': c.get('err')}
    v, det = score(c)
    return {'rtok': rtok, 'tc': c['tc'], 'lc': c['lc'], 'litc': c['litc'],
            'dc': c['dc'], 'm': c['m'], 'nff': c['nff'],
            'aux': c['aux'].hex(), 'verdict': v, 'det': det,
            'kchk': all(e['k'] == e['kcheck'] for e in c['lanekeys']),
            'keys': [(e['lane'], e['lastL'], e['k'], e['P']) for e in c['lanekeys']]}


def main():
    plan = []
    for f in range(0, 60):
        plan.append(('U-u128n1770-f%d' % f, gen_uniform(128, 1770, f)))
    for f in range(100, 160):
        plan.append(('U-u160n1770-f%d' % f, gen_uniform(160, 1770, f)))
    for f in range(160, 200):
        plan.append(('U-u192n1770-f%d' % f, gen_uniform(192, 1770, f)))
    for f in range(200, 230):
        plan.append(('U-u224n1770-f%d' % f, gen_uniform(224, 1770, f)))
    for f in range(230, 250):
        plan.append(('U-u192n4000-f%d' % f, gen_uniform(192, 4000, f)))
    for f in range(250, 270):
        plan.append(('U-u224n4000-f%d' % f, gen_uniform(224, 4000, f)))
    for f in range(300, 380):
        u = (32, 48, 64)[(f - 300) % 3]
        plan.append(('U-u%dn1770-f%d' % (u, f), gen_uniform(u, 1770, f)))
    for f in range(400, 480):
        plan.append(('S-sk1f%d' % f, gen_sk1(f)))
    res = {}
    for name, d in plan:
        try:
            res[name] = run_cell(d)
        except Exception as e:
            res[name] = {'exc': repr(e)}
        res[name]['n'] = len(d)
    json.dump(res, open('sweep26.json', 'w'))
    # census
    n = len(res)
    ok = sum(1 for v in res.values() if v.get('rtok'))
    tp = sum(1 for v in res.values() if 'verdict' in v)
    print('cells=%d rtok=%d trueparsed=%d' % (n, ok, tp))
    for v in res.values():
        if 'exc' in v or 'err' in v:
            pass
    from collections import Counter
    print('errs:', Counter(v.get('err', v.get('exc', 'ok')) for v in res.values()))
    print('tc-hist:', Counter(v['tc'] for v in res.values() if 'verdict' in v))
    print('verdict x tc:')
    for tc in sorted(set(v['tc'] for v in res.values() if 'verdict' in v)):
        cl = sum(1 for v in res.values() if v.get('tc') == tc and v.get('verdict') == 'clean')
        sm = sum(1 for v in res.values() if v.get('tc') == tc and v.get('verdict') == 'smear')
        print('  tc=%d clean=%d smear=%d' % (tc, cl, sm))


if __name__ == '__main__':
    main()
