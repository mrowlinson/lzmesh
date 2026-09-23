#!/usr/bin/env python3
"""R8: validate r8pm (v0 key) against all .qx L/M rows. Prints mismatches."""
import glob, os, re, sys, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r8pm import pm_solve

def parse_qx(path):
    rows = {}
    cur = None
    for ln in open(path, errors='replace'):
        ln = ln.strip()
        m = re.match(r'L q=(\d+) qm=(\d+) S: (.*) M: (.*)$', ln)
        if m:
            q, qm = int(m.group(1)), int(m.group(2))
            S = dict((int(a), int(b)) for a, b in
                     (t.split(':') for t in m.group(3).split()))
            M = dict((int(a), int(b)) for a, b in
                     (t.split(':') for t in m.group(4).split()))
            cur = (q, qm)
            rows[cur] = {'S': S, 'M': M}
    return rows

def bitmap_gather_mfreq(lens256):
    bm = 0
    for g in range(32):
        for j in range(8):
            if lens256[g * 8 + j]:
                bm |= (1 << g)
                break
    vals = []
    for g in range(32):
        if bm & (1 << g):
            for j in range(8):
                vals.append(lens256[g * 8 + j])
    mf = [0] * 11
    for v in vals:
        mf[v] += 1
    return mf, len(vals)

def main():
    t0 = time.time()
    nsym_ok = nsym_bad = nmeta_ok = nmeta_bad = nfail_agree = 0
    bad = []
    ncells = 0
    for cache in ['qxcache', 'qxcache2']:
        for bn in sorted(glob.glob(f'{cache}/*.bin')):
            if bn.endswith('_in.bin'):
                continue
            base = bn[:-4]
            qx = base + '.qx'
            if not os.path.exists(qx):
                continue
            ncells += 1
            d = open(bn, 'rb').read()
            f = Counter(d)
            freq = [f.get(i, 0) for i in range(256)]
            rows = parse_qx(qx)
            sym_cache = {}
            for (q, qm), r in rows.items():
                if q not in sym_cache:
                    sym_cache[q] = pm_solve(freq, 256, q)
                got = sym_cache[q]
                want = r['S']
                if got is None:
                    nsym_bad += 1
                    bad.append((base, q, qm, 'sym-NONE'))
                    continue
                gotd = {i: got[i] for i in range(256) if got[i]}
                if gotd == want:
                    nsym_ok += 1
                else:
                    nsym_bad += 1
                    bad.append((base, q, qm, 'sym-DIFF'))
                    continue
                # meta check
                mf, u = bitmap_gather_mfreq(got)
                m = pm_solve(mf, 11, qm)
                if m is None:
                    nmeta_bad += 1
                    bad.append((base, q, qm, 'meta-NONE'))
                    continue
                md = {i: m[i] for i in range(11) if m[i]}
                if md == r['M']:
                    nmeta_ok += 1
                else:
                    nmeta_bad += 1
                    bad.append((base, q, qm, 'meta-DIFF'))
    dt = time.time() - t0
    print(f'cells={ncells} sym: ok={nsym_ok} bad={nsym_bad} | meta: ok={nmeta_ok} bad={nmeta_bad} | {dt:.1f}s')
    for b in bad[:40]:
        print(b)
    if len(bad) > 40:
        print(f'... +{len(bad)-40} more')

if __name__ == '__main__':
    main()
