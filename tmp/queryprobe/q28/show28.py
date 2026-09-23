"""show28.py — pick showcase vectors + write showcase28.txt."""
import json, glob
from collections import defaultdict

BTAB = {(7, 6): 32, (7, 7): 96, (9, 4): 8, (9, 5): 8, (9, 6): 8, (9, 7): 72}
CAND10 = {(10, 4): 8, (10, 5): 8, (10, 6): 40, (10, 7): 40}
FULL = dict(BTAB)
FULL.update(CAND10)

seen = {}
for fn in sorted(glob.glob('sweep28-*.jsonl')) + ['probe28.jsonl']:
    try:
        for line in open(fn):
            r = json.loads(line)
            seen[(r['chunk'], r['f'])] = r
    except FileNotFoundError:
        pass
rows = sorted(seen.values(), key=lambda r: (r['chunk'], r['f']))
parsed = [r for r in rows if r['status'] == 'parsed']
emit = [r for r in parsed if r['tc'] <= 2]
band = [r for r in parsed if 3 <= r['tc'] <= 7]

out = []


def cellblock(r, tag):
    out.append('## %s %s f%d tex=%s u=%d n=%d tc=%d nff=%d m=%s' %
               (tag, r['chunk'], r['f'], r['tex'], r['u'], r['n'],
                r['tc'], r['nff'], r['m']))
    for i, (k, lastL, P) in enumerate(r['lanes']):
        exp = FULL.get((lastL, k), 0)
        mark = 'LIST' if exp else 'unli'
        ok = 'OK' if P == exp else 'DEV!'
        out.append('  lane%d k=%d lastL=%2d P=%3d exp=%3d %s %s' %
                   (i, k, lastL, P, exp, mark, ok))


# (10,k) x3 lanes per key, distinct cells preferred
out.append('# Q28 showcase: (10,k) x3 per key (emit path tc<=2)')
used = defaultdict(set)
for k in range(8):
    out.append('### key (10,%d) expect %d' % (k, CAND10.get((10, k), 0)))
    got = 0
    for r in emit:
        if got >= 3:
            break
        for i, (kk, lastL, P) in enumerate(r['lanes']):
            if lastL == 10 and kk == k and \
                    (r['chunk'], r['f']) not in used[k]:
                cellblock(r, 'V28-L10K%d-%d lane%d' % (k, got + 1, i))
                used[k].add((r['chunk'], r['f']))
                got += 1
                break
    assert got == 3, k

# band x3 per class
out.append('# Q28 showcase: band classes x3')
cls = defaultdict(list)
for r in band:
    dev = [(i, lastL, k, P, FULL.get((lastL, k), 0)) for i, (k, lastL, P)
           in enumerate(r['lanes']) if P != FULL.get((lastL, k), 0)]
    side = 'lo' if r['tc'] <= 4 else 'hi'
    nside = 'nff1' if r['nff'] <= 1 else 'nff2'
    cls[(side, nside)].append((r, not dev))
for key in [('hi', 'nff1'), ('lo', 'nff1'), ('hi', 'nff2'),
            ('lo', 'nff2')]:
    exp = 'CLEAN' if key[1] == 'nff1' else 'SMEAR'
    out.append('### band %s expect %s (n=%d)' % (key, exp,
                                                len(cls[key])))
    # prefer tc spread + distinct textures
    picks = sorted(cls[key],
                   key=lambda rd: (rd[0]['tc'], rd[0]['chunk']))[:3]
    for j, (r, clean) in enumerate(picks):
        cellblock(r, 'V28-BAND-%s%s-%d %s' %
                  (key[0], key[1], j + 1,
                   'CLEAN' if clean else 'SMEAR'))

# locus same-cell same-key pairs for (10,k)
out.append('# Q28 showcase: (10,k) locus same-cell pairs')
npair = 0
for r in emit:
    if npair >= 4:
        break
    by = defaultdict(list)
    for i, (k, lastL, P) in enumerate(r['lanes']):
        if (lastL, k) in CAND10:
            by[(lastL, k)].append((i, P))
    for key, lanes in by.items():
        if len(lanes) >= 2 and len(set(p for _, p in lanes)) == 1:
            cellblock(r, 'V28-LPAIR10-%d key%s lanes%s P=%d' %
                      (npair + 1, key, [i for i, _ in lanes],
                       lanes[0][1]))
            npair += 1
            break
print('pairs', npair)

open('showcase28.txt', 'w').write('\n'.join(out) + '\n')
print('wrote showcase28.txt, lines', len(out))

# hi+nff1 tc-span + (10,k)-dependence audit
print('== hi+nff1 cells ==')
for r, clean in sorted(cls[('hi', 'nff1')],
                       key=lambda rd: (rd[0]['tc'], rd[0]['f'])):
    l10 = [(i, l) for i, l in enumerate(r['lanes']) if l[1] == 10]
    print('  %s f%d tc=%d nff=%d clean=%s L10lanes=%s' %
          (r['chunk'], r['f'], r['tc'], r['nff'], clean, l10))
print('== lo+nff1 tc-span ==', sorted(set(r['tc'] for r, _ in
                                          cls[('lo', 'nff1')])))
