#!/usr/bin/env python3
"""gen67.py — gen7: (plen, L) matrix {(4,7),(4,6),(5,7),(3,7)} x12; gen7b: cheap-near-+1; gen6: p-ties."""
import os, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import parse_log, replay

OUT7, OUT6 = 'corpus7', 'corpus6'
os.makedirs(OUT7, exist_ok=True)
os.makedirs(OUT6, exist_ok=True)
LO = b"abcdefghijklmnopqrstuvwxyz0123456789"
P = 460

def matches_at(data, PP, minl=3):
    out = []
    for q in range(max(0, PP - 3000), PP):
        ln = 0
        while PP + ln < len(data) and data[PP + ln] == data[q + ln]:
            ln += 1
        if ln >= minl:
            out.append((PP - q, ln))
    return sorted(out, key=lambda x: -x[1])

def enc_take(data):
    with open('_g67_tmp.bin', 'wb') as f:
        f.write(data)
    p = subprocess.run(['./l9diff_enc', '_g67_tmp.bin'], capture_output=True, text=True)
    with open('_g67_tmp.log', 'w') as f:
        f.write(p.stdout)
    txt = p.stdout
    out = {}
    for lab in ('L5', 'L9'):
        info = parse_log('_g67_tmp.log', lab)
        if info is None or info['toks'] is None or info['modes'][1] != 'RAW':
            return None
        ev, _ = replay(info, data)
        starts = set(e[5] for e in ev if e[0] == 'tok')
        if P in starts and (P + 1) not in starts:
            out[lab] = 'p'
        elif (P + 1) in starts and P not in starts:
            out[lab] = 'p1'
        else:
            return None
    return out

def build_p1(seed, plen, L, dA=200, dB=150, pre=260):
    """P matches A len plen (unique); P+1 matches B len L (unique)."""
    r = random.Random(seed)
    srcB = bytes(r.randrange(65, 91) for _ in range(L + 1))
    # srcA: plen+1 bytes; srcA[1:plen]==needle[1:plen]==srcB[0:plen-1]... need plen<=L? NOT necessarily.
    # needle[P:P+plen]==srcA[:plen]; needle[P+1:P+1+L]==srcB[:L].
    # Overlap: needle[1:plen] = srcA[1:plen] = srcB[:plen-1]  => srcA[1:plen] = srcB[:plen-1] (needs plen-1<=L)
    assert plen - 1 <= L
    a0 = r.randrange(65, 91)
    a_cap = r.randrange(65, 91)
    # a_cap = srcA[plen] must differ from needle[plen]; needle[plen] = srcB[plen-1] (if plen<=L)
    while a_cap == srcB[plen - 1]:
        a_cap = r.randrange(65, 91)
    srcA = bytes([a0]) + srcB[:plen - 1] + bytes([a_cap]) + bytes(r.randrange(65, 91) for _ in range(6))
    cap = r.randrange(65, 91)
    while cap == srcB[L]:
        cap = r.randrange(65, 91)
    needle = bytes([a0]) + srcB[:L] + bytes([cap])
    assert needle[:plen] == srcA[:plen] and needle[plen] != srcA[plen]
    assert needle[1:1 + L] == srcB[:L] and needle[1 + L] != srcB[L]
    posA = pre
    Pn = posA + dA
    posB = Pn - dB
    assert Pn == P and posB > posA + len(srcA) + 10
    FA = bytearray(r.choice(LO) for _ in range(pre))
    FB = bytes(r.choice(LO) for _ in range(posB - (posA + len(srcA))))
    FC = bytearray(r.choice(LO) for _ in range(Pn - (posB + len(srcB))))
    if FC[-1] == FA[-1]:
        FC[-1] = (FC[-1] + 5) % 10 + 48
    tail = bytes(needle) + bytes(r.choice(LO) for _ in range(60))
    return bytes(FA) + srcA + FB + srcB + bytes(FC) + needle + tail

print('== gen7 matrix ==')
for (plen, L) in ((4, 7), (4, 6), (5, 7), (3, 7)):
    got = 0
    seed = 300000 + plen * 10000 + L * 100
    res = []
    tries = 0
    while got < 12 and tries < 600:
        tries += 1
        data = build_p1(seed, plen, L)
        mP = matches_at(data, P)
        mP1 = matches_at(data, P + 1)
        # p unique; +1 best must be (151,L), tails <L allowed (srcA-overlap len plen-1)
        if mP != [(200, plen)] or not mP1 or mP1[0] != (151, L) or any(ln > L for (_, ln) in mP1):
            seed += 1
            continue
        t = enc_take(data)
        if t is None:
            seed += 1
            continue
        with open(os.path.join(OUT7, f'g7_p{plen}_L{L}_{got:02d}.bin'), 'wb') as f:
            f.write(data)
        res.append((t['L5'], t['L9']))
        got += 1
        seed += 1
    import collections
    print(f'plen={plen} L={L}: {dict(collections.Counter(res))}', flush=True)

print('== gen7b cheap-near +1 (p:len3@d300sb5; +1:len4@d12sb1) ==')
def build_7b(seed):
    r = random.Random(seed)
    # +1: len4 @ d=13 (P+1-posB); p: len3 @ d=300
    srcB = bytes(r.randrange(65, 91) for _ in range(5))
    a0 = r.randrange(65, 91)
    a3 = r.randrange(65, 91)
    while a3 == srcB[2]:
        a3 = r.randrange(65, 91)
    srcA = bytes([a0]) + srcB[0:2] + bytes([a3]) + bytes(r.randrange(65, 91) for _ in range(6))
    cap = r.randrange(65, 91)
    while cap == srcB[4]:
        cap = r.randrange(65, 91)
    needle = bytes([a0]) + srcB[:4] + bytes([cap])
    pre = 260
    posA = pre
    Pn = posA + 300
    posB = Pn + 1 - 13
    FA = bytearray(r.choice(LO) for _ in range(pre))
    FB = bytes(r.choice(LO) for _ in range(posB - (posA + len(srcA))))
    FC = bytearray(r.choice(LO) for _ in range(Pn - (posB + len(srcB))))
    if FC[-1] == FA[-1]:
        FC[-1] = (FC[-1] + 5) % 10 + 48
    tail = bytes(needle) + bytes(r.choice(LO) for _ in range(60))
    return bytes(FA) + srcA + FB + srcB + bytes(FC) + needle + tail, Pn
got = 0
seed = 400000
res = []
P7b = None
tries = 0
while got < 12 and tries < 600:
    tries += 1
    data, Pn = build_7b(seed)
    P7b = Pn
    if matches_at(data, Pn) != [(300, 3)] or matches_at(data, Pn + 1) != [(13, 4)]:
        seed += 1
        continue
    # custom take (P differs)
    with open('_g67_tmp.bin', 'wb') as f:
        f.write(data)
    p = subprocess.run(['./l9diff_enc', '_g67_tmp.bin'], capture_output=True, text=True)
    with open('_g67_tmp.log', 'w') as f:
        f.write(p.stdout)
    t = {}
    ok = True
    for lab in ('L5', 'L9'):
        info = parse_log('_g67_tmp.log', lab)
        if info is None or info['toks'] is None or info['modes'][1] != 'RAW':
            ok = False
            break
        ev, _ = replay(info, data)
        starts = set(e[5] for e in ev if e[0] == 'tok')
        if Pn in starts and (Pn + 1) not in starts:
            t[lab] = 'p'
        elif (Pn + 1) in starts and Pn not in starts:
            t[lab] = 'p1'
        else:
            ok = False
            break
    if not ok:
        seed += 1
        continue
    with open(os.path.join(OUT7, f'g7b_{got:02d}.bin'), 'wb') as f:
        f.write(data)
    res.append((t['L5'], t['L9']))
    got += 1
    seed += 1
import collections
print(f'7b (P={P7b}): {dict(collections.Counter(res))}', flush=True)
print('DONE67')
