#!/usr/bin/env python3
"""missp2.py — per-case join: original take x isolated see-p, both levels. L in {4,5,6,7}."""
import os, subprocess, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import parse_log, replay

P = 460
OUT = 'corpus_missp'
os.makedirs(OUT, exist_ok=True)

def matches_at(data, PP, minl=3):
    out = []
    for q in range(max(0, PP - 3000), PP):
        ln = 0
        while PP + ln < len(data) and data[PP + ln] == data[q + ln]:
            ln += 1
        if ln >= minl:
            out.append((PP - q, ln))
    return sorted(out, key=lambda x: -x[1])

def enc_replay(data):
    with open('_m2_tmp.bin', 'wb') as f:
        f.write(data)
    p = subprocess.run(['./l9diff_enc', '_m2_tmp.bin'], capture_output=True, text=True)
    with open('_m2_tmp.log', 'w') as f:
        f.write(p.stdout)
    return '_m2_tmp.log'

def take_at_P(log, data):
    """'p' if match starts at P, 'p1' if at P+1, else 'other' — per level."""
    out = {}
    for lab in ('L5', 'L9'):
        info = parse_log(log, lab)
        ev, _ = replay(info, data)
        starts = set(e[5] for e in ev if e[0] == 'tok')
        if P in starts and (P + 1) not in starts:
            out[lab] = 'p'
        elif (P + 1) in starts and P not in starts:
            out[lab] = 'p1'
        else:
            out[lab] = 'other'
    return out

for L in (4, 5, 6, 7):
    cont = collections.Counter()
    agree_see = agree_take = n = 0
    for i in range(25):
        data = bytearray(open(f'corpus5/g5_L{L:02d}_{i:02d}.bin', 'rb').read())
        # original takes (re-encode for uniformity)
        log0 = enc_replay(bytes(data))
        t0 = take_at_P(log0, bytes(data))
        # isolated: mutate P+3
        orig = data[P + 3]
        done = False
        for cand in range(65, 91):
            if cand == orig:
                continue
            data[P + 3] = cand
            if matches_at(data, P + 1) == [] and matches_at(data, P) == [(200, 3)]:
                done = True
                break
        if not done:
            print(f'L={L} i={i}: no-isolate SKIP')
            continue
        with open(os.path.join(OUT, f'm2_L{L}_{i:02d}.bin'), 'wb') as f:
            f.write(data)
        log1 = enc_replay(bytes(data))
        t1 = take_at_P(log1, bytes(data))
        # isolated take-p ⟺ see-p
        s5 = (t1['L5'] == 'p')
        s9 = (t1['L9'] == 'p')
        cont[(t0['L5'], t0['L9'], s5, s9)] += 1
        if s5 == s9:
            agree_see += 1
        n += 1
    print(f'L={L} n={n} see-agree={agree_see}/{n}')
    for k in sorted(cont):
        print(f'   orig5={k[0]} orig9={k[1]} see5={k[2]} see9={k[3]} : {cont[k]}')
print('DONE')
