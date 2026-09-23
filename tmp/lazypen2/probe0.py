#!/usr/bin/env python3
"""probe0.py — E0: single-match takeover (NO O1, +1 = shadow Lc-1 only).
Sweeps (Lc, Dc, P) to find when parser takes a lone fresh match.
Usage: probe0.py Lc Dc [P] | probe0.py --sweep
Verdicts: TAKE (ms==P, ml==Lc), SHADOW (ms==P+1, ml==Lc-1), SKIP (ms>P+1), OTHER.
"""
import random, subprocess, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lazypen2')
from replay import replay_stream

D = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lazypen2'
N = 9000
X = 0x58
RUN_AT = 5200
RUN_LEN = 3000
RUN_BYTE = 0x5A

def build(Lc, Dc, P, seed=0xE0):
    O0 = P - Dc
    assert Dc > Lc + 2 and O0 > 100
    rng = random.Random(seed + Lc * 100003 + Dc * 101 + P)
    Q = bytes(rng.randrange(256) for _ in range(80))
    SL = Lc + 10
    T = rng.randrange(256)
    while T == Q[SL - 1]:
        T = rng.randrange(256)
    S = bytes([X]) + Q[:SL - 1] + bytes([T]) + bytes(rng.randrange(256) for _ in range(64))
    buf = bytearray(rng.randrange(256) for _ in range(N))
    g0 = rng.randrange(256)
    while g0 == S[Lc]:
        g0 = rng.randrange(256)
    buf[O0:O0 + Lc] = S[:Lc]
    buf[O0 + Lc] = g0
    buf[P:P + len(S)] = S
    while buf[P - 1] == buf[O0 - 1]:
        buf[P - 1] = (buf[P - 1] + 1) & 0xFF
    for i in range(RUN_AT, RUN_AT + RUN_LEN):
        buf[i] = RUN_BYTE
    while buf[RUN_AT - 1] == RUN_BYTE:
        buf[RUN_AT - 1] = (buf[RUN_AT - 1] + 1) & 0xFF
    while buf[RUN_AT + RUN_LEN] == RUN_BYTE:
        buf[RUN_AT + RUN_LEN] = (buf[RUN_AT + RUN_LEN] + 1) & 0xFF
    pre = bytes(buf[:P])
    a = bytes(buf[P:P + 8])
    assert pre.count(a) == 1 and pre.find(a) == O0, f'p8: count={pre.count(a)}'
    b = bytes(buf[P + 1:P + 9])
    assert pre.count(b) == 1, f'p+1 8-gram count={pre.count(b)} (want 1 shadow)'
    return bytes(buf), O0

def run_one(Lc, Dc, P=5000):
    data, O0 = build(Lc, Dc, P)
    fi = f'{D}/e0_{Lc}_{Dc}_{P}.bin'
    fo = f'{D}/e0_{Lc}_{Dc}_{P}.lz'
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
        return {'v': 'OTHER', 'msg': f'nblocks={len(blocks)}'}
    b = comp[0]
    ri = b.get('replay_info', {})
    if not ri.get('ok'):
        return {'v': 'OTHER', 'msg': f'replay:{ri.get("err")}'}
    evs = [ev for bi, ev in out if ev is not None]
    e0 = evs[0]
    ms, ml = e0['match_start'], e0['match_len']
    det = f't0:ms={ms} ml={ml} lit={e0["lit_run"]} ntok={len(evs)}'
    if ms == P and ml == Lc:
        return {'v': 'TAKE', 'msg': det}
    if ms == P + 1 and ml == Lc - 1:
        return {'v': 'SHADOW', 'msg': det}
    if ms == P + 1:
        return {'v': 'OTHER', 'msg': det + f' (ms=P+1 but ml={ml}!=shadow{Lc-1})'}
    if ms == P:
        return {'v': 'OTHER', 'msg': det + f' (ms=P but ml={ml}!=Lc{Lc})'}
    det2 = det + ' | ' + ' ; '.join(f't{i}:ms={e["match_start"]} ml={e["match_len"]}' for i, e in enumerate(evs[:6]))
    return {'v': 'SKIP', 'msg': det2}

def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--sweep':
        for Dc in (56, 500):
            for P in (5000,):
                line = []
                for Lc in (9, 10, 12, 14, 16, 20, 24, 30, 40):
                    r = run_one(Lc, Dc, P)
                    line.append(f'{Lc}:{r["v"]}')
                print(f'Dc={Dc} P={P}: ' + ' '.join(line), flush=True)
        for P in (4999, 5001):
            line = []
            for Lc in (9, 12, 20):
                r = run_one(Lc, 500, P)
                line.append(f'{Lc}:{r["v"]}')
            print(f'Dc=500 P={P}: ' + ' '.join(line), flush=True)
        for Dc in (16, 24, 32):
            line = []
            for Lc in (9, 12):
                r = run_one(Lc, Dc, 5000)
                line.append(f'{Lc}:{r["v"]}')
            print(f'Dc={Dc} P=5000: ' + ' '.join(line), flush=True)
        return
    Lc, Dc = int(sys.argv[1]), int(sys.argv[2])
    P = int(sys.argv[3]) if len(sys.argv) > 3 else 5000
    r = run_one(Lc, Dc, P)
    print(f'Lc={Lc} Dc={Dc} P={P}: {r["v"]} {r["msg"]}')

if __name__ == '__main__':
    main()
