#!/usr/bin/env python3
"""probe3.py — E3-HOT: rep-vs-fresh at +1 (primer-LEN60@4940 sets recent[0]=40;
+1 = REP-J@40 (primer-suffix W[21:21+J]) + FRESH-shadow-11 (O0+1@Dc); no O1.
S = X + W[21:21+J] + T + tailS at P=5000. O0=S[0:12] (Dc=500).
Verdicts: TAKE(ms==P,ml==12), DEFER-REP(ms==P+1,ml==J,rep-dist), OTHER.
Usage: probe3.py J [seed] | probe3.py --sweep
"""
import random, subprocess, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lazypen2')
from replay import replay_stream

D = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/lazypen2'
N = 9000
P = 5000
QPR, DPW, LW = 4940, 40, 40
VOFF = 21  # +1-rep source = primer[VOFF:VOFF+J] at QPR+VOFF; P+1-40 = 4961 = QPR+VOFF
O0C, LCC, DCC = 4500, 12, 500
X = 0x58
RUN_AT, RUN_LEN, RUN_BYTE = 5200, 3000, 0x5A

def build(J, seed=0xE3):
    assert 2 <= J <= LW - VOFF - 1
    rng = random.Random(seed + J * 37)
    W = bytes(rng.randrange(256) for _ in range(LW))
    T = rng.randrange(256)
    while T == W[VOFF + J]:
        T = rng.randrange(256)
    tR = random.Random(seed + J * 137 + 11)
    tailS = bytes(tR.randrange(256) for _ in range(64))
    S = bytes([X]) + W[VOFF:VOFF + J] + bytes([T]) + tailS
    assert S[1] != X and W[VOFF] != X
    buf = bytearray(rng.randrange(256) for _ in range(N))
    buf[QPR - DPW:QPR - DPW + LW] = W
    buf[QPR:QPR + LW] = W
    while buf[QPR - DPW + LW] == buf[QPR + LW]:
        buf[QPR - DPW + LW] = (buf[QPR - DPW + LW] + 1) & 0xFF
    while buf[QPR - 1] == buf[QPR - DPW - 1]:
        buf[QPR - 1] = (buf[QPR - 1] + 1) & 0xFF
    g0 = (S[LCC] + 1) & 0xFF
    buf[O0C:O0C + LCC] = S[:LCC]
    buf[O0C + LCC] = g0
    buf[P:P + len(S)] = S
    while buf[P - 1] == buf[O0C - 1] or buf[P - 1] == X:
        buf[P - 1] = (buf[P - 1] + 1) & 0xFF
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
    assert pre.count(b) == (1 if J < 8 else 3), f'p+1 J={J} {pre.count(b)}'
    assert bytes(buf[:QPR]).count(W[:8]) == 1, 'W8'
    # +1-rep length check: input[P+1:P+1+J]==V and caps differ
    assert bytes(buf[P + 1:P + 1 + J]) == bytes(buf[P + 1 - 40:P + 1 - 40 + J]), 'rep content'
    assert buf[P + 1 + J] != buf[P + 1 - 40 + J], 'rep cap'
    # current-vs-rep sanity: rep source is primer suffix
    assert P + 1 - 40 == QPR + VOFF
    return bytes(buf)

def run_one(J, seed=0xE3):
    data = build(J, seed)
    fi = f'{D}/e3_{J}_{seed}.bin'
    fo = f'{D}/e3_{J}_{seed}.lz'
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
    det = f'ms={ms} ml={ml} lit={e["lit_run"]} tok=0x{e["tok"]:02x} nd={e["new_dist"]} rep={e["rep_index"]} ntok={len(evs)}'
    if ms == P and ml == LCC:
        return {'v': 'TAKE', 'msg': det}
    if ms == P + 1 and ml == J:
        return {'v': 'DEFER-REP' if e['new_dist'] == 0 else 'DEFER-FRESH', 'msg': det}
    if ms == P + 1:
        return {'v': 'DEFER-OTHER', 'msg': det}
    return {'v': 'OTHER', 'msg': det + ' | ' + ' ; '.join(f'ms={x["match_start"]} ml={x["match_len"]}' for x in evs[:6])}

def main():
    if len(sys.argv) > 1 and sys.argv[1] == '--sweep':
        for seed in (0xE3, 0xE4):
            line = []
            for J in range(9, 31):
                try:
                    r = run_one(J, seed)
                except AssertionError as e:
                    line.append(f'{J}:BA'); continue
                line.append(f'{J}:{r["v"][0:2]}')
            print(f'seed=0x{seed:X}: ' + ' '.join(line), flush=True)
        return
    J = int(sys.argv[1])
    seed = int(sys.argv[2], 0) if len(sys.argv) > 2 else 0xE3
    r = run_one(J, seed)
    print(f'J={J} seed=0x{seed:X}: {r["v"]} {r["msg"]}')

if __name__ == '__main__':
    main()
