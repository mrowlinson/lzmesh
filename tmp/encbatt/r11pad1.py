#!/usr/bin/env python3
"""R11 PAD-L1: e01 pad-candidate census. Regen all e01 R10 fails, count
1-byte-diff same-structure cells. Output: r11work/pad1census.pkl."""
import json, glob, subprocess, pickle, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import split_blocks

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
PR = ROOT + 'tmp/portrepo/'
R10 = PR + 'results/encbatt-r10/'
W = ROOT + 'tmp/encbatt/r11work/'

def run(prog, data, sel):
    p = subprocess.run([prog, 'enc', sel], input=data, capture_output=True)
    return p.stdout

cells = []  # (shard, input, size)
for f in sorted(glob.glob(R10 + 'shard*/findings.jsonl')):
    shard = f.split('shard')[1].split('/')[0]
    for line in open(f):
        d = json.loads(line)
        if d['selector'] == '0xe01':
            cells.append((shard, d['input'], d['size']))
print(f'e01 fail cells: {len(cells)}', flush=True)

recs = []
for j, (shard, inp, size) in enumerate(cells):
    vpath = f'{R10}shard{shard}/vectors/{inp}-0xe01.bin'
    try:
        data = open(vpath, 'rb').read()
    except FileNotFoundError:
        recs.append({'input': inp, 'err': 'novec'})
        continue
    o = run(PR + 'oracle_probe', data, 'e01')
    p = run(PR + 'port_cli', data, 'e01')
    r = {'input': inp, 'size': size, 'olen': len(o), 'plen': len(p)}
    try:
        ob, oe = split_blocks(o)
        pb, pe = split_blocks(p)
        r['oB'] = [(b['tag'], b['ds']) for b in ob]
        r['pB'] = [(b['tag'], b['ds']) for b in pb]
        r['sched_same'] = r['oB'] == r['pB']
        r['endok'] = oe and pe
    except Exception as e:
        r['parse_err'] = str(e)[:60]
    if len(o) == len(p):
        dp = [i for i in range(len(o)) if o[i] != p[i]]
        r['ndiff'] = len(dp)
        r['dpos'] = dp[:8]
        if dp:
            r['obytes'] = [o[i] for i in dp[:8]]
            r['pbytes'] = [p[i] for i in dp[:8]]
    else:
        r['ndiff'] = -1
    recs.append(r)
    if (j + 1) % 300 == 0:
        print(f'{j+1}/{len(cells)}', flush=True)

pickle.dump(recs, open(W + 'pad1census.pkl', 'wb'))
from collections import Counter
c = Counter()
for r in recs:
    if 'err' in r or 'parse_err' in r:
        c['err'] += 1
    elif r['ndiff'] == 1 and r.get('sched_same'):
        c['cand1'] += 1
    elif r['ndiff'] == 1:
        c['nd1_sched_diff'] += 1
    elif r['ndiff'] == 0:
        c['same'] += 1
    elif r['ndiff'] == -1:
        c['lendiff'] += 1
    else:
        c[f'nd{r["ndiff"]}'] += 1
print('census:', dict(c))
print('sched_same total:', sum(1 for r in recs if r.get('sched_same')))
print('endok total:', sum(1 for r in recs if r.get('endok')))
