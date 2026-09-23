#!/usr/bin/env python3
"""missp4.py — p-killed controls: table-presence rate per batch + recover (4,7) isolation."""
import os, subprocess, sys, glob, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import parse_log, replay

def matches_at(data, PP, minl=3, back=3000):
    out = []
    for q in range(max(0, PP - back), PP):
        ln = 0
        while PP + ln < len(data) and data[PP + ln] == data[q + ln]:
            ln += 1
        if ln >= minl:
            out.append((PP - q, ln))
    return sorted(out, key=lambda x: -x[1])

def enc_takes(data):
    with open('_m4_tmp.bin', 'wb') as f:
        f.write(data)
    p = subprocess.run(['./l9diff_enc', '_m4_tmp.bin'], capture_output=True, text=True)
    with open('_m4_tmp.log', 'w') as f:
        f.write(p.stdout)
    return '_m4_tmp.log'

def take_at(log, data, P):
    out = {}
    for lab in ('L5', 'L9'):
        info = parse_log(log, lab)
        if info is None or info['toks'] is None or info['modes'][1] != 'RAW':
            return None
        ev, _ = replay(info, data)
        starts = set(e[5] for e in ev if e[0] == 'tok')
        if P in starts and (P + 1) not in starts:
            out[lab] = 'p'
        elif (P + 1) in starts and P not in starts:
            out[lab] = 'p1'
        else:
            out[lab] = 'other'
    return out

# Part A: p-killed presence test per batch
batches = [
    ('corpus5/g5_L05_*.bin', 460, 3), ('corpus7/g7_p4_L6_*.bin', 460, 4),
    ('corpus7/g7_p4_L7_*.bin', 460, 4), ('corpus10/g10_p4_L24_*.bin', 460, 4),
    ('corpus10/g10_p5_L24_*.bin', 460, 5), ('corpus10/g10_p3_L24_*.bin', 460, 3),
    ('corpus7/g7b_*.bin', 560, 3),
]
for pat, P, plen in batches:
    pres5 = pres9 = agree = n = 0
    for src in sorted(glob.glob(pat)):
        data = bytearray(open(src, 'rb').read())
        mP0 = matches_at(data, P)
        if not mP0 or mP0[0][1] != plen:
            continue
        dA = mP0[0][0]
        # kill p: mutate data[P+plen-1] (last p byte) to break p-len below 3? need mP==[] : mutate P+2 (3rd byte)
        # mP needs data[P:P+plen]; break at P+1 (2nd byte): kills p (len<... first 2 bytes? len could still be... verify mP==[])
        # also must PRESERVE +1 (mP1 intact): +1 needs data[P+1:]: mutating P+1 BREAKS +1 TOO. INSTEAD mutate data[P] (first byte):
        # p needs data[P]; +1 needs data[P+1:] (P untouched ✓). Kills p (first byte differs from srcA[0]... need new data[P]!=srcA[0] AND no other len3 at P).
        orig = data[P]
        done = False
        mP1_ref = matches_at(data, P + 1)
        for cand in range(65, 91):
            if cand == orig:
                continue
            data[P] = cand
            if matches_at(data, P) == [] and matches_at(data, P + 1) == mP1_ref:
                done = True
                break
        if not done:
            continue
        t = take_at(enc_takes(bytes(data)), bytes(data), P)
        if t is None:
            continue
        n += 1
        # p killed: take-p1 ⟺ full-find@461 sees +1 (presence); take 'other'/p? p impossible (no match at P... 'p' means match-start at P)
        if t['L5'] == 'p1':
            pres5 += 1
        if t['L9'] == 'p1':
            pres9 += 1
        if t['L5'] == t['L9']:
            agree += 1
    print(f'{pat}: n={n} presence5={pres5}/{n} presence9={pres9}/{n} agree={agree}/{n}', flush=True)

# Part B: recover (4,7) isolation row
print('== (4,7) isolation ==', flush=True)
cont = collections.Counter()
n = 0
for src in sorted(glob.glob('corpus7/g7_p4_L7_*.bin')):
    data = bytearray(open(src, 'rb').read())
    P, plen = 460, 4
    t0 = take_at(enc_takes(bytes(data)), bytes(data), P)
    orig = data[P + plen]
    done = False
    for cand in range(65, 91):
        if cand == orig:
            continue
        data[P + plen] = cand
        mP = matches_at(data, P)
        mP1 = matches_at(data, P + 1)
        if mP == [(200, plen)] and (not mP1 or mP1[0][1] < 4):
            done = True
            break
    if not done:
        print(f'  {src}: no-isolate'); continue
    t1 = take_at(enc_takes(bytes(data)), bytes(data), P)
    if t1 is None:
        print(f'  {src}: replay-fail'); continue
    cont[(t0['L5'], t0['L9'], t1['L5'] == 'p', t1['L9'] == 'p')] += 1
    n += 1
print(f'(4,7) n={n}:')
for k in sorted(cont):
    print(f'   orig5={k[0]} orig9={k[1]} see5={k[2]} see9={k[3]} : {cont[k]}')
print('DONE4')
