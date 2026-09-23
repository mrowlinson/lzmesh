#!/usr/bin/env python3
"""u11score — controls run + behavioral scoring + verdict lines."""
import os, subprocess
from u11lib import *
R = os.path.dirname(os.path.abspath(__file__))
IN, OUT, LOG = f'{R}/inputs', f'{R}/out', f'{R}/logs/B'
D270 = open(f'{R}/work/D270').read().strip()
D265 = open(f'{R}/work/D265').read().strip()

def run(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120, cwd=R)
        return r.stdout.strip()
    except Exception as ex:
        return f'EXC={type(ex).__name__}'

def enc(name, leg):
    p, o = f'{IN}/{name}.bin', f'{OUT}/{name}.{leg}.lz'
    lvl = '5'
    if leg == 'L0':
        return run([f'{R}/u11probe_host', 'enc', p, o, lvl])
    dev, b = (D270, f'{R}/u11probe_sim270') if leg == 'L1' else (D265, f'{R}/u11probe_sim265')
    return run(['xcrun', 'simctl', 'spawn', dev, b, 'enc', p, o, lvl])

def dec(encp, outp, cap, leg):
    if leg == 'L0':
        return run([f'{R}/u11probe_host', 'dec', f'{R}/{encp}', f'{R}/{outp}', str(cap)])
    dev, b = (D270, f'{R}/u11probe_sim270') if leg == 'L1' else (D265, f'{R}/u11probe_sim265')
    return run(['xcrun', 'simctl', 'spawn', dev, b, 'dec', f'{R}/{encp}', f'{R}/{outp}', str(cap)])

def block0(enc):
    t = enc[0]
    if t == 0x00:
        ds = struct.unpack_from('<I', enc, 1)[0]
        return enc[:5 + ds]
    if t == 0x01:
        fo = struct.unpack_from('<H', enc, 7)[0]
        return enc[:fo + 10]
    return enc[:1]

# --- controls: pure zeros / pure period4 at ISL sizes ---
ctls = []
for P in (1000, 5000, 10000, 21000):
    N = P + 4000
    ctls.append((f'ctl-z{P}', bytes(N)))
    ctls.append((f'ctl-p{P}', bytes((i % 4 for i in range(N)))))
for name, data in ctls:
    open(f'{IN}/{name}.bin', 'wb').write(data)
if os.path.exists(f'{LOG}/ctl-z1000.ctl.log'):
    print('controls cached, skip rerun')
else:
    ctls = ctls
for name, data in ([] if os.path.exists(f'{LOG}/ctl-z1000.ctl.log') else ctls):
    r = [enc(name, l) for l in ('L0', 'L1', 'L2')]
    m = []
    for e, d in (('L0', 'L0'), ('L1', 'L0'), ('L2', 'L0'), ('L0', 'L1'), ('L0', 'L2'),
                 ('L1', 'L2'), ('L2', 'L1')):
        rr = dec(f'out/{name}.{e}.lz', f'out/{name}.{e}d{d}.raw', len(data), d)
        got = open(f'{R}/out/{name}.{e}d{d}.raw', 'rb').read()
        m.append(f'{e}d{d}:{rr}:mok={got == data}')
    open(f'{LOG}/{name}.ctl.log', 'w').write('enc=' + str(r) + '\nmok=' + str(m) + '\n')
    print(name, r, all(x.endswith('mok=True') for x in m), flush=True)

# --- scoring ---
def E(name, leg):
    p = f'{OUT}/{name}.{leg}.lz'
    return open(p, 'rb').read()

L = []
# STP pattern
L.append('== STP (P-grid, N=2000 d64 L64 L5) ==')
cl = {l: len(E('stp-CTL', l)) for l in ('L0', 'L1', 'L2')}
for P in range(253, 263):
    row = []
    for l in ('L0', 'L1', 'L2'):
        e = E(f'stp-P{P}', l)
        w = walk(e)
        row.append(f'{l}:len={len(e)} d={len(e)-cl[l]} nb={len(w["sizes"])} sp0={w["sizes"][0]}')
    L.append(f'P={P} ' + ' | '.join(row))
L.append(f'CTL lens={cl}')
# ISL
L.append('== ISL (S(d64,L64)) ==')
for P in (1000, 5000, 10000, 21000):
    for fill, ctl in (('z', f'ctl-z{P}'), ('p', f'ctl-p{P}')):
        row = []
        for l in ('L0', 'L1', 'L2'):
            e, c = E(f'isl-{fill}{P}', l), E(ctl, l)
            w = walk(e)
            row.append(f'{l}:len={len(e)} dctl={len(e)-len(c)} nb={len(w["sizes"])}')
        L.append(f'isl-{fill}{P} ' + ' | '.join(row))
    row = []
    for l in ('L0', 'L1', 'L2'):
        e, c = E(f'isl-r{P}', l), E(f'isl-r{P}-noisl', l)
        w, wc = walk(e), walk(c)
        tag = 'RAW' if w['tags'] == [0, 255] else 'COMP'
        row.append(f'{l}:len={len(e)} d={len(e)-len(c)} {tag} nb={len(w["sizes"])}')
    L.append(f'isl-r{P} ' + ' | '.join(row))
# EXT
L.append('== EXT (runway k) ==')
for k in (0, 2, 4, 6, 7, 8, 10):
    row = []
    for l in ('L0', 'L1', 'L2'):
        e = E(f'ext-k{k}', l)
        row.append(f'{l}:len={len(e)} sha8={sha(e)[:8]}')
    L.append(f'k={k} ' + ' | '.join(row))
# HBP flips: block0 bytes compare within pair
L.append('== HBP (block0-flip per pair/level/leg) ==')
for N in (8190, 16382, 32766, 65534):
    for lv in (5, 9):
        row = []
        for l in ('L0', 'L1', 'L2'):
            a, b = E(f'hbp-{N}-L{lv}', l), E(f'hbp-{N+1}-L{lv}', l)
            wa, wb = walk(a), walk(b)
            flip = block0(a) != block0(b)[:len(block0(a))]
            row.append(f'{l}:flip={flip} nb={len(wa["sizes"])}/{len(wb["sizes"])} '
                       f'sp0={wa["sizes"][0]}/{wb["sizes"][0]}')
        L.append(f'pair({N},{N+1})L{lv} ' + ' | '.join(row))
# HB5 constancy / HB9 series
L.append('== HB5 split0 series ==')
for l in ('L0', 'L1', 'L2'):
    s = []
    N = 8191
    while N <= 69631:
        s.append(str(walk(E(f'hb5-{N}', l))['sizes'][0]))
        N += 4096
    L.append(f'{l}: ' + ','.join(s))
L.append('== HB9 split0 series ==')
for l in ('L0', 'L1', 'L2'):
    s = []
    N = 8191
    while N <= 69631:
        s.append(str(walk(E(f'hb9-{N}', l))['sizes'][0]))
        N += 8192
    L.append(f'{l}: ' + ','.join(s))
# det MOK
L.append('== DET MOK ==')
for l in ('L0', 'L1', 'L2'):
    src = 'det-1M.L0.r0.lz' if l == 'L0' else f'det-1M.{l}.r0.lz'
    r = dec(f'out/{src}', f'out/det-1M.{l}.mok.raw', 1 << 20, 'L0')
    got = open(f'{R}/out/det-1M.{l}.mok.raw', 'rb').read()
    want = open(f'{IN}/det-1M.bin', 'rb').read()
    L.append(f'{l}: {r} mok={got == want}')
open(f'{R}/work/verdict.txt', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
