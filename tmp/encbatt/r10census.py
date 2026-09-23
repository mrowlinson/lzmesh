#!/usr/bin/env python3
"""R10 census: all e00 cells (R9 fails o+p, agree port-only==oracle).
Per HUF block: freq, olens, plens, omlens, pmlens, lens. JSONL out."""
import json, glob, os, subprocess, sys
from collections import Counter
from multiprocessing import Pool
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery')
from r8walk import split_blocks, huf_table
import battery as B

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
PR = ROOT + 'tmp/portrepo/'
R9 = PR + 'results/encbatt-r9/'
OUT = ROOT + 'tmp/encbatt/r10work/e00census.jsonl'

def run_cli(prog, data):
    p = subprocess.run([PR + prog, 'enc', 'e00'], input=data,
                       capture_output=True)
    return p.stdout

def parse_blocks(buf, data):
    blks, endok = split_blocks(buf)
    out = []
    off = 0
    for i, b in enumerate(blks):
        bs = b['ds']
        blk = data[off:off + bs]
        off += bs
        rec = {'blk': i, 'bs': bs, 'tag': b['tag'],
               'kind': b.get('kind'), 'blen': b['len']}
        if b['tag'] == 'COMP' and b.get('kind') == 'HUF':
            try:
                t = huf_table(buf, b)
            except Exception as e:
                rec['parsefail'] = str(e)
                out.append(rec)
                continue
            f = Counter(blk)
            rec['freq'] = [f.get(s, 0) for s in range(256)]
            rec['sl'] = t['symlens']
            rec['ml'] = t['mlens']
            rec['used'] = t['used']
        out.append(rec)
    return out, endok

def do_fail(arg):
    tag, vpath = arg
    data = open(vpath, 'rb').read()
    ob = run_cli('oracle_probe', data)
    pb = run_cli('port_cli', data)
    oB, oe = parse_blocks(ob, data)
    pB, pe = parse_blocks(pb, data)
    return {'tag': tag, 'fail': True, 'agree': ob == pb,
            'olen': len(ob), 'plen': len(pb), 'oB': oB, 'pB': pB}

def do_agree(arg):
    tag, data = arg
    pb = run_cli('port_cli', data)
    pB, pe = parse_blocks(pb, data)
    return {'tag': tag, 'fail': False, 'oB': pB, 'pB': pB,
            'olen': len(pb), 'plen': len(pb)}

def main():
    fails = {}
    for f in glob.glob(R9 + 'shard*/findings.jsonl'):
        for line in open(f):
            d = json.loads(line)
            if d['selector'] == '0xe00':
                fails[d['input']] = None
    vmap = {}
    for v in glob.glob(R9 + 'shard*/vectors/*-0xe00.bin'):
        vmap[os.path.basename(v)[:-len('-0xe00.bin')]] = v
    print(f'e00 fails={len(fails)} with-vec={sum(1 for t in fails if t in vmap)}',
          flush=True)
    agree = []
    n_in = 0
    for seed in range(77):
        for iid, data in B.corpus_for_seed(seed, 'full'):
            n_in += 1
            if iid not in fails:
                agree.append((iid, data))
    print(f'total inputs={n_in} agree={len(agree)}', flush=True)
    fres = [do_fail(a) for a in [(t, vmap[t]) for t in sorted(fails)
                               if t in vmap]]
    print(f'fails done', flush=True)
    ares = []
    for j, a in enumerate(agree):
        ares.append(do_agree(a))
        if (j + 1) % 2000 == 0:
            print(f'agree {j+1}/{len(agree)}', flush=True)
    n_qmdiff = 0
    with open(OUT, 'w') as f:
        for r in fres + ares:
            oB, pB = r['oB'], r['pB']
            for i, (o, p) in enumerate(zip(oB, pB)):
                if o.get('sl') and p.get('sl'):
                    if o['sl'] != p['sl']:
                        r.setdefault('symdiff_blks', []).append(i)
                    if o['ml'] != p['ml']:
                        r.setdefault('qmdiff_blks', []).append(i)
                        n_qmdiff += 1
            # drop freq for agree non-boundary? keep all, compress later
            f.write(json.dumps(r) + '\n')
    print(f'wrote {OUT} rows={len(fres)+len(ares)} qmdiff_blocks={n_qmdiff}',
          flush=True)

if __name__ == '__main__':
    main()
