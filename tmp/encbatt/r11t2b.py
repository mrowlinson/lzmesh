#!/usr/bin/env python3
"""R11 T2b: separator search over bit-lane features vs oracle labels."""
import pickle
from collections import Counter

W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r11work/'
recs = pickle.load(open(W + 't2lane.pkl', 'rb'))

def feats(r):
    u, d = r['up'], r['dn']
    f = {}
    f['dgap'] = d['data'] - u['data']
    f['cgap'] = d['ctot'] - u['ctot']
    f['tgap'] = d['tot'] - u['tot']
    f['fogap'] = d['fo'] - u['fo']
    f['idxU'] = u['idxsz']
    f['idxD'] = d['idxsz']
    f['idxgap'] = d['idxsz'] - u['idxsz']
    f['maxbU'] = max(u['laneb'])
    f['maxbD'] = max(d['laneb'])
    f['maxbgap'] = f['maxbD'] - f['maxbU']
    f['sumlbU'] = sum(u['laneb'])
    f['sumlbD'] = sum(d['laneb'])
    f['qmU'] = u['qm']
    f['qmD'] = d['qm']
    f['nzU'] = u['nz']
    f['nzD'] = d['nz']
    f['usedU'] = u['used']
    f['usedD'] = d['used']
    f['spreadU'] = max(u['bitc']) - min(u['bitc'])
    f['spreadD'] = max(d['bitc']) - min(d['bitc'])
    for k in range(8):
        f[f'b{k}gap'] = d['bitc'][k] - u['bitc'][k]
        f[f'l{k}gap'] = d['laneb'][k] - u['laneb'][k]
    return f

for r in recs:
    r['f'] = feats(r)

def port_up(r):
    down = (r['dn']['data'] <= r['up']['data']) or (r['n2'] and r['n2'] > 0 and r['dn']['data'] <= r['up']['data'] + 2)
    return not down

splits = [r for r in recs if (r['oq'] == 'U') != port_up(r)]
print('splits:', len(splits), 'UP:', sum(1 for r in splits if r['oq'] == 'U'))

def err_of(pred):
    e = sum(1 for r in recs if pred(r) != (r['oq'] == 'U'))
    es = sum(1 for r in splits if pred(r) != (r['oq'] == 'U'))
    return e, es

cands = {
    'min-tot<': lambda r: r['f']['tgap'] > 0,
    'min-tot<=': lambda r: r['f']['tgap'] >= 0,
    'min-data<': lambda r: r['f']['dgap'] > 0,
    'min-data<=': lambda r: r['f']['dgap'] >= 0,
    'min-ctot<': lambda r: r['f']['cgap'] > 0,
    'min-maxlane<': lambda r: r['f']['maxbgap'] > 0,
    'min-maxlane<=': lambda r: r['f']['maxbgap'] >= 0,
    'min-idx<': lambda r: r['f']['idxgap'] > 0,
    'port-R6b': port_up,
}
for name, p in cands.items():
    e, es = err_of(p)
    print(f'{name}: err355={e} err24={es}')

# split detail for min-total
print('\nmin-total misses on splits:')
for r in splits:
    pred = r['f']['tgap'] > 0
    if pred != (r['oq'] == 'U'):
        print(f"  o{r['oq']} {r['tag']} tgap={r['f']['tgap']} dgap={r['f']['dgap']} cgap={r['f']['cgap']} maxbgap={r['f']['maxbgap']} idxU/D={r['f']['idxU']}/{r['f']['idxD']} qmU/D={r['f']['qmU']}/{r['f']['qmD']} olen={r['olen']} totU/D={r['up']['tot']}/{r['dn']['tot']}")
