#!/usr/bin/env python3
"""missp.py — miss-p controls: same prefix state, +1 match disabled. Measures see-p rate."""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import parse_log, replay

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

def encode_replay(data):
    with open('_missp_tmp.bin', 'wb') as f:
        f.write(data)
    p = subprocess.run(['./l9diff_enc', '_missp_tmp.bin'], capture_output=True, text=True)
    with open('_missp_tmp.log', 'w') as f:
        f.write(p.stdout)
    return '_missp_tmp.log'

for L in (5, 6):
    see_p5 = see_p9 = n = 0
    for i in range(25):
        src = f'corpus5/g5_L{L:02d}_{i:02d}.bin'
        data = bytearray(open(src, 'rb').read())
        P = 460
        # disable +1: mutate data[P+3] so trigram [B0,B1,X] is unique; keep mP == [(200,3)]
        orig = data[P + 3]
        done = False
        for cand in range(65, 91):
            if cand == orig:
                continue
            data[P + 3] = cand
            if matches_at(data, P + 1) == [] and matches_at(data, P) == [(200, 3)]:
                done = True
                break
        data[P + 3] = orig
        if done:
            data[P + 3] = cand
        if not done:
            print(f'L={L} i={i}: cannot isolate +1, SKIP')
            continue
        with open(os.path.join(OUT, f'missp_L{L}_{i:02d}.bin'), 'wb') as f:
            f.write(data)
        log = encode_replay(bytes(data))
        for lab, acc in (('L5', 's5'), ('L9', 's9')):
            info = parse_log(log, lab)
            if info is None or info['toks'] is None:
                print(f'L={L} i={i} {lab}: no RAW tokens?!'); continue
            ev, _ = replay(info, data)
            starts = [e[5] for e in ev if e[0] == 'tok']
            # see-p iff a match starts exactly at P
            if P in starts:
                if lab == 'L5':
                    see_p5 += 1
                else:
                    see_p9 += 1
        n += 1
    print(f'L={L}: isolated={n} see-p L5={see_p5}/{n} L9={see_p9}/{n}')
print('DONE')
