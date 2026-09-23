#!/usr/bin/env python3
"""Q23 decode driver (incremental): TRUE-parse single-HUF lit-only dc=0
candidates from sweep23.json + sweep23b.json. Usage:
  decode23.py [SER [lo hi]]   # e.g. decode23.py S2 200 349
Skips cells already filed in res_q23.json."""
import sys, json
sys.path.insert(0, '..')
sys.path.insert(0, '.')
import oq
import parse1
from sweep23 import sk_input
from sweep23b import uni_input

rows = json.load(open('sweep23.json')) + json.load(open('sweep23b.json'))
cands = [r for r in rows if r.get('m') in ('2100', '2000') and r.get('dc') == 0]
serf = sys.argv[1] if len(sys.argv) > 1 else None
lo = int(sys.argv[2]) if len(sys.argv) > 3 else None
hi = int(sys.argv[3]) if len(sys.argv) > 3 else None

try:
    res = json.load(open('res_q23.json'))
except FileNotFoundError:
    res = []
done = set(c['tag'] for c in res if 'tag' in c)

def tagof(r):
    s = r['ser']
    if s == 'M':
        return 'M-sk%d-%s' % (r['nhi'] // 10, r['seed'])
    if s in ('U', 'U4k'):
        return '%s-u%d-f%s' % (s, r['u'], r['seed'])
    return '%s-sk1f%s' % (s, r['seed'])

def regen(r):
    s = r['ser']
    if s in ('U', 'U4k'):
        return uni_input(r['u'], r['n'], r['seed'])
    if s == 'S2':
        return sk_input(seed=r['seed'])
    return sk_input(n_hi=r.get('nhi', 200), seed=r['seed'])

print('candidates total:', len(cands), 'filed:', len(done))
listed_cells = [(c['tag'], c['row']['alg'],
                 [(l['lane'], l['lastL'], l['k'], l['P'], l['B']) for l in c['lanes'] if l['listed']])
                for c in res if 'lanes' in c and any(l['listed'] for l in c['lanes'])]
n_new = 0
for r in cands:
    if serf and r['ser'] != serf:
        continue
    if lo is not None and not (lo <= r['seed'] <= hi):
        continue
    tag = tagof(r)
    if tag in done:
        continue
    inp = regen(r)
    alg = int(r['alg'], 16)
    out = bytes(oq.encode(inp, alg))
    assert len(out) == r['outlen'], (tag, len(out))
    assert inp.hex()[:32] == sk_input(seed=r['seed']).hex()[:32] if r['ser'] in ('S', 'S2') else True
    p = oq.parse_comp(out)
    assert isinstance(p, dict) and p['dc'] == 0
    try:
        d = parse1.parse_cell(inp, out, p)
    except AssertionError as e:
        print('PARSE-FAIL', tag, r['alg'], 'm=' + r['m'], repr(e))
        res.append(dict(tag=tag, row=r, parse_fail=repr(e)))
        done.add(tag)
        continue
    kres = [ln['k'] for ln in d['lanes']]
    pad0 = [ln['padbit0'] for ln in d['lanes']]
    listed = [ln for ln in d['lanes'] if ln['listed']]
    nz = [ln for ln in d['lanes'] if ln['P'] != 0]
    okk = all(0 <= k <= 7 for k in kres)
    print('%s %s m=%s tc=%d litc=%d ib=%d maxlen=%d lensdist=%s syms=%d submult=%s kOK=%s padbit0=%s listed=%d nzpad=%d' % (
        tag, r['alg'], r['m'], p['tc'], p['litc'], d['ib'], d['maxlen'],
        d['lensdist'], d['syms'], d['submult'], okk, pad0,
        len(listed), len(nz)))
    for ln in d['lanes']:
        print('   L=%d C=%d m=%d k=%d lastL=%s listed=%s B=%d P=%d fb=%s' % (
            ln['L'], ln['C'], ln['m'], ln['k'], ln['lastL'], ln['listed'],
            ln['B'], ln['P'], ln['fb']))
    if listed:
        listed_cells.append((tag, r['alg'],
                             [(l['lane'], l['lastL'], l['k'], l['P'], l['B']) for l in listed]))
    res.append(dict(tag=tag, row=r, footer=dict(ds=p['ds'], bo=p['bo'],
                     fo=p['fo'], modes=p['modes'], tc=p['tc'], lc=p['lc'],
                     litc=p['litc'], dc=p['dc']), ib=d['ib'], meta=d['meta'],
                     bitmap=d['bitmap'], used=d['used'], degen=d['degen'],
                     maxlen=d['maxlen'], lensdist=d['lensdist'],
                     lanes=d['lanes'], in_hex=inp.hex(), out_hex=out.hex(),
                     lane_hex=d['lane_hex'], lithex=d['lithex']))
    done.add(tag)
    n_new += 1
    json.dump(res, open('res_q23.json', 'w'))
print('=== listed cells:', len(listed_cells))
for t, a, lns in listed_cells:
    print(t, a, lns)
print('wrote res_q23.json: %d cells (%d new)' % (len(res), n_new))
