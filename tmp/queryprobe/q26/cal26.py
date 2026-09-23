"""Calibrate seed convention + key definitions against Q25 anchors.

A1: U-u128n1770-f14 -> l0 (7,6)P=32 AND l1 (7,7)P=96 same cell.
A2: U-u128n1770-f37 -> tc==2, 4x (7,7)P=96 + unlisted zero.
"""
import sys, random
sys.path.insert(0, '..')
sys.path.insert(0, '.')
import oq
from decode26 import trueparse


def gen(conv, u, n, f):
    if conv == 'f':
        r = random.Random(f)
    elif conv == 'tup':
        r = random.Random('%d,%d,%d' % (u, n, f))
    elif conv == 'str':
        r = random.Random(f'u{u}n{n}f{f}')
    elif conv == 'mix':
        r = random.Random(f * 1000003 + u * 1009 + n)
    return bytes(r.randrange(u) for _ in range(n))


for conv in ('f', 'tup', 'str', 'mix'):
    for f in (14, 37):
        d = gen(conv, 128, 1770, f)
        b = oq.encode(d, 0xE01)
        rt, out = oq.decode(b, 0xE01, len(d) + 1024)
        c = trueparse(b)
        if 'err' in c:
            print(conv, 'f%d' % f, 'ERR', c.get('err'), 'rtok=', out == d)
            continue
        ks = [(e['lane'], e['lastL'], e['k'], e['P']) for e in c['lanekeys']]
        kc = all(e['k'] == e['kcheck'] for e in c['lanekeys'])
        print(conv, 'f%d' % f, 'tc=%d litc=%d m=%s' % (c['tc'], c['litc'], c['m']),
              'rtok=', out == d, 'kchk=', kc)
        print('   ', ks)
        print('    lastSym=', [e['lastSym'] for e in c['lanekeys']],
              'lastV=', [e['lastV'] for e in c['lanekeys']])
