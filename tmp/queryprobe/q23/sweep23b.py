#!/usr/bin/env python3
"""Q23 sweep-B: extended seeds + wider alphabets (u=64/128/256) at e01 for
longer lit codes (lastL 9/10 chances) + u35-leg (e05/e09 dc=0 hunt)."""
import sys, json, random
sys.path.insert(0, '..')
import oq

def modes_digits(m):
    return "%d%d%d%d" % (m & 7, (m >> 3) & 7, (m >> 6) & 7, (m >> 9) & 7)

def sk_input(n_hi=200, hi=7, lo=10, u=44, seed=0):
    data = bytearray()
    for s in range(hi):
        data += bytes([s]) * n_hi
    for s in range(hi, u):
        data += bytes([s]) * lo
    rng = random.Random(seed)
    idx = list(range(len(data)))
    rng.shuffle(idx)
    return bytes(data[i] for i in idx)

def uni_input(u, n, seed):
    q, r = divmod(n, u)
    data = bytearray()
    for s in range(u):
        data += bytes([s % 256]) * (q + (1 if s < r else 0))
    rng = random.Random(1000000 + seed)
    idx = list(range(len(data)))
    rng.shuffle(idx)
    return bytes(data[i] for i in idx)

def one(inp, alg):
    out = oq.encode(inp, alg)
    rt, back = oq.decode(bytes(out), alg, len(inp) + 1024)
    return bytes(out), (rt == len(inp) and back == inp), oq.parse_comp(bytes(out))

def main():
    rows = []

    def rec(ser, seed, alg, inp, extra=None):
        out, ok, p = one(inp, alg)
        d = dict(ser=ser, seed=seed, alg=hex(alg), n=len(inp),
                 outlen=len(out), rt_ok=ok)
        if extra:
            d.update(extra)
        if isinstance(p, dict):
            d.update(m=modes_digits(p['modes']), tc=p['tc'], lc=p['lc'],
                     litc=p['litc'], dc=p['dc'], bo=p['bo'], fo=p['fo'],
                     ds=p['ds'])
        else:
            d['parse_err'] = str(p)
        rows.append(d)

    # S2: sk1 seeds 200..499, e01
    for f in range(200, 500):
        rec('S2', f, 0xe01, sk_input(seed=f))
    # U: uniform u=64/128/256, n=1770, seeds 0..24, e01
    for u in (64, 128, 256):
        for f in range(25):
            rec('U', f, 0xe01, uni_input(u, 1770, f), extra=dict(u=u))
    # U4k: u=256 n=4000, seeds 0..9, e01
    for f in range(10):
        rec('U4k', f, 0xe01, uni_input(256, 4000, f), extra=dict(u=256))
    # G u35-leg: e05/e09 dc=0 hunt on varied textures
    for f in range(10):
        rec('G', f, 0xe05, uni_input(256, 1770, f), extra=dict(u=256, tex='u256n1770'))
        rec('G', f, 0xe09, uni_input(256, 1770, f), extra=dict(u=256, tex='u256n1770'))
        rec('G', f, 0xe05, uni_input(256, 500, f), extra=dict(u=256, tex='u256n500'))
        rec('G', f, 0xe09, uni_input(256, 500, f), extra=dict(u=256, tex='u256n500'))
        rec('G', f, 0xe05, sk_input(seed=f)[:500], extra=dict(tex='sk1n500'))
        rec('G', f, 0xe09, sk_input(seed=f)[:500], extra=dict(tex='sk1n500'))
    json.dump(rows, open('sweep23b.json', 'w'))
    from collections import Counter
    c = Counter()
    hits = []
    for r in rows:
        if 'm' not in r:
            c['parse_err'] += 1
            continue
        c[(r['ser'], r['m'], r['dc'], r['alg'])] += 1
        if r['m'] in ('2100', '2000') and r['dc'] == 0:
            hits.append(r)
    print('total rows:', len(rows))
    for k, v in sorted(c.items()):
        print(k, v)
    print('--- new TARGET hits (2100/2000, dc=0): %d ---' % len(hits))
    for r in hits:
        print(r.get('ser'), r.get('seed'), r.get('u', ''), r['alg'], r['m'],
              'tc', r['tc'], 'litc', r['litc'], 'bo', r['bo'], 'fo', r['fo'])
    print('rt_ok all:', all(r['rt_ok'] for r in rows))

if __name__ == '__main__':
    main()
