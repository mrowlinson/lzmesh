#!/usr/bin/env python3
"""R10-R1: frame-parse s08/s22 .o/.p, localize byte divergence."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import split_blocks, huf_table, u16le, u32le

W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r10work/'

def byte_diffs(a, b):
    n = max(len(a), len(b))
    out = []
    for i in range(n):
        x = a[i] if i < len(a) else None
        y = b[i] if i < len(b) else None
        if x != y:
            out.append((i, x, y))
    return out

for tag in ('s08', 's22'):
    ob = open(W + tag + '.o', 'rb').read()
    pb = open(W + tag + '.p', 'rb').read()
    print(f'=== {tag}: olen={len(ob)} plen={len(pb)}')
    oblks, oend = split_blocks(ob)
    pblks, pend = split_blocks(pb)
    print('  oblocks:', [(b['tag'], b.get('kind'), b.get('ds'), b.get('bo'), b.get('fo'), b.get('len'), b.get('lit_m'), b.get('tokc'), b.get('lenc'), b.get('litc'), b.get('distc')) for b in oblks], 'endok=', oend)
    print('  pblocks:', [(b['tag'], b.get('kind'), b.get('ds'), b.get('bo'), b.get('fo'), b.get('len'), b.get('lit_m'), b.get('tokc'), b.get('lenc'), b.get('litc'), b.get('distc')) for b in pblks], 'endok=', pend)
    # header bytes
    print('  o head:', ob[:12].hex())
    print('  p head:', pb[:12].hex())
    d = byte_diffs(ob, pb)
    print(f'  ndiff={len(d)} first12:', [(i, f'{x:02x}' if x is not None else '-', f'{y:02x}' if y is not None else '-') for i, x, y in d[:12]])
    print(f'  last6:', [(i, f'{x:02x}' if x is not None else '-', f'{y:02x}' if y is not None else '-') for i, x, y in d[-6:]])
    for i, (oB, pB) in enumerate(zip(oblks, pblks)):
        if oB['tag'] == 'COMP' and oB.get('kind') == 'HUF':
            try:
                ot = huf_table(ob, oB)
                pt = huf_table(pb, pB)
            except Exception as e:
                print(f'  blk{i}: PARSEFAIL {e}')
                continue
            print(f'  blk{i}: symlens_equal={ot["symlens"]==pt["symlens"]} mlens_equal={ot["mlens"]==pt["mlens"]} bm_equal={ot["bm"]==pt["bm"]} used o/p={ot["used"]}/{pt["used"]}')
            print(f'    omlens={ot["mlens"]} pmlens={pt["mlens"]}')
            print(f'    olanes={ot["lanes"]} ib={ot["ib"]}')
            print(f'    planes={pt["lanes"]} ib={pt["ib"]}')
            if ot['symlens'] != pt['symlens']:
                dd = [(s, ot['symlens'][s], pt['symlens'][s]) for s in range(256) if ot['symlens'][s] != pt['symlens'][s]]
                print(f'    symdiffs n={len(dd)}:', dd[:16])
            if ot['mlens'] != pt['mlens']:
                print(f'    META DIFF (should be equal per R9!)')
