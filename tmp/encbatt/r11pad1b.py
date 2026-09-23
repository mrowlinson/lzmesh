#!/usr/bin/env python3
"""R11 PAD-L1b: agree-cell preservation scan for L1 B-TAB pads.
For every e01 corpus input: run port, parse single-COMP-HUF distc==0 frames,
compute per-lane P=B-TAB(lastL,k) from PORT tables. Agree cells must have
P==0 on all lanes (else landing regresses). Fail cells with P!=0 get oracle
comparison. Output: r11work/pad1b.pkl + summary."""
import json, glob, subprocess, pickle, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery')
from r8walk import split_blocks, huf_table
import battery as B

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
PR = ROOT + 'tmp/portrepo/'
R10 = PR + 'results/encbatt-r10/'
W = ROOT + 'tmp/encbatt/r11work/'

def btab(lastL, k):
    if lastL == 7:
        return 32 if k == 6 else (96 if k == 7 else 0)
    if lastL == 9:
        return 72 if k == 7 else (8 if 4 <= k <= 6 else 0)
    if lastL == 10:
        return 8 if k in (4, 5) else (40 if k in (6, 7) else 0)
    return 0

def run(prog, data, sel):
    p = subprocess.run([prog, 'enc', sel], input=data, capture_output=True)
    return p.stdout

fails = set()
for f in glob.glob(R10 + 'shard*/findings.jsonl'):
    for line in open(f):
        d = json.loads(line)
        if d['selector'] == '0xe01':
            fails.add(d['input'])

def scan_port(inp, data):
    """Return (kind, detail). kind: raw/multi/nlitonly/ok."""
    p = run(PR + 'port_cli', data, 'e01')
    try:
        blks, endok = split_blocks(p)
    except Exception:
        return ('parsefail', None)
    if len(blks) != 1 or blks[0]['tag'] != 'COMP':
        return ('rawmulti', None)
    b = blks[0]
    if b.get('kind') != 'HUF' or b.get('distc', -1) != 0:
        return ('nlitonly', (b.get('kind'), b.get('distc')))
    try:
        t = huf_table(p, b)
    except Exception as e:
        return ('tabfail', str(e)[:40])
    sl, ml, vals = t['symlens'], t['mlens'], t['vals']
    n = len(data)
    bitc = [0] * 8
    for i in range(len(vals)):
        bitc[i & 7] += ml[vals[i]]
    for i in range(n):
        bitc[i & 7] += sl[data[i]]
    bitc[0] += 65
    fires = []
    for k in range(8):
        kk = (8 - bitc[k] % 8) % 8
        if n > k:
            lastidx = ((n - 1 - k) >> 3) * 8 + k
            lastL = sl[data[lastidx]]
            P = btab(lastL, kk)
            if P:
                fires.append((k, lastL, kk, P))
    return ('ok', {'fires': fires, 'lanes': t['lanes']})

from collections import Counter
st = Counter()
agree_fire = []
fail_fire = []
fail_ok_nofire = 0
checked = 0
for seed in range(77):
    for iid, data in B.corpus_for_seed(seed, 'full'):
        kind, det = scan_port(iid, data)
        st[kind] += 1
        if kind != 'ok':
            continue
        checked += 1
        if det['fires']:
            if iid in fails:
                fail_fire.append((iid, det['fires']))
            else:
                agree_fire.append((iid, det['fires']))
        elif iid in fails:
            fail_ok_nofire += 1
    print(f'seed {seed} done', flush=True)

print('scan:', dict(st), 'litonly-checked:', checked)
print(f'AGREE with P!=0: {len(agree_fire)}')
for iid, f in agree_fire[:20]:
    print('  AGREE-FIRE', iid, f)
print(f'FAIL with P!=0: {len(fail_fire)}')
for iid, f in fail_fire:
    print('  FAIL-FIRE', iid, f)
print('fail litonly nofire:', fail_ok_nofire)
pickle.dump({'agree_fire': agree_fire, 'fail_fire': fail_fire,
             'stats': dict(st)}, open(W + 'pad1b.pkl', 'wb'))
