#!/usr/bin/env python3
# M39 emission sweep: encode fixed corpus with a port_cli, record rc/sha/len.
# Usage: sweep.py <port_cli> <out.json>
import hashlib, json, subprocess, sys, os

CLI, OUT = sys.argv[1], sys.argv[2]
ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom'
LEVELS = ['e00', 'e01', 'e05', 'e09']

def corpus():
    c = {}
    c['empty'] = b''
    c['zeros-4k'] = bytes(4096)
    c['text-2k'] = (b'The quick brown fox jumps over the lazy dog. ' * 48)[:2048]
    import random
    for s in (1, 2, 3):
        r = random.Random(s)
        c[f'rand{s}-1k'] = bytes(r.randrange(256) for _ in range(1024))
    for p in range(9, 57):
        pat = bytes((i * 31 + 7) % 256 for i in range(p))
        c[f'per{p:02d}-200'] = (pat * (200 // p + 1))[:200]
    c['per09-run'] = b'A' * 200
    c['ab-200'] = b'ab' * 100
    vdir = os.path.join(ROOT, 'tmp/portrepo/tests/unit/vectors')
    if os.path.isdir(vdir):
        for f in sorted(os.listdir(vdir)):
            if f.endswith('.bin'):
                c['vec-' + f] = open(os.path.join(vdir, f), 'rb').read()
    return c

rows = {}
for name, data in corpus().items():
    for lv in LEVELS:
        try:
            p = subprocess.run([CLI, 'enc', lv], input=data,
                               capture_output=True, timeout=60)
            rows[f'{name}@{lv}'] = {
                'rc': p.returncode,
                'len': len(p.stdout),
                'sha': hashlib.sha256(p.stdout).hexdigest()[:16],
                'first': p.stdout[:1].hex() if p.stdout else '',
            }
        except subprocess.TimeoutExpired:
            rows[f'{name}@{lv}'] = {'rc': 'TIMEOUT', 'len': -1, 'sha': '', 'first': ''}
json.dump(rows, open(OUT, 'w'), indent=0, sort_keys=True)
print(f'sweep: {len(rows)} cells -> {OUT}')
