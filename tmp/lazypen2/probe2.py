#!/usr/bin/env python3
"""probe2.py — E2-HOT: +2 fresh threshold (primer@4940; +1 weak; +2=J@D2=200).
Layout: O0=4500 (Dc=500, S[0:12]); O1=4851 SHORT-9B (D1=150, S[1:9]+g, gated);
O2=4802 (D2=200, R[0:36]+g2); S=X+Y+R[0:J]+T2+tailS at P=5000.
Verdicts: TAKE(ms==P,ml==12), DEFER1(ms==P+1), DEFER2(ms==P+2,ml==J), OTHER.
Usage: probe2.py J [seed] | probe2.py --sweep
"""
import random, subprocess, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lazypen2')
from replay import replay_stream

D = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lazypen2'
N = 9000
P = 5000
QPR, DPW, LW = 4940, 40, 30
O0C, LCC = 4500, 12
O1P, D1V = 4851, 150
O2P, D2V = 4802, 200
M2 = 36
X = 0x58
RUN_AT, RUN_LEN, RUN_BYTE = 5200, 3000, 0x5A

def build(J, seed=0xE2):
    assert 11 <= J <= M2 - 2
    rng = random.Random(seed + J * 31)
    R = bytes(rng.randrange(256) for _ in range(M2))
    Y = rng.randrange(256)
    while Y == X or Y == R[0] or Y == R[1]:
        Y = rng.randrange(256)
    assert R[0] != Y and R[0] != X
    T2 = rng.randrange(256)
    while T2 == R[J]:
        T2 = rng.randrange(256)
    tR = random.Random(seed + J * 131 + 7)
    tailS = bytes(tR.randrange(256) for _ in range(64))
    W = bytes(rng.randrange(256) for _ in range(LW))
    S = bytes([X, Y]) + R[:J] + bytes([T2]) + tailS
    buf = bytearray(rng.randrange(256) for _ in range(N))
    buf[QPR - DPW:QPR - DPW + LW] = W
    buf[QPR:QPR + LW] = W
    while buf[QPR - DPW + LW] == buf[QPR + LW]:
        buf[QPR - DPW + LW] = (buf[QPR - DPW + LW] + 1) & 0xFF
    while buf[QPR - 1] == buf[QPR - DPW - 1]:
        buf[QPR - 1] = (buf[QPR - 1] + 1) & 0xFF
    g2 = (R[M2 - 1] + 1) & 0xFF
    buf[O2P:O2P + M2] = R
    buf[O2P + M2] = g2
    g1 = (S[9] + 1) & 0xFF
    buf[O1P:O1P + 8] = S[1:9]
    buf[O1P + 8] = g1
    g0 = (S[LCC] + 1) & 0xFF
    buf[O0C:O0C + LCC] = S[:LCC]
    buf[O0C + LCC] = g0
    buf[P:P + len(S)] = S
    while buf[P - 1] == buf[O0C - 1] or buf[P - 1] == X:
        buf[P - 1] = (buf[P - 1] + 1) & 0xFF
    while buf[O1P - 1] == X:
        buf[O1P - 1] = (buf[O1P - 1] + 1) & 0xFF
    while buf[O2P - 1] == Y:
        buf[O2P - 1] = (buf[O2P - 1] + 1) & 0xFF
    for i in range(RUN_AT, RUN_AT + RUN_LEN):
        buf[i] = RUN_BYTE
    while buf[RUN_AT - 1] == RUN_BYTE:
        buf[RUN_AT - 1] = (buf[RUN_AT - 1] + 1) & 0xFF
    while buf[RUN_AT + RUN_LEN] == RUN_BYTE:
        buf[RUN_AT + RUN_LEN] = (buf[RUN_AT + RUN_LEN] + 1) & 0xFF
    pre = bytes(buf[:P])
    a = bytes(buf[P:P + 8])
    assert pre.count(a) == 1 and pre.find(a) == O0C, f'p8 {pre.count(a)}'
    b = bytes(buf[P + 1:P + 9])
    assert pre.count(b) == 2, f'p+1 {pre.count(b)}'
    c = bytes(buf[P + 2:P + 10])
    assert pre.count(c) == 2, f'p+2 {pre.count(c)}'
    assert bytes(buf[:QPR]).count(W[:8]) == 1, 'W8'
    assert bytes(buf[P:P + 8]) != bytes(buf[P - 40:P - 32]), 'rep40@p'
    assert bytes(buf[P + 1:P + 9]) != bytes(buf[P + 1 - 40:P + 9 - 40]), 'rep40@p+1'
    assert bytes(buf[P + 2:P + 10]) != bytes(buf[P + 2 - 40:P + 10 - 40]), 'rep40@p+2'
    return bytes(buf)

def run_one(J, seed=0xE2):
    data = build(J, seed)
    fi = f'{D}/e2_{J}_{seed}.bin'
    fo = f'{D}/e2_{J}_{seed}.lz'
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
    if not any(e['match_start'] == QPR and e['match_len'] == LW for e in evs):
        return {'v': 'PRIMER-FAIL', 'msg': ' ; '.join(f'ms={e["match_start"]} ml={e["match_len"]}' for e in evs[:6])}
    pevs = [e for e in evs if e['match_start'] >= P]
    if not pevs:
        return {'v': 'SKIP', 'msg': 'no probe event'}
    e = pevs[0]
    ms, ml = e['match_start'], e['match_len']
    det = f'ms={ms} ml={ml} lit={e["lit_run"]} tok=0x{e["tok"]:02x} ntok={len(evs)}'
    if ms == P and ml == LCC:
        return {'v': 'TAKE', 'msg': det}
    if ms == P + 1:
        return {'v': 'DEFER1', 'msg': det}
    if ms == P + 2 and ml == J:
        return {'v': 'DEFER2', 'msg': det}
    return {'v': 'OTHER', 'msg': det + ' | ' + ' ; '.join(f'ms={x["match_start"]} ml={x["match_len"]}' for x in evs[:6])}

def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--sweep':
        for seed in (0xE2, 0xE3):
            line = []
            for J in range(11, 35):
                r = run_one(J, seed)
                line.append(f'{J}:{r["v"][0:2]}')
            print(f'seed=0x{seed:X}: ' + ' '.join(line), flush=True)
        return
    J = int(sys.argv[1])
    seed = int(sys.argv[2], 0) if len(sys.argv) > 2 else 0xE2
    r = run_one(J, seed)
    print(f'J={J} seed=0x{seed:X}: {r["v"]} {r["msg"]}')

if __name__ == '__main__':
    main()
