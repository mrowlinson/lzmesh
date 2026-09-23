#!/usr/bin/env python3
"""gen6_ptie.py — p-ties: near vs far same length at P, +1 empty. + far-longer control."""
import os, random, subprocess, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from replay import parse_log, replay

OUT = 'corpus6'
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
    return sorted(out, key=lambda x: -x[1])

def enc_decide(data, P):
    """Returns (tok5, tok9) full token-match-start lists + (d5, d9) at P, or None."""
    with open('_g6_tmp.bin', 'wb') as f:
        f.write(data)
    p = subprocess.run(['./l9diff_enc', '_g6_tmp.bin'], capture_output=True, text=True)
    with open('_g6_tmp.log', 'w') as f:
        f.write(p.stdout)
    dec = {}
    starts = {}
    for lab in ('L5', 'L9'):
        info = parse_log('_g6_tmp.log', lab)
        if info is None or info['toks'] is None or info['modes'][1] != 'RAW':
            return None
        ev, _ = replay(info, data)
        sl = [(e[5], e[6] - e[5]) for e in ev if e[0] == 'tok']
        starts[lab] = sl
        hit = [1 for (ms, ml) in sl if ms == P]
        if len(hit) != 1:
            return None
        # resolve distance at P
        for e in ev:
            if e[0] == 'tok' and e[5] == P:
                _, i, t, ls, le, ms, me, nd, rep, di = e
                if nd == 0:
                    dec[lab] = ('rep', rep, me - ms)
                else:
                    sym = info['dis'][di]
                    sb, low = sym >> 3, sym & 7
                    # candidates in input
                    cands = []
                    for q in range(max(0, P - 3000), P):
                        if data[q:q + (me - ms)] == data[P:P + (me - ms)]:
                            cands.append(P - q)
                    # filter by symbol
                    ok = [d for d in cands if ((8 << sb) + low - 7 - d) % 8 == 0 and 0 <= ((8 << sb) + low - 7 - d) // 8 < 0 or True]
                    # exact: d = (8<<sb)+low+8*suffix-7 for some suffix in range(1<<sb)
                    good = [d for d in cands if (d - ((8 << sb) + low - 7)) % 8 == 0 and 0 <= (d - ((8 << sb) + low - 7)) // 8 < (1 << sb)]
                    dec[lab] = ('new', good, me - ms)
    # prefix-identical check: match starts before P identical?
    pre5 = [x for x in starts['L5'] if x[0] < P]
    pre9 = [x for x in starts['L9'] if x[0] < P]
    if pre5 != pre9:
        return None
    return dec

def build_tie(seed, near_len, far_len, dN=40, dF=500, pre=260):
    r = random.Random(seed)
    # needle: matches near-src for near_len, far-src for far_len; +1 empty (verify later).
    N = bytes(r.randrange(65, 91) for _ in range(near_len + 1))
    F = bytes(r.randrange(65, 91) for _ in range(far_len + 1))
    # needle[:near_len]==N[:near_len], needle[near_len]!=N[near_len]; same for F.
    # need N[:min]==F[:min] for shared prefix; then diverge.
    m = min(near_len, far_len)
    CP = bytes(r.randrange(65, 91) for _ in range(m))
    N = CP + bytes(r.randrange(65, 91) for _ in range(near_len + 1 - m))
    F = CP + bytes(r.randrange(65, 91) for _ in range(far_len + 1 - m))
    L = max(near_len, far_len)
    nd = bytearray(CP)
    if near_len >= far_len:
        nd += N[m:near_len]
        # cap far: needle[far_len] != F[far_len] (if far_len <= near_len... far_len<m? no, m=min)
        if far_len < len(nd) + 1:
            pass
    else:
        nd += F[m:far_len]
    # caps: needle[near_len] != N[near_len]; needle[far_len] != F[far_len]
    while len(nd) <= max(near_len, far_len):
        nd.append(r.randrange(65, 91))
    if nd[near_len] == N[near_len]:
        nd[near_len] = (nd[near_len] - 64) % 26 + 65
        if nd[near_len] == N[near_len]:
            nd[near_len] = (nd[near_len] - 63) % 26 + 65
    if nd[far_len] == F[far_len]:
        nd[far_len] = (nd[far_len] - 64) % 26 + 65
        if nd[far_len] == F[far_len]:
            nd[far_len] = (nd[far_len] - 63) % 26 + 65
    needle = bytes(nd[:max(near_len, far_len) + 1])
    # verify lens
    def ml(a, b):
        i = 0
        while i < min(len(a), len(b)) and a[i] == b[i]:
            i += 1
        return i
    if ml(needle, N) != near_len or ml(needle, F) != far_len:
        return None, None
    posF = pre
    Pn = posF + dF
    posN = Pn - dN
    if not (posN > posF + len(F) + 10):
        return None, None
    FA = bytearray(r.choice(LO) for _ in range(pre))
    FB = bytes(r.choice(LO) for _ in range(posN - (posF + len(F))))
    FC = bytearray(r.choice(LO) for _ in range(Pn - (posN + len(N))))
    if FC and FA and FC[-1] == FA[-1]:
        FC[-1] = (FC[-1] + 5) % 10 + 48
    tail = bytes(needle) + bytes(r.choice(LO) for _ in range(60))
    data = bytes(FA) + F + FB + N + bytes(FC) + needle + tail
    return data, Pn

for (nl, fl, tag) in ((9, 9, 'tie9'), (12, 9, 'nearlong'), (9, 12, 'farlong')):
    got = 0
    seed = 600000 + nl * 1000 + fl
    res = []
    tries = 0
    while got < 15 and tries < 400:
        tries += 1
        data, Pn = build_tie(seed, nl, fl)
        seed += 1
        if data is None:
            continue
        mP = matches_at(data, Pn)
        if sorted(mP) != sorted([(40, nl), (500, fl)]):
            continue
        if matches_at(data, Pn + 1) != []:
            continue
        d = enc_decide(data, Pn)
        if d is None:
            continue
        with open(os.path.join(OUT, f'g6_{tag}_{got:02d}.bin'), 'wb') as f:
            f.write(data)
        res.append((d['L5'], d['L9']))
        got += 1
    print(f'{tag} (n={got}):')
    for k, v in sorted(collections.Counter(res).items()):
        print(f'   L5={k[0]} L9={k[1]} : {v}')
    print(flush=True)
print('DONE6')
