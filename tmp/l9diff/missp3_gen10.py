#!/usr/bin/env python3
"""missp3+gen10.py — isolate gen7/7b (see-p per case) + gen10 (plen4 vs long +1)."""
import os, random, subprocess, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import parse_log, replay
LO = b"abcdefghijklmnopqrstuvwxyz0123456789"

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
    with open('_m3_tmp.bin', 'wb') as f:
        f.write(data)
    p = subprocess.run(['./l9diff_enc', '_m3_tmp.bin'], capture_output=True, text=True)
    with open('_m3_tmp.log', 'w') as f:
        f.write(p.stdout)
    return '_m3_tmp.log'

def takes_at(log, data, P):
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

print('== missp3: isolate gen7/7b ==')
import glob
for pat, P, plen in (('corpus7/g7_p4_L7_*.bin', 460, 4), ('corpus7/g7_p4_L6_*.bin', 460, 4),
                     ('corpus7/g7_p5_L7_*.bin', 460, 5), ('corpus7/g7b_*.bin', 560, 3)):
    cont = collections.Counter()
    n = 0
    for src in sorted(glob.glob(pat)):
        data = bytearray(open(src, 'rb').read())
        t0 = takes_at(enc_takes(bytes(data)), bytes(data), P)
        # isolate: mutate cap at P+plen (keep mP, kill +1-best)
        mP0 = matches_at(data, P)
        dA = mP0[0][0]
        orig = data[P + plen]
        done = False
        for cand in range(65, 91):
            if cand == orig:
                continue
            data[P + plen] = cand
            mP = matches_at(data, P)
            mP1 = matches_at(data, P + 1)
            # +1 best must drop below original L (kill the designed +1); p intact
            if mP == [(dA, plen)] and (not mP1 or mP1[0][1] < 4 or (mP1[0][0] == dA + 1)):
                # ensure no +1 worth taking: best +1 len < 4 (below lazy interest)
                if not mP1 or mP1[0][1] < 4:
                    done = True
                    break
        if not done:
            print(f'  {src}: no-isolate SKIP')
            continue
        t1 = takes_at(enc_takes(bytes(data)), bytes(data), P)
        if t1 is None:
            print(f'  {src}: replay-fail SKIP')
            continue
        cont[(t0['L5'], t0['L9'], t1['L5'] == 'p', t1['L9'] == 'p')] += 1
        n += 1
    print(f'{pat} n={n}:')
    for k in sorted(cont):
        print(f'   orig5={k[0]} orig9={k[1]} see5={k[2]} see9={k[3]} : {cont[k]}')
    print(flush=True)

print('== gen10: plen>=4 vs long +1 ==')
os.makedirs('corpus10', exist_ok=True)
P = 460
def build10(seed, plen, L, dA=200, dB=150, pre=260):
    r = random.Random(seed)
    srcB = bytes(r.randrange(65, 91) for _ in range(L + 1))
    assert plen - 1 <= L
    a0 = r.randrange(65, 91)
    a_cap = r.randrange(65, 91)
    while a_cap == srcB[plen - 1]:
        a_cap = r.randrange(65, 91)
    srcA = bytes([a0]) + srcB[:plen - 1] + bytes([a_cap]) + bytes(r.randrange(65, 91) for _ in range(6))
    cap = r.randrange(65, 91)
    while cap == srcB[L]:
        cap = r.randrange(65, 91)
    needle = bytes([a0]) + srcB[:L] + bytes([cap])
    posA = pre
    Pn = posA + dA
    posB = Pn - dB
    FA = bytearray(r.choice(LO) for _ in range(pre))
    FB = bytes(r.choice(LO) for _ in range(posB - (posA + len(srcA))))
    FC = bytearray(r.choice(LO) for _ in range(Pn - (posB + len(srcB))))
    if FC[-1] == FA[-1]:
        FC[-1] = (FC[-1] + 5) % 10 + 48
    tail = bytes(needle) + bytes(r.choice(LO) for _ in range(60))
    return bytes(FA) + srcA + FB + srcB + bytes(FC) + needle + tail
for (plen, L) in ((4, 24), (3, 24), (5, 24), (6, 20)):
    got = 0
    seed = 800000 + plen * 1000 + L
    res = []
    tries = 0
    while got < 8 and tries < 400:
        tries += 1
        data = build10(seed, plen, L)
        seed += 1
        mP = matches_at(data, P)
        mP1 = matches_at(data, P + 1)
        if mP != [(200, plen)] or not mP1 or mP1[0] != (151, L):
            continue
        t = takes_at(enc_takes(data), data, P)
        if t is None or 'other' in (t['L5'], t['L9']):
            continue
        with open(f'corpus10/g10_p{plen}_L{L}_{got:02d}.bin', 'wb') as f:
            f.write(data)
        res.append((t['L5'], t['L9']))
        got += 1
    print(f'plen={plen} L={L} (n={got}): {dict(collections.Counter(res))}', flush=True)
print('DONE103')
