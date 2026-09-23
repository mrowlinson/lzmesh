#!/usr/bin/env python3
"""R10-R1b: mfreq + PM rungs for s08/s22 meta divergence."""
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import split_blocks, huf_table
from r9pm import PM, port_cmp, mk_cmp
from r8fit import mfreq_of

W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r10work/'
new_cmp = mk_cmp(None, 'insert')  # FIX-I: (weight, pool-index)

for tag in ('s08', 's22'):
    ob = open(W + tag + '.o', 'rb').read()
    pb = open(W + tag + '.p', 'rb').read()
    oB, = split_blocks(ob)[0]
    pB, = split_blocks(pb)[0]
    ot = huf_table(ob, oB)
    pt = huf_table(pb, pB)
    print(f'=== {tag}')
    print('  omlens=', ot['mlens'], ' pmlens=', pt['mlens'])
    print('  vals_equal=', ot['vals'] == pt['vals'])
    mf = mfreq_of(ot['symlens'])
    print('  mfreq=', mf)
    dc_o = sum(mf[v] * ot['mlens'][v] for v in range(11))
    dc_p = sum(mf[v] * pt['mlens'][v] for v in range(11))
    print(f'  meta data cost: oracle={dc_o} port={dc_p} (tie={dc_o==dc_p})')
    for q in (2, 3, 4, 5):
        pm1 = PM(mf, 11)
        lo = pm1.solve(q, port_cmp)
        pm2 = PM(mf, 11)
        ln = pm2.solve(q, new_cmp)
        mo = 'O' if lo == ot['mlens'] else ('o' if (lo and sum(mf[v]*lo[v] for v in range(11))==dc_o) else '.')
        mp = 'P' if (lo == pt['mlens']) else '.'
        no = 'O' if ln == ot['mlens'] else ('o' if (ln and sum(mf[v]*ln[v] for v in range(11))==dc_o) else '.')
        np_ = 'P' if (ln == pt['mlens']) else '.'
        print(f'  q{q}: old={lo} [{mo}{mp}] new={ln} [{no}{np_}]')
