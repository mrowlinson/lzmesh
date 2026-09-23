# pick27.py — Q27 analysis: emit gate, locus flatness, edge vectors, census.
# Usage: python3 pick27.py  (reads sweep27-*.jsonl, writes showcase27.txt + prints)
import json
import glob
from decode27 import B_TAB

rows = []
for fn in sorted(glob.glob('sweep27-?.jsonl')):
    for line in open(fn):
        rows.append(json.loads(line))

print('cells:', len(rows), 'rt-ok:', sum(1 for r in rows if r['rt']))
ok = [r for r in rows if r.get('scope') == 'ok']
print('trueparsed:', len(ok))
ex = {}
for r in rows:
    if r.get('scope') != 'ok':
        ex[r['scope']] = ex.get(r['scope'], 0) + 1
print('excluded:', ex)

# emit-path gate (tc<=2): listed P==B exact, unlisted P==0
emit = [r for r in ok if r['tc'] <= 2]
listed_ok = listed_bad = unl0 = unlnz = 0
breaks = []
for r in emit:
    for i, (lastL, k, P) in enumerate(r['lanes']):
        if (lastL, k) in B_TAB:
            if P == B_TAB[(lastL, k)]:
                listed_ok += 1
            else:
                listed_bad += 1
                breaks.append((r, i, lastL, k, P))
        else:
            if P == 0:
                unl0 += 1
            else:
                unlnz += 1
                breaks.append((r, i, lastL, k, P))
print('emit cells(tc<=2):', len(emit), 'listed-exact:', listed_ok,
      'listed-bad:', listed_bad, 'unlisted-zero:', unl0, 'unlisted-nz:', unlnz)

# locus flatness on emit path: per-key lane histogram
from collections import Counter
loc = Counter()
for r in emit:
    for i, (lastL, k, P) in enumerate(r['lanes']):
        if (lastL, k) in B_TAB and P == B_TAB[(lastL, k)]:
            loc[((lastL, k), i)] += 1
print('locus (key->lanes 0..7):')
for key in sorted(B_TAB):
    print(' ', key, B_TAB[key], [loc[(key, i)] for i in range(8)])

# tc census + clean/smear + band
from collections import Counter as C
tch = C(r['tc'] for r in ok)
print('tc-hist:', dict(sorted(tch.items())))


def clean(r):
    for (lastL, k, P) in r['lanes']:
        if (lastL, k) in B_TAB:
            if P != B_TAB[(lastL, k)]:
                return False
        elif P != 0:
            return False
    return True


band = [r for r in ok if 3 <= r['tc'] <= 7]
print('band tc3..7:', len(band))
for r in band:
    print('  f%d tc%d nff%d %s litc%d' % (r['f'], r['tc'], r['nff'],
          'CLEAN' if clean(r) else 'SMEAR', r['litc']))
hi = [r for r in ok if r['tc'] >= 8]
print('tc>=8:', len(hi), 'clean:', sum(1 for r in hi if clean(r)))
l10 = [(r, i, x) for r in ok for i, x in enumerate(r['lanes']) if x[0] == 10]
print('lastL=10 lanes:', len(l10))
for r, i, x in l10[:20]:
    print('  f%d lane%d' % (r['f'], i), x, 'tc', r['tc'])

# saturation: emit cells by listed-lane count
sat = C()
for r in emit:
    c = sum(1 for (lastL, k, P) in r['lanes']
            if (lastL, k) in B_TAB and P == B_TAB[(lastL, k)])
    sat[c] += 1
print('emit listed-count hist:', dict(sorted(sat.items())))
full = [r for r in emit if sum(1 for (lastL, k, P) in r['lanes']
        if (lastL, k) in B_TAB) == 8]
print('8/8-listed emit cells:', [r['f'] for r in full])

# showcase vectors
sh = open('showcase27.txt', 'w')


def vec(r, tag):
    sh.write('%s f%d %s u%d n%d tc%d litc%d nff%d modes%s\n' % (
        tag, r['f'], r['tex'], r['u'], r['n'], r['tc'], r['litc'],
        r['nff'], r['modes']))
    for i, (lastL, k, P) in enumerate(r['lanes']):
        mark = 'B' if (lastL, k) in B_TAB else ('NZ!' if P else '.')
        sh.write('  lane%d lastL=%d k=%d P=%d %s\n' % (i, lastL, k, P, mark))


# E-ODD: 3 odd-size emit cells (odd n; prefer odd u too)
odd = [r for r in emit if r['n'] % 2 == 1][:3]
for r in odd:
    vec(r, 'V27-ODD')
# E-BND97: 3 emit cells carrying (9,7)->72
b97 = [r for r in emit if any(x[0] == 9 and x[1] == 7 for x in r['lanes'])][:3]
for r in b97:
    vec(r, 'V27-BND97')
# E-SAT: 3 highest listed-count emit cells
emit_sorted = sorted(emit, key=lambda r: -sum(
    1 for (lastL, k, P) in r['lanes'] if (lastL, k) in B_TAB))
for r in emit_sorted[:3]:
    vec(r, 'V27-SAT')
# E-LPAIR: matched pairs same key different lanes (fresh)
seen = {}
pairs = []
for r in emit:
    for i, (lastL, k, P) in enumerate(r['lanes']):
        if (lastL, k) in B_TAB and P == B_TAB[(lastL, k)]:
            if (lastL, k) in seen and seen[(lastL, k)][1] != i:
                pairs.append((seen[(lastL, k)], (r['f'], i)))
            seen.setdefault((lastL, k), (r['f'], i))
sh.write('pairs: %s\n' % pairs[:6])
sh.close()
print('breaks:', len(breaks))
for r, i, lastL, k, P in breaks[:20]:
    print(' BREAK f%d lane%d (%d,%d) P=%d tc=%d' % (
        r['f'], i, lastL, k, P, r['tc']))
