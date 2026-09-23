#!/usr/bin/env python3
"""agg2.py — per-corpus maxima, exact-sum pileup, stream contexts."""
import re, glob, os, collections
base = os.path.dirname(os.path.abspath(__file__))
streams = {}  # short -> list of block dicts + walk line
for fn in sorted(glob.glob(os.path.join(base, 'sweep', '*.txt'))):
    short = os.path.basename(fn)
    blocks = []
    walk = ''
    for line in open(fn):
        if line.startswith('BLOCK'):
            m = re.search(r'BLOCK i=(\d+) (RAW|COMP) pos=(\d+) ds=(\d+)(.*)', line)
            if m:
                d = {'i': int(m.group(1)), 'kind': m.group(2), 'pos': int(m.group(3)), 'ds': int(m.group(4))}
                for k in ['tok', 'len', 'lit', 'dist', 'sum', 'sum16', 'scratch', 'fo', 'bs', 'blen']:
                    mm = re.search(r'\b%s=(\d+)' % k, line)
                    if mm:
                        d[k] = int(mm.group(1))
                fl = re.search(r'flags=(0x[0-9a-f]+)', line)
                if fl:
                    d['flags'] = fl.group(1)
                blocks.append(d)
        if line.startswith('WALK_END'):
            walk = line.strip()
    streams[short] = (blocks, walk)

print('== per-stream comp-block maxima (tok,len,lit,dist,sum) ==')
for short in sorted(streams):
    blocks, walk = streams[short]
    comp = [b for b in blocks if b['kind'] == 'COMP']
    if not comp:
        print('%-28s %s' % (short, walk[:100]))
        continue
    mt = max(b['tok'] for b in comp)
    ml = max(b.get('len', 0) for b in comp)
    mi = max(b.get('lit', 0) for b in comp)
    md = max(b.get('dist', 0) for b in comp)
    ms = max(b['sum'] for b in comp)
    nraw = sum(1 for b in blocks if b['kind'] == 'RAW')
    print('%-28s ncomp=%-3d nraw=%d maxtok=%-6d maxlen=%-6d maxlit=%-6d maxdist=%-6d maxsum=%d' % (short, len(comp), nraw, mt, ml, mi, md, ms))

print()
print('== exact sum pileup [62430..62454] ==')
h = collections.Counter()
for short, (blocks, walk) in streams.items():
    for b in blocks:
        if b['kind'] == 'COMP' and 62430 <= b['sum'] <= 62454:
            h[b['sum']] += 1
for s in sorted(h):
    print('  sum=%d: %d' % (s, h[s]))

print()
print('== streams with tok>=14000: full context ==')
for short in sorted(streams):
    blocks, walk = streams[short]
    comp = [b for b in blocks if b['kind'] == 'COMP']
    if comp and max(b['tok'] for b in comp) >= 14000:
        print('--- %s | %s' % (short, walk[:150]))
        for b in blocks:
            if b['kind'] == 'RAW':
                print('    i=%d RAW ds=%d' % (b['i'], b['ds']))
            else:
                print('    i=%d COMP ds=%-7d tok=%-6d len=%-6d lit=%-6d dist=%-6d sum=%-6d sum16=%d sc=%d flags=%s' % (
                    b['i'], b['ds'], b['tok'], b.get('len'), b.get('lit'), b.get('dist'), b['sum'], b['sum16'], b.get('scratch'), b.get('flags')))

print()
print('== streams containing RAW blocks ==')
for short in sorted(streams):
    blocks, walk = streams[short]
    raw = [b for b in blocks if b['kind'] == 'RAW']
    if raw:
        print('--- %s | %s' % (short, walk[:150]))
        for b in blocks:
            if b['kind'] == 'RAW':
                print('    i=%d RAW ds=%d' % (b['i'], b['ds']))
            else:
                print('    i=%d COMP ds=%-7d tok=%-6d len=%-6d lit=%-6d dist=%-6d sum=%-6d' % (
                    b['i'], b['ds'], b['tok'], b.get('len'), b.get('lit'), b.get('dist'), b['sum']))
