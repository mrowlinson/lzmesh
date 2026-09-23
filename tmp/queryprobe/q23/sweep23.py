#!/usr/bin/env python3
"""Q23 sweep: seed sweep on sk1 20:1 multiset + intermediate skews, x3 levels.
Goal: find single-HUF lit-only (m=2100) dc=0 cells for DEF-2 hunt.
Black-box oracle via oq (encode/parse_comp only). No port contact.
"""
import sys, json, random
sys.path.insert(0, '..')
import oq

LEVELS = [0xe01, 0xe05, 0xe09]

def modes_digits(m):
    return "%d%d%d%d" % (m & 7, (m >> 3) & 7, (m >> 6) & 7, (m >> 9) & 7)

def sk_input(n_hi=200, hi=7, lo=10, u=44, seed=0):
    # 7 symbols x n_hi + 37 symbols x lo; symbols 0..43
    data = bytearray()
    for s in range(hi):
        data += bytes([s]) * n_hi
    for s in range(hi, u):
        data += bytes([s]) * lo
    rng = random.Random(seed)
    idx = list(range(len(data)))
    rng.shuffle(idx)
    return bytes(data[i] for i in idx)

def one(inp, alg):
    out = oq.encode(inp, alg)
    rt, back = oq.decode(bytes(out), alg, len(inp) + 1024)
    ok = (rt == len(inp) and back == inp)
    p = oq.parse_comp(bytes(out))
    return out, ok, p

def main():
    rows = []
    # S23-seed: sk1 20:1, seeds f0..f199
    for f in range(200):
        inp = sk_input(seed=f)
        for alg in LEVELS:
            out, ok, p = one(inp, alg)
            if isinstance(p, dict):
                m = modes_digits(p['modes'])
                rows.append(dict(ser='S', seed=f, alg=hex(alg), n=len(inp),
                                 outlen=len(out), rt_ok=ok, m=m, tc=p['tc'],
                                 lc=p['lc'], litc=p['litc'], dc=p['dc'],
                                 bo=p['bo'], fo=p['fo'], ds=p['ds']))
            else:
                rows.append(dict(ser='S', seed=f, alg=hex(alg), n=len(inp),
                                 outlen=len(out), rt_ok=ok, parse_err=str(p)))
    # M23-skew: intermediate skews, seeds 17/42 (Q22 anchors) + 7
    for n_hi in (180, 190, 210, 215, 225, 235):
        for f in (17, 42, 7):
            inp = sk_input(n_hi=n_hi, seed=f)
            for alg in LEVELS:
                out, ok, p = one(inp, alg)
                if isinstance(p, dict):
                    m = modes_digits(p['modes'])
                    rows.append(dict(ser='M', nhi=n_hi, seed=f, alg=hex(alg),
                                     n=len(inp), outlen=len(out), rt_ok=ok,
                                     m=m, tc=p['tc'], lc=p['lc'],
                                     litc=p['litc'], dc=p['dc'], bo=p['bo'],
                                     fo=p['fo'], ds=p['ds']))
                else:
                    rows.append(dict(ser='M', nhi=n_hi, seed=f, alg=hex(alg),
                                     n=len(inp), outlen=len(out), rt_ok=ok,
                                     parse_err=str(p)))
    with open('sweep23.json', 'w') as fh:
        json.dump(rows, fh)
    # summary
    from collections import Counter
    c = Counter()
    hits = []
    cal = []  # Q22-regime calibration: m=2200 dc=0
    for r in rows:
        if 'm' not in r:
            c['parse_err'] += 1
            continue
        key = (r['m'], r['dc'], r['alg'])
        c[key] += 1
        if r['m'] == '2100' and r['dc'] == 0:
            hits.append(r)
        if r['m'] == '2200' and r['dc'] == 0:
            cal.append(r)
    print('total rows:', len(rows))
    print('--- (m,dc,alg) census (top 30) ---')
    for k, v in c.most_common(30):
        print(k, v)
    print('--- Q22-regime cal (m=2200,dc=0): %d ---' % len(cal))
    for r in cal[:20]:
        print(r)
    print('--- Q23 TARGET hits (m=2100,dc=0): %d ---' % len(hits))
    for r in hits:
        print(r)

if __name__ == '__main__':
    main()
