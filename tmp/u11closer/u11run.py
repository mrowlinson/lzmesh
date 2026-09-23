#!/usr/bin/env python3
"""u11run — B-matrix runner. phases: gen l0 l1 l2 mok1 mok2 score."""
import os, subprocess, sys
from u11lib import *

R = os.path.dirname(os.path.abspath(__file__))
IN, OUT, LOG = f'{R}/inputs', f'{R}/out', f'{R}/logs/B'
D270 = open(f'{R}/work/D270').read().strip()
D265 = open(f'{R}/work/D265').read().strip()
HOST = f'{R}/u11probe_host'
S270 = f'{R}/u11probe_sim270'
S265 = f'{R}/u11probe_sim265'

def cells():
    C = []  # (name, bytes, level)
    # STP: P-grid + control
    for P in range(253, 263):
        C.append((f'stp-P{P}', island_cell(2000, 64, 64, P, seed=7), 5))
    C.append(('stp-CTL', xs64s(7, 2000), 5))
    # ISL: zeros/period4/rand × P
    for P in (1000, 5000, 10000, 21000):
        N = P + 4000
        C.append((f'isl-z{P}', island_cell(N, 64, 64, P, seed=11, fill=b'z'), 5))
        C.append((f'isl-p{P}', island_cell(N, 64, 64, P, seed=11, fill=b'p4'), 5))
        C.append((f'isl-r{P}', island_cell(N, 64, 64, P, seed=11), 5))
        C.append((f'isl-r{P}-noisl', xs64s(11, N), 5))
    # EXT runway: preset [P-k,P) = src tail [P-d-k,P-d)
    for k in (0, 2, 4, 6, 7, 8, 10):
        b = bytearray(island_cell(4000, 64, 64, 1000, seed=13))
        P, d = 1000, 64
        for i in range(k):
            b[P - k + i] = b[P - d - k + i]
        C.append((f'ext-k{k}', bytes(b), 5))
    C.append(('ext-CTL', xs64s(13, 4000), 5))
    # HBP pairs × L5/L9
    for N in (8190, 8191, 16382, 16383, 32766, 32767, 65534, 65535):
        t = textlike(11, N)
        C.append((f'hbp-{N}-L5', t, 5))
        C.append((f'hbp-{N}-L9', t, 9))
    # HB5 scan L5 / HB9 scan L9 (prefix-shared textlike)
    big = textlike(11, 69632)
    N = 8191
    while N <= 69631:
        C.append((f'hb5-{N}', big[:N], 5))
        N += 4096
    N = 8191
    while N <= 69631:
        C.append((f'hb9-{N}', big[:N], 9))
        N += 8192
    # DET
    C.append(('det-1M', textlike(11, 1 << 20), 5))
    return C

def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=120, **kw)

def enc_host(name, data, level):
    p = f'{IN}/{name}.bin'
    o = f'{OUT}/{name}.L0.lz'
    r = run([HOST, 'enc', p, o, str(level)], cwd=R)
    return r.stdout.strip()

def enc_sim(dev, binary, leg, name, level):
    p = f'{IN}/{name}.bin'
    o = f'{OUT}/{name}.{leg}.lz'
    r = run(['xcrun', 'simctl', 'spawn', dev, binary, 'enc', p, o, str(level)], cwd=R)
    return r.stdout.strip()

def dec_host(encpath, outpath, cap):
    r = run([HOST, 'dec', encpath, outpath, str(cap)], cwd=R)
    return r.stdout.strip()

def dec_sim(dev, binary, encpath, outpath, cap):
    r = run(['xcrun', 'simctl', 'spawn', dev, binary, 'dec', f'{R}/{encpath}', f'{R}/{outpath}',
             str(cap)], cwd=R)
    return r.stdout.strip()

def phase_gen():
    os.makedirs(IN, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(LOG, exist_ok=True)
    for name, data, level in cells():
        open(f'{IN}/{name}.bin', 'wb').write(data)
    # audit: h1cal + stride-cal uniqueness not needed here; record counts
    print('cells:', len(cells()))

def phase_enc(leg):
    f = {'L0': lambda n, d, l: enc_host(n, d, l),
         'L1': lambda n, d, l: enc_sim(D270, S270, 'L1', n, l),
         'L2': lambda n, d, l: enc_sim(D265, S265, 'L2', n, l)}[leg]
    n = 0
    for name, data, level in cells():
        if leg == 'L0' and name == 'det-1M':
            outs = []
            for rep in range(3):
                o = f'{OUT}/{name}.L0.r{rep}.lz'
                r = run([HOST, 'enc', f'inputs/{name}.bin', o, '5'], cwd=R)
                outs.append(r.stdout.strip())
            open(f'{LOG}/{name}.{leg}.log', 'w').write('\n'.join(outs) + '\n')
        else:
            out = f(name, data, level)
            open(f'{LOG}/{name}.{leg}.log', 'w').write(out + '\n')
        n += 1
        if n % 15 == 0:
            print(f'{leg} {n}/{len(cells())}', flush=True)
    print(f'{leg} done {n}')

def mok_rows():
    rows = []  # (encleg, decleg)
    for e in ('L0', 'L1', 'L2'):
        rows.append((e, 'L0'))
    rows += [('L0', 'L1'), ('L0', 'L2'), ('L1', 'L2'), ('L2', 'L1')]
    return rows

def phase_mok(part):
    rows = mok_rows()
    half = len(rows) // 2
    rows = rows[:half] if part == '1' else rows[half:]
    cs = cells()
    for i, (name, data, level) in enumerate(cs):
        if name == 'det-1M':
            continue
        res = []
        for e, d in rows:
            encp = f'out/{name}.{e}.lz'
            outp = f'out/{name}.{e}d{d}.raw'
            try:
                if d == 'L0':
                    r = dec_host(encp, outp, len(data))
                else:
                    dev, binary = (D270, S270) if d == 'L1' else (D265, S265)
                    r = dec_sim(dev, binary, encp, outp, len(data))
            except Exception as ex:
                r = f'EXC={type(ex).__name__}'
            got = open(f'{R}/{outp}', 'rb').read() if os.path.exists(f'{R}/{outp}') else b''
            res.append(f'{e}d{d}:{r}:mok={got == data}')
        open(f'{LOG}/{name}.mok{part}.log', 'w').write('\n'.join(res) + '\n')
        if (i + 1) % 15 == 0:
            print(f'mok{part} {i+1}/{len(cs)}', flush=True)
    print(f'mok{part} done')

def phase_score():
    lines = []
    same = tot = mokfail = walkfail = 0
    for name, data, level in cells():
        encs = {}
        for leg in ('L0', 'L1', 'L2'):
            p = f'{OUT}/{name}.{leg}.lz'
            encs[leg] = open(p, 'rb').read() if os.path.exists(p) else None
        tot += 1
        s = encs['L0'] is not None and encs['L0'] == encs['L1'] == encs['L2']
        same += s
        w = ' '.join(f'{l}:{walk(e)["ok"] if e else None}' for l, e in encs.items())
        if not all(e and walk(e)['ok'] and sum(walk(e)['sizes']) == len(data) for e in encs.values()):
            walkfail += 1
        m = []
        for part in ('1', '2'):
            lp = f'{LOG}/{name}.mok{part}.log'
            if os.path.exists(lp):
                m += open(lp).read().split()
        mokok = all(x.endswith('mok=True') for x in m) if m else None
        if mokok is False:
            mokfail += 1
        sp = [(l, walk(e)['sizes'][0] if e and walk(e)['ok'] else None) for l, e in encs.items()]
        lines.append(f'{name} N={len(data)} L={level} SAME={s} lens=' +
                     ','.join(str(len(e)) if e else 'X' for e in encs.values()) +
                     f' split0={sp} walk=[{w}] mok={mokok}')
    open(f'{R}/work/matrix.txt', 'w').write('\n'.join(lines) + '\n')
    print(f'cells={tot} same={same} walkfail={walkfail} mokfail={mokfail}')

if __name__ == '__main__':
    ph = sys.argv[1]
    {'gen': phase_gen, 'l0': lambda: phase_enc('L0'), 'l1': lambda: phase_enc('L1'),
     'l2': lambda: phase_enc('L2'), 'mok1': lambda: phase_mok('1'),
     'mok2': lambda: phase_mok('2'), 'score': phase_score}[ph]()
