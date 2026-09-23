#!/usr/bin/env python3
"""gen6r_ptie2.py — p-ties WITHOUT +1-empty (tails allowed, nothing better). Tie-break direct."""
import os, random, subprocess, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import parse_log, replay

OUT = 'corpus6r'
os.makedirs(OUT, exist_ok=True)
LO = b"abcdefghijklmnopqrstuvwxyz0123456789"

def matches_at(data, PP, minl=3, back=3000):
    out = []
    for q in range(max(0, PP - back), PP):
        ln = 0
        while PP + ln < len(data) and data[PP + ln] == data[q + ln]:
            ln += 1
        if ln >= minl:
            out.append((PP - q, ln))
    return sorted(out, key=lambda x: (-x[1], x[0]))

def enc_decide(data, P):
    with open('_g6r_tmp.bin', 'wb') as f:
        f.write(data)
    p = subprocess.run(['./l9diff_enc', '_g6r_tmp.bin'], capture_output=True, text=True)
    with open('_g6r_tmp.log', 'w') as f:
        f.write(p.stdout)
    dec = {}
    starts = {}
    for lab in ('L5', 'L9'):
        info = parse_log('_g6r_tmp.log', lab)
        if info is None or info['toks'] is None or info['modes'][1] != 'RAW':
            return None
        ev, _ = replay(info, data)
        sl = [(e[5], e[6] - e[5]) for e in ev if e[0] == 'tok']
        starts[lab] = sl
        at = [e for e in ev if e[0] == 'tok' and e[5] == P]
        if len(at) != 1:
            return None
        e = at[0]
        _, i, t, ls, le, ms, me, nd, rep, di = e
        L = me - ms
        if nd == 0:
            dec[lab] = ('rep', rep, L)
        else:
            sym = info['dis'][di]
            sb, low = sym >> 3, sym & 7
            cands = []
            for q in range(max(0, P - 3000), P):
                if data[q:q + L] == data[P:P + L]:
                    cands.append(P - q)
            good = [d for d in cands if (d - ((8 << sb) + low - 7)) % 8 == 0 and 0 <= (d - ((8 << sb) + low - 7)) // 8 < (1 << sb)]
            dec[lab] = ('new', good[0] if len(good) == 1 else good, L)
    pre5 = [x for x in starts['L5'] if x[0] < P]
    pre9 = [x for x in starts['L9'] if x[0] < P]
    if pre5 != pre9:
        return None
    return dec

def build_tie(seed, L, dN=40, dF=500, pre=260):
    r = random.Random(seed)
    X = bytes(r.randrange(65, 91) for _ in range(L + 2))
    # near src: X[:L]+capN; far src: X[:L]+capF; needle: X[:L]+capP; caps all differ from X[L] and each other
    cands = [c for c in range(65, 91) if c != X[L]]
    r.shuffle(cands)
    capN, capF, capP = cands[0], cands[1], cands[2]
    N = X[:L] + bytes([capN])
    F = X[:L] + bytes([capF])
    needle = X[:L] + bytes([capP]) + bytes(r.randrange(65, 91) for _ in range(4))
    posF = pre
    Pn = posF + dF
    posN = Pn - dN
    FA = bytearray(r.choice(LO) for _ in range(pre))
    FB = bytes(r.choice(LO) for _ in range(posN - (posF + len(F))))
    FC = bytearray(r.choice(LO) for _ in range(Pn - (posN + len(N))))
    if FC[-1] == FA[-1]:
        FC[-1] = (FC[-1] + 5) % 10 + 48
    tail = bytes(needle) + bytes(r.choice(LO) for _ in range(60))
    return bytes(FA) + F + FB + N + bytes(FC) + needle + tail, Pn

for L in (6, 9, 12):
    got = 0
    seed = 700000 + L * 1000
    res = []
    tries = 0
    while got < 15 and tries < 500:
        tries += 1
        data, Pn = build_tie(seed, L)
        seed += 1
        mP = matches_at(data, Pn)
        if mP != [(40, L), (500, L)]:
            continue
        # +1: allow ONLY tails (len L-1 at d 39/499 or shorter), nothing >= L... actually tails are len L-1 max
        mP1 = matches_at(data, Pn + 1)
        if any(ln >= L for (_, ln) in mP1):
            continue
        # +1 must not offer a better-balanced option: require best +1 len <= L-1 (tails only)
        d = enc_decide(data, Pn)
        if d is None:
            continue
        with open(os.path.join(OUT, f'g6r_L{L}_{got:02d}.bin'), 'wb') as f:
            f.write(data)
        res.append((d['L5'], d['L9']))
        got += 1
    print(f'L={L} (n={got}):')
    for k, v in sorted(collections.Counter(res).items()):
        print(f'   L5={k[0]} L9={k[1]} : {v}')
    print(flush=True)
print('DONE6R')
