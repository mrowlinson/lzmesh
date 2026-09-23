#!/usr/bin/env python3
"""fh evidence persist: sha + flip recheck + walk. Appends logs/B/fh.log."""
import struct
from u11lib import walk, sha

def b0(e):
    t = e[0]
    if t == 0:
        return e[:5 + struct.unpack_from('<I', e, 1)[0]]
    if t == 1:
        return e[:struct.unpack_from('<H', e, 7)[0] + 10]
    return e[:1]

out = []
names = ['fh-s5-16382', 'fh-s5-16383', 'fh-s6-32766', 'fh-s6-32767']
for n in names:
    for lv in (5, 9):
        for leg in ('L0', 'L1', 'L2'):
            e = open('out/%s-L%d.%s.lz' % (n, lv, leg), 'rb').read()
            w = walk(e)
            out.append('%s L%d %s sha=%s len=%d nb=%d sp0=%s ok=%s sum=%d' % (
                n, lv, leg, sha(e)[:16], len(e), len(w['sizes']),
                w['sizes'][0], w['ok'], sum(w['sizes'])))
for pair, lv in [(('fh-s5-16382', 'fh-s5-16383'), 9),
                 (('fh-s6-32766', 'fh-s6-32767'), 9),
                 (('fh-s5-16382', 'fh-s5-16383'), 5),
                 (('fh-s6-32766', 'fh-s6-32767'), 5)]:
    fl = []
    for leg in ('L0', 'L1', 'L2'):
        a = open('out/%s-L%d.%s.lz' % (pair[0], lv, leg), 'rb').read()
        b = open('out/%s-L%d.%s.lz' % (pair[1], lv, leg), 'rb').read()
        ba, bb = b0(a), b0(b)
        fl.append(ba != bb[:len(ba)])
    out.append('FLIP %s L%d %s' % (pair[0], lv, fl))
open('logs/B/fh.log', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
