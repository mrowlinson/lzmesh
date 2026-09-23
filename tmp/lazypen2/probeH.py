#!/usr/bin/env python3
"""probeH.py — E1-HOT: TRUE lazy probes (primer@4940 on-grid => HOT at P=5000).
Primer: W len30 d40 at [4900,4930)+[4940,4970). Probe: E1 (Lc,Dc,K,D1=150) at P=5000.
D1=150/Dc={200,500,2500} all NON-LIST (hash-only => proves hot-hash when taken).
Usage: probeH.py Lc Dc K | probeH.py --sweep | probeH.py --ctl (Dc==D1 tie + cold-no-primer)
Verdicts on t_probe (first event with ms>=P): TAKE(ms==P,ml==Lc), DEFER(ms==P+1,ml==K), OTHER.
Also requires PRIMER-TAKE (ms==4940,ml==30) else PRIMER-FAIL.
"""
import random, subprocess, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lazypen2')
from replay import replay_stream

D = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lazypen2'
N = 9000
P = 5000
QPR, DPW, LW = 4940, 40, 30
D1 = 150
O1 = (P + 1) - D1
M = 36
X = 0x58
RUN_AT, RUN_LEN, RUN_BYTE = 5200, 3000, 0x5A

def build(Lc, Dc, K, seed=0x907, primer=True):
    assert K >= Lc - 1 and K <= M - 2
    O0 = P - Dc
    assert O0 + Lc + 1 < O1, f'O0 ov O1: {O0+Lc+1} vs {O1}'
    assert O1 + M + 1 < 4900, 'O1 into primer zone'
    assert Dc > Lc + 2 and D1 > 101
    rng = random.Random(seed + Lc * 100003 + Dc * 101 + K)
    Q = bytes(rng.randrange(256) for _ in range(M))
    T = rng.randrange(256)
    while T == Q[K]:
        T = rng.randrange(256)
    tailS = bytes(rng.randrange(256) for _ in range(64))
    S = bytes([X]) + Q[:K] + bytes([T]) + tailS
    W = bytes(rng.randrange(256) for _ in range(LW))
    buf = bytearray(rng.randrange(256) for _ in range(N))
    if primer:
        buf[QPR - DPW:QPR - DPW + LW] = W
        buf[QPR:QPR + LW] = W
        while buf[QPR - DPW + LW] == buf[QPR + LW]:
            buf[QPR - DPW + LW] = (buf[QPR - DPW + LW] + 1) & 0xFF
        while buf[QPR - 1] == buf[QPR - DPW - 1]:
            buf[QPR - 1] = (buf[QPR - 1] + 1) & 0xFF
    g1 = rng.randrange(256)
    while g1 == S[M]:
        g1 = rng.randrange(256)
    buf[O1:O1 + M] = Q
    buf[O1 + M] = g1
    g0 = rng.randrange(256)
    while g0 == S[Lc]:
        g0 = rng.randrange(256)
    buf[O0:O0 + Lc] = S[:Lc]
    buf[O0 + Lc] = g0
    buf[P:P + len(S)] = S
    while buf[P - 1] == buf[O0 - 1]:
        buf[P - 1] = (buf[P - 1] + 1) & 0xFF
    while buf[O1 - 1] == X:
        buf[O1 - 1] = (buf[O1 - 1] + 1) & 0xFF
    while buf[P - 1] == X:  # rep1-kill at p (dist-1 = X vs buf[P-1])
        buf[P - 1] = (buf[P - 1] + 1) & 0xFF
    assert Q[0] != X  # rep1-kill at p+1 (Q[0] vs X)
    if Q[0] == X:
        raise AssertionError('Q0==X (re-seed)')
    # rep40-kill (recent={40..} after primer): probe grams vs P-40 grams
    assert bytes(buf[P:P + 8]) != bytes(buf[P - 40:P - 32]), 'rep40 @p'
    assert bytes(buf[P + 1:P + 9]) != bytes(buf[P + 1 - 40:P + 9 - 40]), 'rep40 @p+1'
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
    assert pre.count(b) == 2, f'p+1 8-gram count={pre.count(b)}'
    if primer:
        preq = bytes(buf[:QPR])
        assert preq.count(W[:8]) == 1 and preq.find(W[:8]) == QPR - DPW, 'W8'
    return bytes(buf), O0

def run_one(Lc, Dc, K, primer=True, tag='h'):
    data, O0 = build(Lc, Dc, K, primer=primer)
    fi = f'{D}/{tag}_{Lc}_{Dc}_{K}{"" if primer else "_np"}.bin'
    fo = f'{D}/{tag}_{Lc}_{Dc}_{K}{"" if primer else "_np"}.lz'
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
    if primer and not any(e['match_start'] == QPR and e['match_len'] == LW for e in evs):
        det = ' ; '.join(f'ms={e["match_start"]} ml={e["match_len"]}' for e in evs[:6])
        return {'v': 'PRIMER-FAIL', 'msg': det}
    pevs = [e for e in evs if e['match_start'] >= P]
    if not pevs:
        return {'v': 'SKIP', 'msg': 'no probe event; ' + ' ; '.join(f'ms={e["match_start"]} ml={e["match_len"]}' for e in evs[:6])}
    e = pevs[0]
    ms, ml = e['match_start'], e['match_len']
    det = f'ms={ms} ml={ml} lit={e["lit_run"]} tok=0x{e["tok"]:02x} ntok={len(evs)}'
    if ms == P and ml == Lc:
        return {'v': 'TAKE', 'msg': det}
    if ms == P + 1 and ml == K:
        return {'v': 'DEFER', 'msg': det}
    return {'v': 'OTHER', 'msg': det + ' | ' + ' ; '.join(f'ms={x["match_start"]} ml={x["match_len"]}' for x in evs[:6])}

def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--sweep':
        for Dc in (200, 500, 2500):
            line = []
            for K in range(11, 27):
                r = run_one(12, Dc, K)
                line.append(f'{K}:{r["v"][0]}')
            print(f'Lc=12 Dc={Dc} D1={D1}: ' + ' '.join(line), flush=True)
        return
    if len(sys.argv) > 1 and sys.argv[1] == '--ctl':
        # cold control: no primer, non-list offsets => probe SKIP expected
        for K in (11, 20):
            r = run_one(12, 500, K, primer=False)
            print(f'no-primer Dc=500 K={K}: {r["v"]} {r["msg"]}', flush=True)
        return
    Lc, Dc, K = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    r = run_one(Lc, Dc, K)
    print(f'Lc={Lc} Dc={Dc} K={K}: {r["v"]} {r["msg"]}')

if __name__ == '__main__':
    main()
