#!/usr/bin/env python3
"""QA-close — L0[8] {06,07,20} predictions + active-class tests. Oracle-only."""
import sys, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe')
from oq import verdict, encode

ND = [0]
def dec(blob, ds):
    ND[0] += 1
    st, ret, out = verdict(blob, 0xe00, ds)
    return st, ret, out

def parse_lanes(e):
    ds, bo, fo = struct.unpack_from("<IHH", e, 1)
    ib = e[fo - 1] >> 3
    idxs = max(4, (7 * ib + 12) >> 3)
    idx = e[fo - idxs:fo]
    u = int.from_bytes((idx + b'\0' * 8)[:8], 'little')
    fs = [(u >> (ib * k)) & ((1 << ib) - 1) for k in range(7)]
    pay = fo - idxs - bo
    return ds, bo, fo, ib, idx, fs + [pay - sum(fs)]

def heads(e, lanes, bo):
    cur = bo + lanes[0]; hp = []
    for k in range(1, 8):
        hp.append(cur); cur += lanes[k]
    return hp

out = []
r8 = open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/R8R1-base.bin','rb').read()
ru = encode(bytes(65 if i < 50 else 66 for i in range(100)), 0xe00)
ds, bo, fo, ib, idx, lanes = parse_lanes(ru)
ds8, bo8, fo8, ib8, idx8, lanes8 = parse_lanes(r8)
hp = heads(ru, lanes, bo)
hp8 = heads(r8, lanes8, bo8)
# L0[8] predictions: 06,07 -> N=1 (base ref, L2even ok); 20 -> N=2 (base ok, L2even ref)
for v, pred in [(0x06, "N=1"), (0x07, "N=1"), (0x20, "N=2")]:
    m = bytearray(ru); m[bo + 8] = v
    st, _, _ = dec(bytes(m), ds)
    m2 = bytearray(m); m2[hp[1]] = 0x80
    st2, _, _ = dec(bytes(m2), ds)
    got = "N=1" if (st == "refused" and st2 == "ok") else ("N=2" if (st == "ok" and st2 == "refused") else "?")
    out.append(f"L0[8]=0x{v:02x}: base={st} L2even={st2} pred={pred} got={got} {'HIT' if got==pred else 'MISS'}")
# class test 1: runs100+L0[8]=02, L1->02(10)+L2even: {01,10}->ok, {01}->ref
m = bytearray(ru); m[bo + 8] = 0x02; m[hp[0]] = 0x02; m[hp[1]] = 0x80
st, _, _ = dec(bytes(m), ds)
out.append(f"runs100+L0[8]=02 L1=02(10)+L2even: {st} (ok=>class01+10; ref=>class01)")
# class test 2: R8R1+L0[8]=00, L1->01+L2->03: {01}/N=1->ok(1 active); bit0/N=1->ref(2 odds)
m = bytearray(r8); m[bo8 + 8] = 0x00; m[hp8[0]] = 0x01; m[hp8[1]] = 0x03
st, _, _ = dec(bytes(m), ds8)
out.append(f"R8R1+L0[8]=00 L1=01+L2=03: {st} (ok=>cls01/N=1; ref=>bit0/N=1)")
out.append(f"TOTAL oracle decodes: {ND[0]}")
txt = '\n'.join(out)
open('/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/queryprobe/q3/res_qa_close.txt', 'w').write(txt + '\n')
print(txt)
