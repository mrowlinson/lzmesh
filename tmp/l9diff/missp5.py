#!/usr/bin/env python3
"""missp5.py — resolve L9-find-miss: per-case joins + kill-cand variation (perturbation check)."""
import os, subprocess, sys, glob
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
    with open('_m5_tmp.bin', 'wb') as f:
        f.write(data)
    p = subprocess.run(['./l9diff_enc', '_m5_tmp.bin'], capture_output=True, text=True)
    with open('_m5_tmp.log', 'w') as f:
        f.write(p.stdout)
    return '_m5_tmp.log'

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
            # record what IS at/after P+1 for diagnosis
            nx = sorted(s for s in starts if s > P + 1)
            out[lab] = f'other(next={nx[:2]})'
    return out

for pat, P, plen in (('corpus7/g7_p4_L6_*.bin', 460, 4), ('corpus7/g7_p4_L7_*.bin', 460, 4)):
    print(f'== {pat} ==')
    for src in sorted(glob.glob(pat)):
        base = os.path.basename(src)
        data0 = bytearray(open(src, 'rb').read())
        t0 = take_at(enc_takes(bytes(data0)), bytes(data0), P)
        mP1_ref = matches_at(data0, P + 1)
        # try TWO different kill cands
        cands_tried = []
        for cand in range(65, 91):
            if cand == data0[P]:
                continue
            data = bytearray(data0)
            data[P] = cand
            if matches_at(data, P) == [] and matches_at(data, P + 1) == mP1_ref:
                t = take_at(enc_takes(bytes(data)), bytes(data), P)
                if t is not None:
                    cands_tried.append((cand, t['L5'], t['L9']))
                    if len(cands_tried) >= 2:
                        break
        print(f'{base} orig=({t0["L5"]},{t0["L9"]}) ' +
              ' '.join(f'kill{chr(c)}=({a},{b})' for (c, a, b) in cands_tried))
print('DONE5')
