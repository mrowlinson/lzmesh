"""pick28.py — Q28 census + gap verdicts + showcase picker."""
import json, glob
from collections import Counter, defaultdict

BTAB = {(7, 6): 32, (7, 7): 96, (9, 4): 8, (9, 5): 8, (9, 6): 8, (9, 7): 72}
CAND10 = {(10, 4): 8, (10, 5): 8, (10, 6): 40, (10, 7): 40}
FULL = dict(BTAB)
FULL.update(CAND10)

rows = []
for fn in sorted(glob.glob('sweep28-*.jsonl')) + ['probe28.jsonl']:
    try:
        for line in open(fn):
            rows.append(json.loads(line))
    except FileNotFoundError:
        pass
# dedup (chunk,f)
seen = {}
for r in rows:
    seen[(r['chunk'], r['f'])] = r
rows = sorted(seen.values(), key=lambda r: (r['chunk'], r['f']))

print('== global ==')
print('encodes', len(rows), 'rt-ok',
      sum(1 for r in rows if r['rt']))
st = Counter(r['status'].split(':')[0] for r in rows)
print('status', dict(st))
print('excl-detail',
      Counter(r['status'] for r in rows if r['status'] != 'parsed'))

parsed = [r for r in rows if r['status'] == 'parsed']
print('parsed', len(parsed))
print('tc-hist', Counter(r['tc'] for r in parsed))

emit = [r for r in parsed if r['tc'] <= 2]
band = [r for r in parsed if 3 <= r['tc'] <= 7]
high = [r for r in parsed if r['tc'] >= 8]
print('emit(tc<=2)', len(emit), 'band(3..7)', len(band), 'high(>=8)',
      len(high))

print('== emit: (7/9,k) vs B-TAB ==')
le = uz = viol = 0
viol_cells = []
for r in emit:
    for i, (k, lastL, P) in enumerate(r['lanes']):
        if lastL == 10:
            continue
        exp = BTAB.get((lastL, k), 0)
        if exp != 0:
            le += 1
        else:
            uz += 1
        if P != exp:
            viol += 1
            viol_cells.append((r['chunk'], r['f'], i, lastL, k, P, exp))
print('lanes(non-10)', le + uz, 'listed-exact', le, 'unlisted-zero', uz,
      'VIOL', viol)
for v in viol_cells[:20]:
    print('  VIOL', v)

print('== emit: (10,k) vs candidate ==')
c10 = Counter()
c10bad = []
for r in emit:
    for i, (k, lastL, P) in enumerate(r['lanes']):
        if lastL != 10:
            continue
        exp = CAND10.get((10, k), 0)
        c10[(k, P, exp, P == exp)] += 1
        if P != exp:
            c10bad.append((r['chunk'], r['f'], i, k, P, exp))
for k in sorted(set(k for (k, p, e, ok) in c10)):
    tot = sum(n for (kk, p, e, ok), n in c10.items() if kk == k)
    ok = sum(n for (kk, p, e, ok), n in c10.items() if kk == k and ok)
    ps = sorted(set(p for (kk, p, e, o) in c10 if kk == k))
    print('  k=%d n=%d ok=%d Pvals=%s' % (k, tot, ok, ps))
print('(10,k) VIOL', len(c10bad))
for v in c10bad[:20]:
    print('  VIOL10', v)

print('== k-range ==')
print('kmax-hist emit', Counter(r['kmax'] for r in emit))
print('k>7 lanes anywhere:',
      sum(1 for r in parsed for l in r['lanes'] if l[0] > 7))

print('== band cells ==')
cls = defaultdict(list)
for r in band:
    dev = []
    for i, (k, lastL, P) in enumerate(r['lanes']):
        exp = FULL.get((lastL, k), 0)
        if P != exp:
            dev.append((i, lastL, k, P, exp))
    clean = not dev
    side = 'lo' if r['tc'] <= 4 else 'hi'
    nside = 'nff1' if r['nff'] <= 1 else 'nff2'
    cls[(side, nside)].append((r, clean, dev))
    print('  %s f%d tc=%d nff=%d m=%s %s dev=%s' %
          (r['chunk'], r['f'], r['tc'], r['nff'], r['m'],
           'CLEAN' if clean else 'SMEAR', dev if not clean else ''))
for k in sorted(cls):
    n = len(cls[k])
    nc = sum(1 for (_, c, _) in cls[k] if c)
    print(k, 'n=%d clean=%d smear=%d' % (n, nc, n - nc))

print('== high tc>=8 ==')
hc = 0
for r in high:
    dev = sum(1 for (k, lastL, P) in r['lanes']
              if P != FULL.get((lastL, k), 0))
    if dev == 0:
        hc += 1
        print('  CLEAN-HIGH', r['chunk'], r['f'], 'tc=%d nff=%d' %
              (r['tc'], r['nff']))
print('high-clean count (expect 0):', hc)

print('== (10,k) locus ==')
loc = defaultdict(Counter)
for r in emit:
    for i, (k, lastL, P) in enumerate(r['lanes']):
        if lastL == 10 and (10, k) in CAND10:
            loc[(10, k)][i] += 1
for k in sorted(loc):
    print(' ', k, [loc[k][i] for i in range(8)], 'total',
          sum(loc[k].values()))

json.dump([{'chunk': r['chunk'], 'f': r['f'], 'tex': r['tex'], 'u': r['u'],
            'n': r['n'], 'tc': r['tc'], 'nff': r['nff'], 'm': r['m'],
            'lanes': r['lanes']} for cls_r in cls.values() for
           (r, c, d) in cls_r],
          open('band28.json', 'w'))
