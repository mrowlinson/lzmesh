#!/usr/bin/env python3
"""probe1.py — E1: +1 fresh-vs-fresh lazy threshold.
Layout: N=6000, p=5000, O1=4973 (D1=28), O0=p-Dc.
S = X + Q[0:K] + T + tailS. O0 = S[0:Lc]+guard0. O1 = Q+guard1.
Usage: probe1.py [Lc Dc K]... or --sweep
Outputs one line per point: Lc Dc K verdict details
"""
import os, random, struct, subprocess, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lazypen2')
from replay import replay_stream

D = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lazypen2'
N = 9000
P = 5000
RUN_AT = 5200
RUN_LEN = 3000
RUN_BYTE = 0x5A  # 'Z'
D1 = 40
O1 = (P + 1) - D1
M = 36  # Q length (constraint M <= D1-3)
X = 0x58  # 'X'

def build(Lc, Dc, K, seed=0xC10C):
    assert K >= Lc - 1, 'K<Lc-1 confounded by O0+1 shadow (11)'
    assert K <= M - 2
    O0 = P - Dc
    assert O0 + Lc + 1 < O1, f'O0 region overlaps O1: {O0+Lc+1} vs {O1}'
    assert O1 + M + 1 < P - 1, 'O1 region overlaps probe'
    assert Dc > Lc + 2, 'Dc too small, source/probe overlap'
    rng = random.Random(seed + Lc * 100003 + Dc * 101 + K)
    Q = bytes(rng.randrange(256) for _ in range(M))
    # Q[0:8] must be X-free at [0]? no constraint except uniqueness asserts later
    T = rng.randrange(256)
    while T == Q[K]:
        T = rng.randrange(256)
    tailS = bytes(rng.randrange(256) for _ in range(64))
    S = bytes([X]) + Q[:K] + bytes([T]) + tailS
    assert len(S) >= Lc + 2
    # filler
    buf = bytearray(rng.randrange(256) for _ in range(N))
    # place O1 = Q + guard1 (guard1 != byte that would extend: S-side irrelevant; guard1 != Q[M]? just != tailS[0]-ish; use != Q[M-1]... actually cap: match at p+1 extends while p-side==O1-side; p-side after Q[0:K] is T != Q[K] caps it. guard1 caps other direction only if p-side longer. set guard1 != T and != Q[M-1]... simplest: guard1 = T^0xFF... any != following p-side byte at that offset: p-side offset 1+M vs O1 M: S[M] (if M<=K? K<M so S[M]= T if M==K+... hmm. Just set guard1 != S[M] where S[M] defined (S long enough: 1+K+1+64 > M since K>=11, M=45: 1+11+1+64=77>45 ✓).
    g1 = rng.randrange(256)
    while g1 == S[M]:
        g1 = rng.randrange(256)
    buf[O1:O1 + M] = Q
    buf[O1 + M] = g1
    # place O0 = S[0:Lc] + guard0 (!= S[Lc])
    g0 = rng.randrange(256)
    while g0 == S[Lc]:
        g0 = rng.randrange(256)
    buf[O0:O0 + Lc] = S[:Lc]
    buf[O0 + Lc] = g0
    # place S at P
    buf[P:P + len(S)] = S
    # guards: byte before P != byte before O0 (kill bwd-ext of current)
    while buf[P - 1] == buf[O0 - 1]:
        buf[P - 1] = (buf[P - 1] + 1) & 0xFF
    # X != byte before O1 (kill bwd-ext of +1-as-current)
    assert X != buf[O1 - 1] or True
    while buf[O1 - 1] == X:
        buf[O1 - 1] = (buf[O1 - 1] + 1) & 0xFF
    # tail run ballast (after probe; forces COMP block, causally inert for probe)
    assert P + len(S) < RUN_AT
    for i in range(RUN_AT, RUN_AT + RUN_LEN):
        buf[i] = RUN_BYTE
    while buf[RUN_AT - 1] == RUN_BYTE:
        buf[RUN_AT - 1] = (buf[RUN_AT - 1] + 1) & 0xFF
    while buf[RUN_AT + RUN_LEN] == RUN_BYTE:
        buf[RUN_AT + RUN_LEN] = (buf[RUN_AT + RUN_LEN] + 1) & 0xFF
    # also: byte before O0+1 (=buf[O0]=X) vs byte before p+1 (=X): equal! bwd-ext of O0+1-shadow? The +1 match via O0+1: byte before (p+1) is X, byte before (O0+1) is buf[O0]=X. EQUAL -> +1-via-O0+1 could backward-extend to length Lc! Hmm. That lengthens shadow to Lc (tie with current). Only affects K=Lc-1 tie point interpretation. Note, don't fix (can't: inherent to shifted copy).
    # uniqueness asserts
    pre = bytes(buf[:P])
    a = bytes(buf[P:P + 8])
    assert pre.count(a) == 1, f'8-gram at p occurs {pre.count(a)}x, want 1'
    assert pre.find(a) == O0, 'p 8-gram hit not at O0'
    b = bytes(buf[P + 1:P + 9])
    assert pre.count(b) == 2, f'8-gram at p+1 occurs {pre.count(b)}x, want 2'
    return bytes(buf), O0

def run_one(Lc, Dc, K):
    data, O0 = build(Lc, Dc, K)
    fi = f'{D}/e1_{Lc}_{Dc}_{K}.bin'
    fo = f'{D}/e1_{Lc}_{Dc}_{K}.lz'
    open(fi, 'wb').write(data)
    r = subprocess.run([f'{D}/enc', fi, fo], capture_output=True, text=True)
    if r.returncode != 0:
        return {'v': 'ENCFAIL', 'msg': r.stdout.strip()}
    enc = open(fo, 'rb').read()
    blocks, total, end, out = replay_stream(enc)
    if total != len(data) or end != 'OK':
        return {'v': 'WALKFAIL', 'msg': f'{total} {end}'}
    comp = [b for b in blocks if b['type'] == 'comp']
    if len(blocks) != 1 or len(comp) != 1:
        return {'v': 'OTHER', 'msg': f'nblocks={len(blocks)} types={[b["type"] for b in blocks]}'}
    b = comp[0]
    ri = b.get('replay_info', {})
    if not ri.get('ok'):
        return {'v': 'OTHER', 'msg': f'replay: {ri.get("err")} tok_mode={b["subs"]["tok"]["mode"]}'}
    evs = [ev for bi, ev in out if ev is not None]
    if not evs:
        return {'v': 'OTHER', 'msg': 'no events'}
    e0 = evs[0]
    ms, ml = e0['match_start'], e0['match_len']
    det = f't0:ms={ms} ml={ml} lit={e0["lit_run"]} tok=0x{e0["tok"]:02x} ntok={len(evs)} enclen={len(enc)}'
    if ms == P and ml == Lc:
        return {'v': 'TAKE', 'msg': det}
    if ms == P + 1 and ml == K:
        return {'v': 'DEFER', 'msg': det}
    # dump all events for diagnosis
    det2 = det + ' | ' + ' ; '.join(
        f't{i}:ms={e["match_start"]} ml={e["match_len"]} lit={e["lit_run"]} d={e["distance"] if e["new_dist"]==0 else ("dres" if e["distance"] is None else e["distance"])}'
        for i, e in enumerate(evs[:8]))
    return {'v': 'OTHER', 'msg': det2}

def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--sweep':
        for Lc in (12,):
            for Dc in (56, 150, 500, 2500):
                line = []
                for K in range(Lc - 1, Lc + 15):
                    r = run_one(Lc, Dc, K)
                    line.append(f'{K}:{r["v"][0]}')
                print(f'Lc={Lc} Dc={Dc}: ' + ' '.join(line), flush=True)
        return
    if len(sys.argv) == 4:
        Lc, Dc, K = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
        r = run_one(Lc, Dc, K)
        print(f'Lc={Lc} Dc={Dc} K={K}: {r["v"]} {r["msg"]}')
        return
    print('usage: probe1.py --sweep | probe1.py Lc Dc K')

if __name__ == '__main__':
    main()
