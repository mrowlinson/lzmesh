#!/usr/bin/env python3
"""R11 T2-newseed: e00 census on NEW seeds 77..116 (40 seeds). Oracle+port,
parse, label nonconv singles via PM replica. Output: r11work/t2new.jsonl."""
import json, subprocess, sys
from collections import Counter
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery')
from r8walk import split_blocks, huf_table
from r9pm import PM, mk_cmp, w23
import battery as B

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
PR = ROOT + 'tmp/portrepo/'
OUT = ROOT + 'tmp/encbatt/r11work/t2new.jsonl'
new_cmp = mk_cmp(None, 'insert')

def run_cli(prog, data):
    p = subprocess.run([PR + prog, 'enc', 'e00'], input=data,
                       capture_output=True)
    return p.stdout

def parse1(buf, data):
    blks, endok = split_blocks(buf)
    if len(blks) != 1:
        return None
    b = blks[0]
    if b['tag'] != 'COMP' or b.get('kind') != 'HUF':
        return None
    try:
        t = huf_table(buf, b)
    except Exception:
        return None
    f = Counter(data)
    return {'bs': b['ds'], 'blen': b['len'],
            'freq': [f.get(s, 0) for s in range(256)],
            'sl': t['symlens'], 'ml': t['mlens'], 'used': t['used']}

def label(freq, sl):
    pm = PM(freq, 256)
    l10 = pm.solve(10, new_cmp)
    if l10 is None:
        return None
    u10 = sum(1 for x in freq if x)
    umax = max(l10)
    L = max(2, min(10, min(w23(u10, 10), umax)))
    q0 = PM(freq, 256).solve(L - 1, new_cmp)
    q1 = PM(freq, 256).solve(L, new_cmp)
    if q0 is None or q1 is None or q0 == q1:
        return None
    if q1 == sl:
        return (L, 'U')
    if q0 == sl:
        return (L, 'D')
    return None

n = n1 = nlab = 0
oU = oD = 0
out = open(OUT, 'w')
for seed in range(77, 117):
    for iid, data in B.corpus_for_seed(seed, 'full'):
        n += 1
        ob = run_cli('oracle_probe', data)
        pb = run_cli('port_cli', data)
        o = parse1(ob, data)
        p = parse1(pb, data)
        if o is None or p is None:
            continue
        n1 += 1
        lo = label(o['freq'], o['sl'])
        lp = label(o['freq'], p['sl'])
        if lo is None:
            continue
        nlab += 1
        L, oq = lo
        if oq == 'U':
            oU += 1
        else:
            oD += 1
        out.write(json.dumps({'tag': iid, 'seed': seed, 'bs': o['bs'],
                              'L': L, 'oq': oq, 'pq': lp[1] if lp else '?',
                              'freq': o['freq'], 'olen': len(ob),
                              'plen': len(pb)}) + '\n')
    print(f'seed {seed} nlab={nlab}', flush=True)
out.close()
print(f'inputs={n} singleHUF={n1} labeled={nlab} oU={oU} oD={oD}')
