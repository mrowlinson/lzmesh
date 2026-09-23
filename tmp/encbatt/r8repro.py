#!/usr/bin/env python3
"""R8: repro all R7 e00 residual cells via direct CLI; verify (len,sha);
save outputs; first-diff + length/split analysis."""
import glob
import hashlib
import json
import os
import subprocess
import sys
from collections import Counter

PORT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
CAP = os.path.join(PORT, 'results/encbatt-r8foren')

def enc(binary, data, sel='e00'):
    p = subprocess.run([binary, 'enc', sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    assert p.returncode == 0, (binary, sel, p.returncode, p.stderr[:200])
    return p.stdout

def sha16(b):
    return hashlib.sha256(b).hexdigest()[:16]

def main():
    os.makedirs(CAP, exist_ok=True)
    fails = []
    vecmap = {}
    for f in sorted(glob.glob(PORT + '/results/encbatt-r7/shard*/findings.jsonl')):
        shard = os.path.dirname(f)
        for ln in open(f):
            r = json.loads(ln)
            if r['selector'] != '0xe00':
                continue
            fails.append(r)
            v = os.path.join(shard, 'vectors', f"{r['input']}-0xe00.bin")
            assert os.path.exists(v), v
            vecmap[(r['input'], r['selector'])] = v
    print(f'e00 fails: {len(fails)}')
    nverify = 0
    samelen = 0
    stats = Counter()
    multis = []
    for r in fails:
        v = vecmap[(r['input'], r['selector'])]
        data = open(v, 'rb').read()
        assert len(data) == r['size'], (r['input'], len(data), r['size'])
        ob = enc(PORT + '/oracle_probe', data)
        pb = enc(PORT + '/port_cli', data)
        ok = (len(ob) == r['o_len'] and len(pb) == r['p_len']
              and sha16(ob) == r['o_sha'] and sha16(pb) == r['p_sha'])
        if not ok:
            print('MISMATCH', r['input'], (len(ob), len(pb)),
                  (r['o_len'], r['p_len']))
            continue
        nverify += 1
        tag = r['input']
        open(os.path.join(CAP, tag + '.o'), 'wb').write(ob)
        open(os.path.join(CAP, tag + '.p'), 'wb').write(pb)
        if len(ob) == len(pb):
            samelen += 1
        # first diff offset
        fd = -1
        for i in range(min(len(ob), len(pb))):
            if ob[i] != pb[i]:
                fd = i
                break
        if fd == -1:
            fd = min(len(ob), len(pb))
        multi = len(data) > 16393
        if multi:
            multis.append(tag)
        kind = tag.split('-')[-1]
        stats[(kind, 'multi' if multi else 'small',
               'samelen' if len(ob) == len(pb) else ('portBIGGER' if len(pb) > len(ob) else 'portSMALLER'))] += 1
        if nverify <= 12 or not ok:
            print(f'{tag} n={len(data)} o={len(ob)} p={len(pb)} firstdiff={fd}')
    print(f'verified: {nverify}/{len(fails)} samelen={samelen} multis={len(multis)}')
    for k in sorted(stats):
        print(f'  {k}: {stats[k]}')
    json.dump(multis, open(os.path.join(CAP, 'multis.json'), 'w'))
    json.dump([r['input'] for r in fails], open(os.path.join(CAP, 'e00.json'), 'w'))

if __name__ == '__main__':
    main()
