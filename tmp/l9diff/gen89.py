#!/usr/bin/env python3
"""gen89.py — gen8: miss-p vs prefix length; gen9: 2M prefix-controlled growth + OF-08 at scale."""
import os, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import parse_log, replay

os.makedirs('corpus8', exist_ok=True)
os.makedirs('corpus9', exist_ok=True)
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

def enc_take_P(data, P):
    with open('_g89_tmp.bin', 'wb') as f:
        f.write(data)
    p = subprocess.run(['./l9diff_enc', '_g89_tmp.bin'], capture_output=True, text=True)
    with open('_g89_tmp.log', 'w') as f:
        f.write(p.stdout)
    out = {}
    for lab in ('L5', 'L9'):
        info = parse_log('_g89_tmp.log', lab)
        if info is None or info['toks'] is None:
            return None
        ev, _ = replay(info, data)
        starts = set(e[5] for e in ev if e[0] == 'tok')
        # tokens may be HUFFMAN at long prelen — then use 'other'
        if info['modes'][1] != 'RAW':
            return None
        if P in starts and (P + 1) not in starts:
            out[lab] = 'p'
        elif (P + 1) in starts and P not in starts:
            out[lab] = 'p1'
        else:
            return None
    return out

def build8(seed, prelen, L=5, dA=200, dB=150):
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
    posA = prelen
    Pn = posA + dA
    posB = Pn - dB
    FA = bytearray(r.choice(LO) for _ in range(prelen))
    FB = bytes(r.choice(LO) for _ in range(posB - (posA + len(srcA))))
    FC = bytearray(r.choice(LO) for _ in range(Pn - (posB + len(srcB))))
    if FC[-1] == FA[-1]:
        FC[-1] = (FC[-1] + 5) % 10 + 48
    tail = bytes(needle) + bytes(r.choice(LO) for _ in range(60))
    return bytes(FA) + srcA + FB + srcB + bytes(FC) + needle + tail, Pn

print('== gen8 miss-p vs prelen (L=5) ==', flush=True)
for prelen in (260, 1024, 4096, 16384):
    got = miss = agree = 0
    seed = 500000 + prelen
    tries = 0
    while got < 12 and tries < 120:
        tries += 1
        data, Pn = build8(seed, prelen)
        seed += 1
        if matches_at(data, Pn) != [(200, 3)] or matches_at(data, Pn + 1) != [(151, 5)]:
            continue
        # isolate +1 via P+3 mutation
        data = bytearray(data)
        orig = data[Pn + 3]
        done = False
        for cand in range(65, 91):
            if cand == orig:
                continue
            data[Pn + 3] = cand
            if matches_at(data, Pn + 1) == [] and matches_at(data, Pn) == [(200, 3)]:
                done = True
                break
        if not done:
            continue
        t = enc_take_P(bytes(data), Pn)
        if t is None:
            continue
        with open(f'corpus8/g8_pre{prelen}_{got:02d}.bin', 'wb') as f:
            f.write(data)
        got += 1
        # isolated: take-p ⟺ see-p
        if t['L5'] == t['L9']:
            agree += 1
        if t['L5'] != 'p':
            miss += 1
    print(f'prelen={prelen}: n={got} miss-p={miss}/{got} agree={agree}/{got}', flush=True)

print('== gen9 2M master + prefixes ==', flush=True)
r = random.Random(777)
vocab = [bytes([r.randrange(97, 123) for _ in range(r.randrange(2, 9))]) for _ in range(300)]
buf = bytearray()
while len(buf) < 2097152:
    buf += vocab[r.randrange(len(vocab))] + b" "
buf = bytes(buf[:2097152])
for n in (98304, 131072, 196608, 262144, 393216, 524288, 786432, 1048576, 1572864, 2097152):
    with open(f'corpus9/p9_{n}.bin', 'wb') as f:
        f.write(buf[:n])
print('master done', flush=True)
for n in (98304, 131072, 196608, 262144, 393216, 524288, 786432, 1048576, 1572864, 2097152):
    p = subprocess.run(['./l9diff_enc', f'corpus9/p9_{n}.bin'], capture_output=True, text=True)
    with open(f'logs_pre/p9_{n}.bin.log', 'w') as f:
        f.write(p.stdout)
    import re
    m = re.search(r'enc5=(\d+) enc9=(\d+) delta=(-?\d+)', p.stdout)
    nb = re.search(r'walk5: nblocks=(\d+).*walk9: nblocks=(\d+)', p.stdout, re.S)
    print(f'N={n} enc5={m.group(1)} enc9={m.group(2)} delta={m.group(3)} d/KB={int(m.group(3)) / (n / 1024):.2f} nb={nb.group(1)}/{nb.group(2)}', flush=True)
print('DONE89')
