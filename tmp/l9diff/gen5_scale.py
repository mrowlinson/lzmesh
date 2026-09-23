#!/usr/bin/env python3
"""gen5_scale.py — scale L in {3..8} x 25 MATERIALIZED seeds. Filter at gen time via own harness."""
import os, random, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import parse_log, replay

OUT = sys.argv[1] if len(sys.argv) > 1 else "corpus5"
os.makedirs(OUT, exist_ok=True)
LO = b"abcdefghijklmnopqrstuvwxyz0123456789"
P = 460

def build(seed, L, dA=200, dB=150, pre=260):
    r = random.Random(seed)
    srcB = bytes(r.randrange(65, 91) for _ in range(L + 1))
    a0 = r.randrange(65, 91)
    a3 = r.randrange(65, 91)
    while a3 == srcB[2]:
        a3 = r.randrange(65, 91)
    srcA = bytes([a0]) + srcB[0:2] + bytes([a3]) + bytes(r.randrange(65, 91) for _ in range(6))
    cap = r.randrange(65, 91)
    while cap == srcB[L]:
        cap = r.randrange(65, 91)
    needle = bytes([a0]) + srcB[:L] + bytes([cap])
    posA = pre
    Pn = posA + dA
    posB = Pn - dB
    assert Pn == P
    FA = bytearray(r.choice(LO) for _ in range(pre))
    FB = bytes(r.choice(LO) for _ in range(posB - (posA + len(srcA))))
    FC = bytearray(r.choice(LO) for _ in range(Pn - (posB + len(srcB))))
    if FC[-1] == FA[-1]:
        FC[-1] = (FC[-1] + 1) % 10 + 48  # keep digit, force differ
        if FC[-1] == FA[-1]:
            FC[-1] = 97
    tail = bytes(needle) + bytes(r.choice(LO) for _ in range(60))
    return bytes(FA) + srcA + FB + srcB + bytes(FC) + needle + tail

def matches_at(data, PP, minl=3):
    out = []
    for q in range(max(0, PP - 3000), PP):
        ln = 0
        while PP + ln < len(data) and data[PP + ln] == data[q + ln]:
            ln += 1
        if ln >= minl:
            out.append((PP - q, ln))
    return sorted(out, key=lambda x: -x[1])

def materialized_L5L9(data):
    """Encode both, replay both, return (ok, dec5, dec9) where dec in {'p','p1','other'}."""
    with open('_gen5_tmp.bin', 'wb') as f:
        f.write(data)
    subprocess.run(['./l9diff_enc', '_gen5_tmp.bin'], capture_output=True, text=True, check=True)
    # l9diff_enc prints to stdout; rerun capturing
    p = subprocess.run(['./l9diff_enc', '_gen5_tmp.bin'], capture_output=True, text=True)
    txt = p.stdout
    with open('_gen5_tmp.log', 'w') as f:
        f.write(txt)
    decs = []
    for lab in ('L5', 'L9'):
        info = parse_log('_gen5_tmp.log', lab)
        if info is None or info['toks'] is None or info['modes'][1] != 'RAW':
            return False, None, None
        ev, end = replay(info, data)
        starts = {}
        for e in ev:
            if e[0] == 'tok':
                _, i, t, ls, le, ms, me, nd, rep, di = e
                if ms == P:
                    starts['p'] = (me - ms, t)
                if ms == P + 1:
                    starts['p1'] = (me - ms, t)
        if 'p' in starts and 'p1' not in starts:
            decs.append('p')
        elif 'p1' in starts and 'p' not in starts:
            decs.append('p1')
        else:
            return False, None, None
    return True, decs[0], decs[1]

import collections
TARGET = 25
rates = {}
for L in (3, 4, 5, 6, 7, 8):
    got = 0
    seed = 100000 + L * 1000
    div = 0
    decs = collections.Counter()
    while got < TARGET:
        data = build(seed, L)
        mP = matches_at(data, P)
        mP1 = matches_at(data, P + 1)
        if mP != [(200, 3)] or mP1 != [(151, L)]:
            seed += 1
            continue
        ok, d5, d9 = materialized_L5L9(data)
        if not ok:
            seed += 1
            continue
        with open(os.path.join(OUT, f'g5_L{L:02d}_{got:02d}.bin'), 'wb') as f:
            f.write(data)
        decs[(d5, d9)] += 1
        if d5 != d9:
            div += 1
        got += 1
        seed += 1
    rates[L] = (div, dict(decs))
    print(f'L={L}: div={div}/{TARGET} {dict(decs)}', flush=True)
print('RATES:', rates)
print('DONE')
