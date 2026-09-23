"""Pick Q26 vectors x3/edge + showcase26.txt + log stats."""
import json
from collections import Counter

res = {}
for fn in ('sweep26.json', 'sweep26b.json', 'sweep26c.json', 'sweep26d.json', 'sweep26e.json'):
    res.update(json.load(open(fn)))
BTAB = {(7, 6): 32, (7, 7): 96, (9, 4): 8, (9, 5): 8, (9, 6): 8, (9, 7): 72}
tp = {n: v for n, v in res.items() if 'verdict' in v}
print('TOTAL cells=%d trueparsed=%d rtok=%d/%d' %
      (len(res), len(tp), sum(1 for v in res.values() if v.get('rtok')), len(res)))

emit = [v for v in tp.values() if v['tc'] <= 2]
print('emit tc<=2: %d cells, all clean: %s' %
      (len(emit), all(v['verdict'] == 'clean' for v in emit)))
le = sum(1 for v in emit for x in v['keys'] if tuple(x[1:3]) in BTAB)
lu = sum(1 for v in emit for x in v['keys'] if tuple(x[1:3]) not in BTAB)
lpos = Counter(x[0] for v in emit for x in v['keys'] if tuple(x[1:3]) in BTAB)
print('emit listed-exact=%d unlisted-zero=%d locus=%s' % (le, lu, dict(sorted(lpos.items()))))
print('kchk fails:', sum(1 for v in tp.values() if not v['kchk']))
print('lastL10 lanes:', sum(1 for v in tp.values() for x in v['keys'] if x[1] == 10))

print('== band table (tc,nff)->verdict ==')
for tc in sorted(set(v['tc'] for v in tp.values() if v['tc'] >= 3)):
    rows = [(n, v) for n, v in tp.items() if v['tc'] == tc]
    print('tc=%d:' % tc, [(n.split('f')[-1] + ':nff%d' % v['nff'] + v['verdict'][0]) for n, v in rows])

print('== smear P values ==')
print(sorted(set(x[3] for v in tp.values() if v['verdict'] == 'smear'
                 for x in v['keys'] if x[3] != 0)))
print('== B-mimicry (P in {32,96} on UNLISTED lanes) ==')
for n, v in tp.items():
    for x in v['keys']:
        if tuple(x[1:3]) not in BTAB and x[3] in (32, 96):
            print(' ', n, tuple(x))
print('== PAD1 candidates ==')
print('emit P-odd lanes:', sum(1 for v in emit for x in v['keys'] if x[3] & 1))
print('smear-cell P-odd lanes:', sum(1 for v in tp.values() if v['verdict'] == 'smear'
                                     for x in v['keys'] if x[3] & 1))

# locus matched pairs: same key different lanes same P
def find_pair(key, P):
    hits = [(n, x[0]) for n, v in tp.items() if v['verdict'] == 'clean'
            for x in v['keys'] if tuple(x[1:4]) == (key[0], key[1], P)]
    by = {}
    for n, l in hits:
        by.setdefault(l, n)
    lanes = sorted(by)
    if len(lanes) >= 2:
        return (by[lanes[0]], lanes[0], by[lanes[1]], lanes[1])
    return None
for key, P in [((7, 7), 96), ((7, 6), 32), ((9, 4), 8)]:
    print('pair', key, P, find_pair(key, P))

vecs = {
    'V26-LPAIR77': find_pair((7, 7), 96), 'V26-LPAIR76': find_pair((7, 6), 32),
    'V26-LPAIR94': find_pair((9, 4), 8),
    'V26-94': ['U-u160n1770-f139', 'U-u192n4000-f246', 'U-u224n4000-f1087'],
    'V26-95': ['U-u160n1770-f115', 'U-u224n4000-f258', 'U-u224n4000-f1077'],
    'V26-96': ['U-u192n1770-f160', 'U-u224n4000-f876', 'U-u224n4000-f1118'],
    'V26-97': ['U-u224n6000-f564', 'U-u224n4000-f1073', 'U-u224n4000-f1092'],
    'V26-T2': ['U-u128n1770-f33', 'U-u128n1770-f54', 'U-u160n1770-f125'],
    'V26-SMEAR': ['S-sk1f436', 'S-sk1f472', 'S-sk1f443'],
    'V26-T34C': ['U-u32n1770-f303', 'U-u32n1770-f354', 'U-u48n1770-f379'],
    'V26-T34S': ['U-u64n1770-f308', 'U-u32n1770-f312', 'U-u32n1770-f605'],
    'V26-T57C': ['S-sk1f419', 'S-sk1f729', 'S-sk1f702'],
}
o = []
for vid, v in vecs.items():
    o.append('=== %s ===' % vid)
    names = v if isinstance(v, list) else [v[0], v[2]]
    for n in names:
        c = tp[n]
        o.append('%s tc=%d litc=%d m=%s nff=%d aux=%s %s' %
                 (n, c['tc'], c['litc'], c['m'], c['nff'], c['aux'], c['verdict']))
        o.append('  lane:lastL,k,P = ' + ' '.join(
            '%d:%d,%d,%d' % tuple(x) for x in c['keys']))
        if c.get('det'):
            o.append('  det: %s' % c['det'])
open('showcase26.txt', 'w').write('\n'.join(o) + '\n')
print('wrote showcase26.txt')
